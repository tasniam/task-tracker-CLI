# task-tracker-CLI

A simple command-line task manager built with Python.

This project is my implementation of the [roadmap.sh Task Tracker challenge](https://roadmap.sh/projects/task-tracker).

It allows users to manage tasks directly from the terminal, with task information saved locally in a JSON file.


## Features

- Add new tasks
- Update existing tasks
- Delete tasks
- Mark tasks as in-progress or done
- List all tasks
- Filter tasks by status (todo, in-progress, done)
- Automatically assign unique task IDs
- Store tasks locally in a JSON file


## Requirements

- Python 3

## How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/tasniam/task-tracker-CLI.git

## Usage

### Add a task
```bash
python task_cli.py add "Buy groceries"

## Storage

Tasks are stored in a `tasks.json` file in the project directory.

The file is automatically created when the application runs if it does not already exist.

## Technologies

- Python
- JSON
- Command-line interface (CLI)
