import re


class SecurityManager:

    FORBIDDEN = ["drop", "delete", "update", "alter", "truncate", ";", "--"]

    def validate_query(self, user_query: str) -> bool:
        for word in self.FORBIDDEN:
            if re.search(rf"\b{word}\b", user_query.lower()):
                return False
        return True