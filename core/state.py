from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class AgentState:
    db_url: str
    user_query: str
    schema: Dict[str, Any] = field(default_factory=dict)
    selected_tool: Optional[str] = None
    sql_query: Optional[str] = None
    records: List[Any] = field(default_factory=list)
    embeddings: Any = None
    duplicates: List[Any] = field(default_factory=list)
    error: Optional[str] = None