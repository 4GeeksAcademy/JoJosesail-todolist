"""Aplicacion CLI ligera para gestionar tareas pendientes.

Funciones requeridas:
- add_one_task(title)
- print_list(list)
- delete_task(number_to_delete)
- save_todos()
- load_todos()
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


TODO_FILE = Path(__file__).with_name("todos.csv")
TODOS: list[str] = []


def load_todos() -> list[str]:
	"""Carga tareas desde todos.csv."""
	TODOS.clear()
	if not TODO_FILE.exists():
		return TODOS

	with TODO_FILE.open("r", newline="", encoding="utf-8") as csv_file:
		reader = csv.reader(csv_file)
		for row in reader:
			if row and row[0].strip():
				TODOS.append(row[0].strip())

	return TODOS


def save_todos() -> None:
	"""Guarda todas las tareas en todos.csv."""
	with TODO_FILE.open("w", newline="", encoding="utf-8") as csv_file:
		writer = csv.writer(csv_file)
		for task in TODOS:
			writer.writerow([task])


def add_one_task(title: str) -> None:
	"""Agrega una tarea nueva por titulo."""
	task = title.strip()
	if not task:
		raise ValueError("El titulo no puede estar vacio.")
	TODOS.append(task)


def print_list(todo_list: list[str]) -> None:
	"""Muestra la lista de tareas con posicion numerica."""
	if not todo_list:
		print("No hay tareas pendientes.")
		return

	print("Tareas pendientes:")
	for index, task in enumerate(todo_list, start=1):
		print(f"{index}. {task}")


def delete_task(number_to_delete: int) -> str:
	"""Elimina una tarea por su posicion (1-based)."""
	if number_to_delete < 1 or number_to_delete > len(TODOS):
		raise IndexError("Numero de tarea invalido.")
	return TODOS.pop(number_to_delete - 1)


def run_interactive_mode() -> None:
	"""Ejecuta un loop interactivo con menu numerico."""
	load_todos()
	print("Gestor de tareas iniciado.")

	while True:
		print("\nMenu:")
		print("1. Agregar tarea")
		print("2. Ver lista")
		print("3. Borrar tarea")
		print("4. Salir")
		action = input("Elige una opcion (1-4): ").strip()

		if action == "1":
			title = input("Titulo de la tarea: ")
			try:
				add_one_task(title)
				save_todos()
				print("Tarea agregada.")
			except ValueError as error:
				print(f"Error: {error}")

		elif action == "2":
			print_list(TODOS)

		elif action == "3":
			if not TODOS:
				print("No hay tareas para borrar.")
				continue

			print_list(TODOS)
			number_text = input("Numero de tarea a eliminar: ").strip()
			if not number_text.isdigit():
				print("Error: Debes ingresar un numero entero positivo.")
				continue

			try:
				deleted_task = delete_task(int(number_text))
				save_todos()
				print(f"Tarea eliminada: {deleted_task}")
			except IndexError as error:
				print(f"Error: {error}")

		elif action == "4":
			print("Hasta luego.")
			break

		else:
			print("Opcion no valida. Elige 1, 2, 3 o 4.")


def build_parser() -> argparse.ArgumentParser:
	"""Crea el parser para la CLI."""
	parser = argparse.ArgumentParser(description="Gestiona tareas pendientes")
	subparsers = parser.add_subparsers(dest="command")

	add_parser = subparsers.add_parser("add", help="Agregar una tarea")
	add_parser.add_argument("title", nargs="+", help="Titulo de la tarea")

	subparsers.add_parser("list", help="Mostrar tareas")

	delete_parser = subparsers.add_parser("delete", help="Eliminar una tarea")
	delete_parser.add_argument("number", type=int, help="Numero de la tarea")

	subparsers.add_parser("interactive", help="Modo interactivo")
	return parser


def main() -> None:
	"""Punto de entrada principal de la aplicacion."""
	parser = build_parser()
	args = parser.parse_args()

	if args.command in (None, "interactive"):
		run_interactive_mode()
		return

	load_todos()

	if args.command == "add":
		title = " ".join(args.title)
		try:
			add_one_task(title)
			save_todos()
			print("Tarea agregada.")
		except ValueError as error:
			print(f"Error: {error}")
		return

	if args.command == "list":
		print_list(TODOS)
		return

	if args.command == "delete":
		try:
			deleted_task = delete_task(args.number)
			save_todos()
			print(f"Tarea eliminada: {deleted_task}")
		except IndexError as error:
			print(f"Error: {error}")


if __name__ == "__main__":
	main()
