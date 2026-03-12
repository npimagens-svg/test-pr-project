"""Simple task manager application."""


def get_tasks():
    """Return list of tasks."""
    return []


def main():
    """Entry point."""
    tasks = get_tasks()
    print(f"You have {len(tasks)} tasks.")


if __name__ == "__main__":
    main()
