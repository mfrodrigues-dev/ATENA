
from sqlalchemy import text

from database.connection import engine

with engine.connect() as connection:
    connection.execute(
        text("""
            ALTER TABLE tasks
            ADD COLUMN due_date DATE
        """)
    )

    connection.commit()

print("Coluna de prazo criada com sucesso!")
