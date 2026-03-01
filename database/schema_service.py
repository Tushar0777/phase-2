from sqlalchemy import text


class SchemaService:

    def __init__(self, engine):
        self.engine = engine

    def fetch_schema(self):
        query = """
        SELECT table_name, column_name, data_type
        FROM information_schema.columns
        WHERE table_schema = 'public'
        ORDER BY table_name;
        """

        with self.engine.connect() as conn:
            rows = conn.execute(text(query)).fetchall()

        schema = {}

        for table, column, dtype in rows:
            schema.setdefault(table, []).append({
                "column": column,
                "type": dtype
            })

        return schema