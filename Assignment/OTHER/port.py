from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt

console = Console()

class TodoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, title):
        task = {"id": len(self.tasks) + 1, "title": title, "status": "Pending"}
        self.tasks.append(task)
        console.print(f"[bold green]✔ Task '{title}' added successfully![/bold green]\n")

    def view_tasks(self):
        if not self.tasks:
            console.print("[bold yellow]⚠ No tasks found in your list.[/bold yellow]\n")
            return

        table = Table(title="📋 YOUR TASK LIST", title_style="bold magenta")
        table.add_column("ID", justify="center", style="cyan", no_wrap=True)
        table.add_column("Task Description", style="white")
        table.add_column("Status", justify="center")

        for task in self.tasks:
            status = "[bold green]Completed ✔[/bold green]" if task["status"] == "Completed" else "[bold red]Pending ✗[/bold red]"
            table.add_row(str(task["id"]), task["title"], status)

        console.print(table)
        print()

    def mark_completed(self, task_id):
        for task in self.tasks:
            if task["id"] == task_id:
                task["status"] = "Completed"
                console.print(f"[bold green]✔ Task {task_id} marked as completed![/bold green]\n")
                return
        console.print("[bold red]❌ Task ID not found.[/bold red]\n")

    def delete_task(self, task_id):
        for task in self.tasks:
            if task["id"] == task_id:
                self.tasks.remove(task)
                console.print(f"[bold red]🗑 Task {task_id} deleted successfully![/bold red]\n")
                return
        console.print("[bold red]❌ Task ID not found.[/bold red]\n")


def main():
    todo = TodoList()
    
    while True:
        console.print(Panel.fit("[bold blue]PYTHON TASK MANAGER[/bold blue]\n[dim]BCA OOP Demonstration[/dim]", border_style="blue"))
        console.print("[1] ➕ Add Task")
        console.print("[2] 👁 View Tasks")
        console.print("[3] ✔ Mark Task Completed")
        console.print("[4] 🗑 Delete Task")
        console.print("[5] 🚪 Exit")
        
        choice = Prompt.ask("\nSelect an option", choices=["1", "2", "3", "4", "5"])

        if choice == "1":
            title = Prompt.ask("Enter task description")
            if title.strip():
                todo.add_task(title.strip())
        elif choice == "2":
            todo.view_tasks()
        elif choice == "3":
            try:
                task_id = int(Prompt.ask("Enter Task ID to complete"))
                todo.mark_completed(task_id)
            except ValueError:
                console.print("[bold red]Please enter a valid number.[/bold red]\n")
        elif choice == "4":
            try:
                task_id = int(Prompt.ask("Enter Task ID to delete"))
                todo.delete_task(task_id)
            except ValueError:
                console.print("[bold red]Please enter a valid number.[/bold red]\n")
        elif choice == "5":
            console.print("[bold cyan]Exiting application. Goodbye![/bold cyan]")
            break

if __name__ == "__main__":
    main()