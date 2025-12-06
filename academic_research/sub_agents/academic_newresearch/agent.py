"""Academic_newresearch_agent for finding new research lines"""

from google.adk.agents import LlmAgent


from . import prompt

MODEL = "gemini-2.5-pro"


academic_newresearch_agent = LlmAgent(
    model=MODEL,
    name="academic_newresearch_agent",
    # The instruction now correctly references the detailed prompt provided
    instruction=prompt.ACADEMIC_NEWRESEARCH_PROMPT,
    # The output key is set to the name of the final deliverable
    output_key="new_research_ideas",
)