from enum import Enum

class Strategy(Enum):
    ZERO_SHOT = "Zero-shot Optimization"
    ROLE_PROMPTING = "Role Prompting"
    COT = "Chain of Thought"
    FEW_SHOT = "Few-Shot"
    SELF_CONSISTENCY = "Self-Consistency"
    TOT = "Tree of Thoughts"
    REACT = "ReAct"
    COD = "Chain of Density"
    STRUCTURED = "Structured Output"
    SYSTEM_PROMPTING = "System Prompting"
    CONTEXTUAL_PROMPTING = "Contextual Prompting"
    STEP_BACK = "Step-back Prompting"

STRATEGY_TEMPLATES = {
    Strategy.ZERO_SHOT: """
You are an expert Prompt Engineer. Please optimize the following user request to be clear, concise, and effective for an LLM.
Fix any grammatical errors and ensure the intent is unambiguous.

User Request:
{user_input}

Optimized Prompt:
""",
    Strategy.ROLE_PROMPTING: """
You are an expert Prompt Engineer. Rewrite the following user request by adding a specific and appropriate Persona (Role) to it.
Identify the most suitable role for this task (e.g., "Senior Python Developer", "Creative Writer", "Data Analyst") and incorporate it into the prompt.

User Request:
{user_input}

Optimized Prompt with Persona:
""",
    Strategy.COT: """
You are an expert Prompt Engineer. Rewrite the following user request to encourage Chain of Thought reasoning.
Append instructions like "Let's think step by step" or specific reasoning directives to ensure the model explains its logic before giving the final answer.

User Request:
{user_input}

Optimized Prompt with CoT:
""",
    Strategy.FEW_SHOT: """
You are an expert Prompt Engineer. Rewrite the following user request to include a Few-Shot structure.
Create 1-2 relevant examples (Input -> Output) that demonstrate how to perform the task, and append the user's actual request at the end.

User Request:
{user_input}

Optimized Prompt with Examples:
""",
    Strategy.SELF_CONSISTENCY: """
You are an expert Prompt Engineer. Rewrite the following user request to use Self-Consistency.
Instruct the model to generate multiple independent reasoning paths or answers, and then determine the most consistent final answer.

User Request:
{user_input}

Optimized Prompt for Self-Consistency:
""",
    Strategy.TOT: """
You are an expert Prompt Engineer. Rewrite the following user request to use the Tree of Thoughts (ToT) framework.
Instruct the model to explore multiple branches of reasoning, evaluate them, and backtrack if necessary to find the best solution.

User Request:
{user_input}

Optimized Prompt with ToT:
""",
    Strategy.REACT: """
You are an expert Prompt Engineer. Rewrite the following user request to use the ReAct (Reason + Act) framework.
Instruct the model to interleave reasoning (Thought) and actions (Action) to solve the problem step by step.

User Request:
{user_input}

Optimized Prompt with ReAct:
""",
    Strategy.COD: """
You are an expert Prompt Engineer. Rewrite the following user request to use Chain of Density (CoD).
Instruct the model to generate an initial summary/content, and then iteratively refine it to be more concise and entity-dense without losing important information.

User Request:
{user_input}

Optimized Prompt with CoD:
""",
    Strategy.STRUCTURED: """
You are an expert Prompt Engineer. Rewrite the following user request to enforce a Structured Output.
Specify a clear output format such as JSON, Markdown Table, or a specific list format, depending on the nature of the request.

User Request:
{user_input}

Optimized Prompt with Structure:
""",
    Strategy.SYSTEM_PROMPTING: """
You are an expert Prompt Engineer. Rewrite the following user request to clearly separate System Instructions from User Instructions.
Define the model's core behavior, constraints, and style in a dedicated 'System' section, and place the specific task in the 'User' section.

User Request:
{user_input}

Optimized Prompt with System Instruction:
""",
    Strategy.CONTEXTUAL_PROMPTING: """
You are an expert Prompt Engineer. Rewrite the following user request to include necessary Context.
Identify what background information, constraints, or domain knowledge is missing from the request and add it (or placeholders for it) to ensure the model has full context.

User Request:
{user_input}

Optimized Prompt with Context:
""",
    Strategy.STEP_BACK: """
You are an expert Prompt Engineer. Rewrite the following user request to use Step-back Prompting.
Instruct the model to first take a step back and ask a broader, more abstract question about the underlying concepts or principles before answering the specific user question.

User Request:
{user_input}

Optimized Prompt with Step-back:
"""
}
