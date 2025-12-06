from google.adk.agents import LlmAgent

from google.adk.tools import google_search

from . import prompt

MODEL = "gemini-2.5-pro"


academic_websearch_agent = LlmAgent(
    model=MODEL,
    name="academic_websearch_agent",
    # Instruction points to the revised prompt below
    instruction=prompt.ACADEMIC_WEBSEARCH_PROMPT,
    output_key="seminal_paper",
    tools=[google_search],
)