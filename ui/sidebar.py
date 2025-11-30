import streamlit as st
from ui.i18n import TRANSLATIONS

def render_sidebar():
    """
    Renders the sidebar for configuration and returns the config dictionary.
    """
    with st.sidebar:
        # Language Selection
        lang_code = st.radio("Language / 语言", ["English", "中文"], index=1, horizontal=True)
        lang = "zh" if lang_code == "中文" else "en"
        t = TRANSLATIONS[lang]

        st.header(t["sidebar_config"])
        
        # API Configuration
        st.subheader(t["api_settings"])
        api_mode_label = st.radio(t["api_mode"], [t["mode_default"], t["mode_custom"]], index=0)
        
        config = {
            "language": lang,
            "api_mode": "gemini" if api_mode_label == t["mode_default"] else "custom",
            "api_key": None,
            "base_url": None,
            "model_name": None
        }

        if config["api_mode"] == "custom":
            config["api_key"] = st.text_input(t["api_key"], type="password", help=t["api_key_help"])
            config["base_url"] = st.text_input(t["base_url"], value="https://api.openai.com/v1", help=t["base_url_help"])
            config["model_name"] = st.text_input(t["model_name"], value="gpt-3.5-turbo", help=t["model_name_help"])
        else:
            st.info(t["using_builtin"])
            config["model_name"] = st.selectbox(t["model"], ["gemini-2.5-flash"], index=0)

        st.divider()

        # Parameters
        st.subheader(t["parameters"])
        
        tab_opt, tab_sim = st.tabs(["Optimization", "Simulation"])
        
        with tab_opt:
            st.caption("Settings for generating the prompt.")
            config["opt_temp"] = st.slider(t["temperature"], 0.0, 1.0, 0.3, 0.1, key="opt_temp")
            config["opt_max_tokens"] = st.slider(t["max_tokens"], 256, 8192, 2048, 256, key="opt_tokens")
            config["opt_top_p"] = st.slider(t["top_p"], 0.0, 1.0, 0.9, 0.1, key="opt_top_p")
            config["opt_top_k"] = st.slider(t["top_k"], 1, 100, 20, 1, key="opt_top_k")

        with tab_sim:
            st.caption("Settings for the test run.")
            config["sim_temp"] = st.slider(t["temperature"], 0.0, 1.0, 0.7, 0.1, key="sim_temp")
            config["sim_max_tokens"] = st.slider(t["max_tokens"], 256, 8192, 8192, 256, key="sim_tokens")
            config["sim_top_p"] = st.slider(t["top_p"], 0.0, 1.0, 0.9, 0.1, key="sim_top_p")
            config["sim_top_k"] = st.slider(t["top_k"], 1, 100, 40, 1, key="sim_top_k")

        st.divider()
        st.caption(t["footer"])
        
        return config
