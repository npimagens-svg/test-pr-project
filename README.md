# Task Manager

A simple task manager CLI application with full CRUD support.

## Usage

```bash
# Add a task
python app.py add "Buy groceries" "Milk, eggs, bread"

# List all tasks
python app.py list

# Mark a task as complete
python app.py complete 1

# Delete a task
python app.py delete 1
```

## Data Storage

Tasks are stored in `tasks.json` in the project root.
