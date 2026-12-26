
from modules.tasks.repository import (
    create_task,
    complete_task,
    delete_task,
    get_all_tasks,
    get_pending_tasks
)

# Criar tarefa de teste
task = create_task(
    "Testar exclusão",
    "Verificar função delete_task"
)

print("Tarefa criada:", task.id)

# Concluir tarefa
complete_task(task.id)

# Excluir tarefa
resultado = delete_task(task.id)
print("Resultado da exclusão:", resultado)

# Consultar tarefas restantes
print("\n===== TODAS AS TAREFAS =====")

for task in get_all_tasks():
    status = "Concluída" if task.completed else "Pendente"
    print(f"ID: {task.id} | {task.title} | {status}")

print("\n===== PENDENTES =====")

for task in get_pending_tasks():
    print(f"ID: {task.id} | {task.title}")

