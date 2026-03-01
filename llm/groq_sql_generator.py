from groq import Groq


class GroqSQLGenerator:

    SYSTEM_PROMPT = """
    You are a PostgreSQL SQL generator.

    Rules:
    - Only SELECT queries
    - Must include LIMIT 100
    - No DELETE, UPDATE, DROP, ALTER
    - No semicolons
    """

    def __init__(self, api_key: str, model_name: str):
        """
        Constructor with dependency injection.

        :param api_key: Groq API key from environment
        :param model_name: Groq model name from environment
        """
        self.client = Groq(api_key=api_key)
        self.model_name = model_name

    def generate(self, schema: dict, user_query: str) -> str:
        """
        Generate safe SQL query using Groq LLM.
        """

        prompt = f"""
        Schema:
        {schema}

        User Request:
        {user_query}

        Generate SAFE PostgreSQL SELECT query.
        """

        response = self.client.chat.completions.create(
            model=self.model_name,  # ✅ No hardcoding
            messages=[
                {"role": "system", "content": self.SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            temperature=0
        )

        sql = response.choices[0].message.content.strip()

        # Basic safety validation
        if ";" in sql.lower():
            raise ValueError("Unsafe SQL detected (semicolon not allowed).")

        if not sql.lower().startswith("select"):
            raise ValueError("Only SELECT queries are allowed.")

        return sql