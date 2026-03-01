from tools.base_tool import BaseTool
from core.state import AgentState


class DuplicateDetectionTool(BaseTool):

    def __init__(self, sql_generator, embedding_service, similarity_engine, engine):
        self.sql_generator = sql_generator
        self.embedding_service = embedding_service
        self.similarity_engine = similarity_engine
        self.engine = engine

    def execute(self, state: AgentState) -> AgentState:

        sql = self.sql_generator.generate(state.schema, state.user_query)
        state.sql_query = sql

        with self.engine.connect() as conn:
            records = conn.execute(sql).fetchall()

        state.records = records

        embeddings = self.embedding_service.create_embeddings(records)
        state.embeddings = embeddings

        duplicates = self.similarity_engine.find_duplicates(embeddings)
        state.duplicates = duplicates

        return state