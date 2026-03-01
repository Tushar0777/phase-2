class ToolRouter:

    def route(self, user_query: str) -> str:
        if "duplicate" in user_query.lower():
            return "duplicate_detection"
        return "unsupported"