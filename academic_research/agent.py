
"""Academic_Research: Research advice, related literature finding, research area proposals, web knowledge access."""

from google.adk.agents import SequentialAgent

from .sub_agents.academic_newresearch import academic_newresearch_agent
from .sub_agents.academic_websearch import academic_websearch_agent
from .sub_agents.academic_analyzer import academic_analyzer_agent
from .sub_agents.academic_synthesizer import academic_synthesizer_agent

from . import prompt


# --- Revised Sequential Agent Definition ---

academic_coordinator = SequentialAgent(
    name="academic_coordinator",   
    sub_agents=[
        academic_analyzer_agent,
        academic_websearch_agent,
        academic_newresearch_agent,
        academic_synthesizer_agent,
    ]
)

# For ADK compatibility, the root agent must be named `root_agent`
root_agent = academic_coordinator