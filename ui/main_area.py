import streamlit as st
from engine.strategies import Strategy

from ui.i18n import TRANSLATIONS

def render_main_area(lang="en"):
    """
    Renders the main workspace area.
    Returns a dictionary containing user input and selected strategy.
    """
    t = TRANSLATIONS[lang]

    st.title(f"🧙‍♂️ {t['app_title']}")
    st.markdown(t['app_subtitle'])

    # Input Section
    st.subheader(t['input_section'])
    user_input = st.text_area(
        t['input_label'],
        height=150,
        placeholder=t['input_placeholder']
    )

    # Strategy Selection
    st.subheader(t['strategy_section'])
    
    selected_strategies = []
    
    # Categories
    categories = {
        "Basic & Role": [Strategy.ZERO_SHOT, Strategy.ROLE_PROMPTING, Strategy.SYSTEM_PROMPTING],
        "Reasoning & Logic": [Strategy.COT, Strategy.SELF_CONSISTENCY, Strategy.TOT, Strategy.REACT, Strategy.STEP_BACK],
        "Context & Structure": [Strategy.FEW_SHOT, Strategy.COD, Strategy.STRUCTURED, Strategy.CONTEXTUAL_PROMPTING]
    }

    # Map Enum to translation keys for descriptions
    strat_key_map = {
        Strategy.ZERO_SHOT: "strat_zero_shot",
        Strategy.ROLE_PROMPTING: "strat_role_prompting",
        Strategy.COT: "strat_cot",
        Strategy.FEW_SHOT: "strat_few_shot",
        Strategy.SELF_CONSISTENCY: "strat_self_consistency",
        Strategy.TOT: "strat_tot",
        Strategy.REACT: "strat_react",
        Strategy.COD: "strat_cod",
        Strategy.STRUCTURED: "strat_structured",
        Strategy.SYSTEM_PROMPTING: "strat_system_prompting",
        Strategy.CONTEXTUAL_PROMPTING: "strat_contextual_prompting",
        Strategy.STEP_BACK: "strat_step_back"
    }

    for category_name, strategies in categories.items():
        with st.expander(category_name, expanded=True):
            cols = st.columns(3) # 3 columns for better space utilization
            for i, strategy in enumerate(strategies):
                col = cols[i % 3]
                with col:
                    # Get description
                    desc_key = strat_key_map.get(strategy)
                    description = t.get(desc_key, "")
                    
                    # Checkbox
                    default_value = (strategy == Strategy.ZERO_SHOT)
                    if st.checkbox(f"**{strategy.value}**", value=default_value, help=description, key=f"chk_{strategy.name}"):
                        selected_strategies.append(strategy)
    
    if selected_strategies:
        st.info(f"Selected: {', '.join([s.value for s in selected_strategies])}")
    else:
        st.caption("No strategy selected. The input will be passed through for simulation.")

    return user_input, selected_strategies
