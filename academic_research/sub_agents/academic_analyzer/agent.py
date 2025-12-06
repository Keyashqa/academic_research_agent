from google.adk.agents import LlmAgent

from . import prompt


MODEL = "gemini-2.5-pro"
GEMINI_MODEL = MODEL # Use the same model variable name convention

# --- 1. Define the New First-Stage Agent: Academic Analyzer ---

academic_analyzer_agent = LlmAgent(
    name="AcademicAnalyzerAgent",
    model=GEMINI_MODEL,     # ← match the same key
    instruction=prompt.ACADEMIC_ANALYZER_PROMPT,
    output_key="seminal_paper_details",
)