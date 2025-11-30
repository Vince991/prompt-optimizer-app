from .strategies import Strategy, STRATEGY_TEMPLATES
from .llm_client import LLMClient

class PromptOptimizer:
    def __init__(self):
        pass

    def optimize(self, user_input, strategies: list[Strategy], llm_client: LLMClient, language="en", **kwargs):
        """
        Optimizes the user input using the specified strategies and LLM client.
        """
        if not strategies:
            return user_input

        # Base System Instruction
        base_instruction = "You are an expert Prompt Engineer. Please optimize the following user request."
        
        # Collect instructions from selected strategies
        strategy_instructions = []
        for strategy in strategies:
            template = STRATEGY_TEMPLATES.get(strategy)
            if template:
                # Extract the core instruction (everything before "User Request:")
                # and remove the common prefix to avoid repetition if possible
                core_instruction = template.split("User Request:")[0].strip()
                # Remove the common "You are an expert Prompt Engineer." prefix if present
                core_instruction = core_instruction.replace("You are an expert Prompt Engineer.", "").strip()
                strategy_instructions.append(f"- **{strategy.value}**: {core_instruction}")

        # Language Instruction
        lang_instruction = ""
        if language == "zh":
            lang_instruction = "\nIMPORTANT: The final optimized prompt must be written in Chinese (Simplified). 请使用中文输出最终的优化提示词。"
        else:
            lang_instruction = "\nIMPORTANT: The final optimized prompt must be written in English."

        # Construct the Composite Meta-Prompt
        full_prompt = f"""
{base_instruction}

Apply the following optimization strategies:
{chr(10).join(strategy_instructions)}

{lang_instruction}

User Request:
{user_input}

Optimized Prompt:
"""
        # Call the LLM
        optimized_prompt = llm_client.generate(full_prompt, **kwargs)

        return optimized_prompt
