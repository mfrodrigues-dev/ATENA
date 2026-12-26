from database.connection import Base, engine
from database.models import Task

def create_tables():
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    create_tables()
    print("Banco de dados da ATENA criado com sucesso!")