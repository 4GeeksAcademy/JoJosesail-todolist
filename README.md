# JoJosesail-todolist

CLI ligera para gestionar tareas pendientes en terminal.

## Funcionalidades

- Agregar tareas por titulo
- Listar tareas con posicion numerica
- Eliminar tareas por numero
- Guardar automaticamente en `todos.csv`
- Cargar tareas al iniciar

## Ejecutar

```bash
python todo.py interactive
```

Menu interactivo:

- 1. Agregar
- 2. Lista
- 3. Borrar (muestra lista antes de borrar)
- 4. Salir

Tambien puedes usar comandos directos:

```bash
python todo.py add "Revisar inventario de camion 12"
python todo.py list
python todo.py delete 1
```

Si ejecutas `python todo.py` sin argumentos, entra en modo interactivo.

## API requerida implementada

- `add_one_task(title)`
- `print_list(list)`
- `delete_task(number_to_delete)`
- `save_todos()`
- `load_todos()`