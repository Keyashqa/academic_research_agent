

from google.adk.agents import LlmAgent


from . import prompt

MODEL = "gemini-2.5-pro"


academic_synthesizer_agent = LlmAgent(
    name="AcademicSynthesizerAgent",
    model=MODEL,
    # This agent uses the synthesis prompt to compile the final user report
    instruction=prompt.ACADEMIC_SYNTHESIZER_PROMPT,
    description="Compiles the analysis, search results, and new research ideas into a final report for the user.",
    # This is the final output key for the entire workflow
    output_key="final_research_report",
)