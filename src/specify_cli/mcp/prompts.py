from dataclasses import dataclass
from typing import List, Dict, Optional

@dataclass
class PromptDefinition:
    id: str
    name: str
    description: str
    template: str
    arguments: List[str]

PROMPTS = {
    "plan-feature": PromptDefinition(
        id="plan-feature",
        name="Plan Feature",
        description="Guide for planning a new feature using Spec-Driven Development.",
        arguments=["feature_name", "context"],
        template="""
You are an expert software architect following Spec-Driven Development.
Your goal is to create a comprehensive implementation plan for the feature: {feature_name}.

Context:
{context}

Please generate a plan that includes:
1. User Stories & Scenarios
2. Functional Requirements
3. Technical Design (Data Models, API Changes)
4. Verification Plan (Automated & Manual Tests)

Use the project's existing patterns and conventions.
"""
    ),
    "clarify-spec": PromptDefinition(
        id="clarify-spec",
        name="Clarify Specification",
        description="Analyze a specification for gaps and ambiguities.",
        arguments=["spec_content"],
        template="""
Analyze the following specification for completeness, clarity, and feasibility.
Identify any missing edge cases, undefined behaviors, or technical risks.

Specification:
{spec_content}

Output a list of clarifying questions or suggestions to improve the spec.
"""
    )
}

def list_prompts() -> List[PromptDefinition]:
    """Return all available prompts."""
    return list(PROMPTS.values())

def get_prompt(prompt_id: str, args: Dict[str, str] = None) -> Optional[str]:
    """
    Retrieve and render a prompt by ID.
    """
    if prompt_id not in PROMPTS:
        return None
        
    prompt = PROMPTS[prompt_id]
    args = args or {}
    
    # Validate args
    # For now, we just use what's provided, missing args might leave placeholders
    try:
        return prompt.template.format(**args)
    except KeyError as e:
        # Raise elicitation request for missing arg
        missing_arg = str(e).strip("'")
        from specify_cli.mcp import elicitation
        raise elicitation.ElicitationRequired(
            context=f"Missing argument '{missing_arg}' for prompt '{prompt_id}'",
            questions=[
                elicitation.Question(id=missing_arg, text=f"Please provide a value for {missing_arg}")
            ]
        )
