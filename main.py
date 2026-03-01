from config import Config
from core.state import AgentState
from core.supervisor import Supervisor

from security.security_manager import SecurityManager
from database.db_manager import DatabaseManager
from database.schema_service import SchemaService

from tools.tool_router import ToolRouter
from tools.duplicate_detection_tool import DuplicateDetectionTool

from llm.groq_sql_generator import GroqSQLGenerator
from embeddings.embedding_service import EmbeddingService
from embeddings.similarity_engine import SimilarityEngine


def main():

    Config.validate()

    db_manager = DatabaseManager(
        username=Config.DB_USERNAME,
        password=Config.DB_PASSWORD,
        host=Config.DB_HOST,
        port=Config.DB_PORT,
        database=Config.DB_NAME
    )

    engine = db_manager.get_engine()

    sql_generator = GroqSQLGenerator(
        api_key=Config.GROQ_API_KEY,
        model_name=Config.GROQ_MODEL
    )

    supervisor = Supervisor(
        security_manager=SecurityManager(),
        db_manager=db_manager,
        schema_service=SchemaService(engine),
        tool_router=ToolRouter(),
        duplicate_tool=DuplicateDetectionTool(
            sql_generator=sql_generator,
            embedding_service=EmbeddingService(),
            similarity_engine=SimilarityEngine(),
            engine=engine
        )
    )

    state = AgentState(
        db_url="env_configured",
        user_query="Find duplicate users based on email similarity"
    )

    result = supervisor.run(state)

    if result.error:
        print("ERROR:", result.error)
    else:
        print("\nSQL Used:")
        print(result.sql_query)

        print("\nDuplicates Found:")
        for dup in result.duplicates:
            print(dup)


if __name__ == "__main__":
    main()