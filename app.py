import streamlit as st
import os
from ui.sidebar import render_sidebar
from ui.main_area import render_main_area
from ui.utils import load_css
from engine.llm_client import LLMClient
from engine.optimizer import PromptOptimizer
from engine.quota_manager import get_quota_manager
from ui.i18n import TRANSLATIONS

# Page Config
st.set_page_config(
    page_title="Prompt Alchemist",
    page_icon="🧙‍♂️",
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    load_css()

    # Initialize Session State
    if "history" not in st.session_state:
        st.session_state.history = []
    if "last_result" not in st.session_state:
        st.session_state.last_result = None

    # --- Quota Management ---
    quota_manager = get_quota_manager()
    
    # Get User IP (Best effort for Streamlit Cloud)
    try:
        user_ip = st.context.headers.get("X-Forwarded-For", "local_user")
    except:
        user_ip = "local_user"

    # Admin Bypass
    query_params = st.query_params
    admin_key = query_params.get("admin_key", "")
    REAL_ADMIN_KEY = os.getenv("ADMIN_KEY", "admin123") 
    is_admin = (admin_key == REAL_ADMIN_KEY)

    # Render Sidebar & Get Config
    config = render_sidebar()
    lang = config["language"]
    t = TRANSLATIONS[lang]
    
    # Render Main Area & Get User Input
    user_input, selected_strategies = render_main_area(lang=lang)
    
    # Action Button
    if st.button(t["optimize_button"], type="primary"):
        if not user_input.strip():
            st.warning(t["warning_empty"])
            return

        # Quota Check (Only for Default Mode and Non-Admin)
        if config["api_mode"] == "default" and not is_admin:
            if not quota_manager.check_limit(user_ip, limit=100):
                st.error(t["err_user_quota"])
                return

        with st.spinner(t["spinner"]):
            # Initialize Backend
            client = LLMClient(
                api_key=config["api_key"],
                base_url=config["base_url"],
                model_name=config["model_name"],
                provider=config["api_mode"]
            )
            optimizer = PromptOptimizer()
            
            # Run Optimization
            # Use Optimization Parameters
            optimized_prompt = optimizer.optimize(
                user_input=user_input,
                strategies=selected_strategies,
                llm_client=client,
                language=lang,
                temperature=config["opt_temp"],
                max_tokens=config["opt_max_tokens"],
                top_p=config["opt_top_p"],
                top_k=config["opt_top_k"]
            )
            
            # Check for Global Quota Error
            if optimized_prompt == "Error: GLOBAL_QUOTA_EXCEEDED":
                st.error(t["err_global_quota"])
                return

            # Increment Quota (Only on success, Default Mode, Non-Admin)
            if config["api_mode"] == "default" and not is_admin:
                quota_manager.increment(user_ip)

            # Save to Session State
            st.session_state.last_result = {
                "optimized_prompt": optimized_prompt,
                "strategy": ", ".join([s.value for s in selected_strategies]) if selected_strategies else "None (Pass-through)",
                "model": config["model_name"]
            }
            
            # Force update the text area widget state
            st.session_state["optimized_prompt_display"] = optimized_prompt

            # Save to History
            st.session_state.history.append({
                "original": user_input,
                "strategy": ", ".join([s.value for s in selected_strategies]) if selected_strategies else "None",
                "optimized": optimized_prompt,
                "model": config["model_name"]
            })
            
    # Display Results (Persistent or Placeholder)
    st.divider()
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader(t["result_optimized"])
        if st.session_state.last_result:
            # Ensure the widget state is initialized from last_result if it doesn't exist
            if "optimized_prompt_display" not in st.session_state:
                st.session_state["optimized_prompt_display"] = st.session_state.last_result["optimized_prompt"]
            
            st.text_area(
                label="Optimized Prompt",
                height=400,
                label_visibility="collapsed",
                key="optimized_prompt_display"
            )
            # Export Button
            st.download_button(
                label=t["download_button"],
                data=st.session_state.last_result["optimized_prompt"],
                file_name="optimized_prompt.txt",
                mime="text/plain"
            )
        else:
            st.info(t["placeholder_result"])
    
    with col2:
        st.subheader(t["result_simulation"])
        if st.session_state.last_result:
            # Check if we already have a simulation result for this specific prompt
            current_sim_result = st.session_state.last_result.get("simulation_result")
            
            if st.button(t["btn_test_run"], key="test_run_btn"):
                with st.spinner(t["sim_running"]):
                    # Re-initialize client
                    client = LLMClient(
                        api_key=config["api_key"],
                        base_url=config["base_url"],
                        model_name=config["model_name"],
                        provider=config["api_mode"]
                    )
                    
                    # Run the optimized prompt against the LLM
                    # Use Simulation Parameters
                    sim_response = client.generate(
                        prompt=st.session_state.last_result["optimized_prompt"],
                        temperature=config["sim_temp"],
                        max_tokens=config["sim_max_tokens"],
                        top_p=config["sim_top_p"],
                        top_k=config["sim_top_k"]
                    )
                    
                    # Update Session State
                    st.session_state.last_result["simulation_result"] = sim_response
                    current_sim_result = sim_response
            
            # Display Simulation Result
            if current_sim_result:
                st.info(t["sim_result"])
                with st.container(height=400):
                    st.markdown(current_sim_result)
            else:
                st.caption(t["placeholder_sim_click"])
        else:
            st.caption(t["placeholder_sim_wait"])

    # History Section
    st.divider()
    st.subheader(t["history_section"])
    if st.session_state.history:
        for i, record in enumerate(reversed(st.session_state.history)):
            with st.expander(f"{t['record']} #{len(st.session_state.history) - i}: {record['strategy']}"):
                st.caption(f"{t['model']}: {record['model']}")
                st.text(t["original"])
                st.code(record['original'], language="text")
                st.text(t["optimized"])
                st.code(record['optimized'], language="markdown")
    else:
        st.caption(t["history_empty"])


if __name__ == "__main__":
    main()
