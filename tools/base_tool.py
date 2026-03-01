from abc import ABC, abstractmethod
from core.state import AgentState


class BaseTool(ABC):

    @abstractmethod
    def execute(self, state: AgentState) -> AgentState:
        pass