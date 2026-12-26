from database.connection import engine

with engine.begin() as conn:
    colunas = conn.exec_driver_sql(
        "PRAGMA table_info(tasks)"
    ).fetchall()

    existe = any(coluna[1] == "priority" for coluna in colunas)

    if not existe:
        conn.exec_driver_sql("""
            ALTER TABLE tasks
            ADD COLUMN priority VARCHAR
            NOT NULL DEFAULT 'Média'
        """)

        print("Coluna de prioridade criada com sucesso!")
    else:
        print("A coluna de prioridade já existe.")