from sqlalchemy import create_engine
from sqlalchemy.engine import Engine


from sqlalchemy import create_engine
from sqlalchemy.engine import URL


class DatabaseManager:

    def __init__(self, username, password, host, port, database):

        url = URL.create(
            drivername="postgresql+psycopg2",
            username=username,
            password=password,
            host=host,
            port=port,
            database=database
        )

        self.engine = create_engine(url)

    def get_engine(self):
        return self.engine
    
