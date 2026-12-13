from simple_agent import main
from simple_agent.agent import Agent


def test_start_returns_name() -> None:
    a = Agent("Alpha")
    assert a.start() == "Alpha"
