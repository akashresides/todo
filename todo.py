#!/usr/bin/env python3
# A simple command-line TODO list manager.
# Supports adding, listing, and removing tasks.

# Example usage:
# python todo.py add "Buy groceries"
# python todo.py list
# python todo.py remove "Buy groceries"
import argparse

parser = argparse.ArgumentParser(description="Manage your TODO list.")
parser.add_argument("action", choices=["add", "list", "remove"], help="Action to perform")
parser.add_argument("item", nargs="?", help="Item to add or remove")
args = parser.parse_args()
TODO_FILE = "todo.txt"
def load_todo_list():
    try:
        with open(TODO_FILE, "r") as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return []
def save_todo_list(todo_list):
    with open(TODO_FILE, "w") as f:
        for item in todo_list:
            f.write(f"{item}\n")
def add_item(item):
    todo_list = load_todo_list()
    todo_list.append(item)
    save_todo_list(todo_list)
    print(f'Added: "{item}"')
def list_items():
    todo_list = load_todo_list()
    if not todo_list:
        print("Your TODO list is empty.")
    else:
        for idx, item in enumerate(todo_list, 1):
            print(f"{idx}. {item}")
def remove_item(item):
    todo_list = load_todo_list()
    try:
        todo_list.remove(item)
        save_todo_list(todo_list)
        print(f'Removed: "{item}"')
    except ValueError:
        print(f'Item not found: "{item}"')
if args.action == "add":
    if args.item:
        add_item(args.item)
    else:
        print("Please specify an item to add.")
elif args.action == "list":
    list_items()
elif args.action == "remove":
    if args.item:
        remove_item(args.item)
    else:
        print("Please specify an item to remove.")