from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.automap import automap_base


class Database:
    USER = 'postgres'
    PASSWORD = 'Ig1802312.'
    HOST = '127.0.0.1'
    PORT = 5432
    DATABASE = 'db_cs'
    SCHEMA_DEFAULT = 'cs'

    DB_URL = "postgresql+psycopg://postgres:Ig1802312.@127.0.0.1:5432/db_cs?options=-csearch_path=cs"

    # Criar o mapeamento do banco de dados db_central_servico
    def __init__(self):
        self.engine = create_engine(self.DB_URL)
        self.DB = automap_base()
        self.DB.prepare(autoload_with=self.engine)
        self.session_factory = sessionmaker(bind=self.engine)
        self.ses = self.session_factory()

    def get_session(self):
        return self.ses

    def get_engine(self):
        return self.engine
