from pathlib import Path
from agents import Agent,Runner
from ars.state import AgentState,Plan
from ars.config import OPENAI_MODEL

PLANNER_PROMPT = Path(__file__).parents[1] / "prompts" / "planner.md"

def run_planner(state: AgentState) -> AgentState:
    instructions = PLANNER_PROMPT.read_text()
    planner= Agent(
        name="Planner",
        instructions=instructions,
        model=OPENAI_MODEL,
        output_type=Plan,
    )
    result = runner.run_sync(planner,state.user_query)
    state.plan= result.output
    return state