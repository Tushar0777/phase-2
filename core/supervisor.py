from core.state import AgentState


class Supervisor:

    def __init__(self, security_manager, db_manager, schema_service,
                 tool_router, duplicate_tool):

        self.security_manager = security_manager
        self.db_manager = db_manager
        self.schema_service = schema_service
        self.tool_router = tool_router
        self.duplicate_tool = duplicate_tool

    def run(self, state: AgentState) -> AgentState:

        if not self.security_manager.validate_query(state.user_query):
            state.error = "Security violation detected"
            return state

        state.schema = self.schema_service.fetch_schema()

        tool_name = self.tool_router.route(state.user_query)
        state.selected_tool = tool_name

        if tool_name == "duplicate_detection":
            return self.duplicate_tool.execute(state)

        state.error = "Unsupported tool request"
        return state