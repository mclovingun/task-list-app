"""
Rich CLI Task List Application
Beautiful terminal interface for task management
"""
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from rich.layout import Layout
from rich import box
from task_manager import TaskManager


console = Console()


def get_status_emoji(status: str) -> str:
    """Get emoji for task status"""
    emojis = {
        "pending": "⏳",
        "in-progress": "🔄",
        "completed": "✅"
    }
    return emojis.get(status, "❓")


def get_priority_emoji(priority: str) -> str:
    """Get emoji for task priority"""
    emojis = {
        "low": "🟢",
        "medium": "🟡",
        "high": "🔴"
    }
    return emojis.get(priority, "⚪")


def get_status_color(status: str) -> str:
    """Get color for task status"""
    colors = {
        "pending": "yellow",
        "in-progress": "blue",
        "completed": "green"
    }
    return colors.get(status, "white")


def display_tasks(task_manager: TaskManager, status_filter: str = None):
    """Display tasks in a beautiful table"""
    tasks = task_manager.get_tasks(status=status_filter)
    
    if not tasks:
        console.print("[yellow]No tasks found![/yellow]")
        return
    
    table = Table(title="📋 Task List", box=box.ROUNDED, show_header=True, header_style="bold magenta")
    table.add_column("ID", style="cyan", justify="center")
    table.add_column("Priority", justify="center")
    table.add_column("Title", style="bold")
    table.add_column("Description")
    table.add_column("Status", justify="center")
    table.add_column("Created", style="dim")
    
    for task in tasks:
        status_color = get_status_color(task.status)
        table.add_row(
            str(task.id),
            get_priority_emoji(task.priority),
            task.title,
            task.description[:40] + "..." if len(task.description) > 40 else task.description,
            f"{get_status_emoji(task.status)} [{status_color}]{task.status}[/{status_color}]",
            task.created_at.split("T")[0]
        )
    
    console.print(table)
    
    # Display statistics
    stats = task_manager.get_statistics()
    stats_text = f"Total: {stats['total']} | ⏳ Pending: {stats['pending']} | 🔄 In Progress: {stats['in_progress']} | ✅ Completed: {stats['completed']}"
    console.print(Panel(stats_text, title="Statistics", border_style="green"))


def add_task(task_manager: TaskManager):
    """Add a new task"""
    console.print(Panel("➕ [bold]Add New Task[/bold]", style="green"))
    
    title = Prompt.ask("📝 Task title")
    if not title:
        console.print("[red]Title cannot be empty![/red]")
        return
    
    description = Prompt.ask("📄 Description (optional)", default="")
    priority = Prompt.ask("⚡ Priority", choices=["low", "medium", "high"], default="medium")
    
    task = task_manager.add_task(title, description, priority)
    console.print(f"[green]✅ Task #{task.id} created successfully![/green]")


def update_task(task_manager: TaskManager):
    """Update an existing task"""
    console.print(Panel("✏️ [bold]Update Task[/bold]", style="blue"))
    
    task_id = Prompt.ask("Enter task ID")
    try:
        task_id = int(task_id)
    except ValueError:
        console.print("[red]Invalid task ID![/red]")
        return
    
    task = task_manager.get_task(task_id)
    if not task:
        console.print(f"[red]Task #{task_id} not found![/red]")
        return
    
    # Display current task
    console.print(f"\n[bold]Current task:[/bold]")
    console.print(f"Title: {task.title}")
    console.print(f"Description: {task.description}")
    console.print(f"Status: {task.status}")
    console.print(f"Priority: {task.priority}\n")
    
    # Get updates
    title = Prompt.ask("📝 New title (press Enter to skip)", default=task.title)
    description = Prompt.ask("📄 New description (press Enter to skip)", default=task.description)
    status = Prompt.ask("📊 New status", choices=["pending", "in-progress", "completed"], default=task.status)
    priority = Prompt.ask("⚡ New priority", choices=["low", "medium", "high"], default=task.priority)
    
    updated_task = task_manager.update_task(task_id, title=title, description=description, status=status, priority=priority)
    if updated_task:
        console.print(f"[green]✅ Task #{task_id} updated successfully![/green]")


def delete_task(task_manager: TaskManager):
    """Delete a task"""
    console.print(Panel("🗑️ [bold]Delete Task[/bold]", style="red"))
    
    task_id = Prompt.ask("Enter task ID to delete")
    try:
        task_id = int(task_id)
    except ValueError:
        console.print("[red]Invalid task ID![/red]")
        return
    
    task = task_manager.get_task(task_id)
    if not task:
        console.print(f"[red]Task #{task_id} not found![/red]")
        return
    
    console.print(f"\n[bold]Task to delete:[/bold] {task.title}")
    if Confirm.ask("Are you sure?", default=False):
        if task_manager.delete_task(task_id):
            console.print(f"[green]✅ Task #{task_id} deleted successfully![/green]")
    else:
        console.print("[yellow]Deletion cancelled[/yellow]")


def view_task_details(task_manager: TaskManager):
    """View detailed information about a task"""
    task_id = Prompt.ask("Enter task ID to view")
    try:
        task_id = int(task_id)
    except ValueError:
        console.print("[red]Invalid task ID![/red]")
        return
    
    task = task_manager.get_task(task_id)
    if not task:
        console.print(f"[red]Task #{task_id} not found![/red]")
        return
    
    # Create detailed view
    details = f"""
[bold]Title:[/bold] {task.title}
[bold]Description:[/bold] {task.description if task.description else '[dim]No description[/dim]'}
[bold]Status:[/bold] {get_status_emoji(task.status)} [{get_status_color(task.status)}]{task.status}[/{get_status_color(task.status)}]
[bold]Priority:[/bold] {get_priority_emoji(task.priority)} {task.priority}
[bold]Created:[/bold] {task.created_at}
[bold]Updated:[/bold] {task.updated_at}
    """
    
    console.print(Panel(details, title=f"Task #{task.id}", border_style="cyan"))


def main():
    """Main application loop"""
    task_manager = TaskManager()
    
    console.print(Panel.fit(
        "[bold magenta]📋 Task List Manager[/bold magenta]\n"
        "Powered by Rich 🎨",
        border_style="magenta"
    ))
    
    while True:
        console.print("\n[bold cyan]Main Menu:[/bold cyan]")
        console.print("1. 📋 View all tasks")
        console.print("2. 🔍 View task details")
        console.print("3. 📊 Filter by status")
        console.print("4. ➕ Add task")
        console.print("5. ✏️  Update task")
        console.print("6. 🗑️  Delete task")
        console.print("7. 🚪 Exit")
        
        choice = Prompt.ask("\nSelect an option", choices=["1", "2", "3", "4", "5", "6", "7"])
        
        if choice == "1":
            display_tasks(task_manager)
        elif choice == "2":
            view_task_details(task_manager)
        elif choice == "3":
            status = Prompt.ask("Filter by status", choices=["pending", "in-progress", "completed", "all"])
            if status == "all":
                display_tasks(task_manager)
            else:
                display_tasks(task_manager, status)
        elif choice == "4":
            add_task(task_manager)
        elif choice == "5":
            update_task(task_manager)
        elif choice == "6":
            delete_task(task_manager)
        elif choice == "7":
            console.print("[bold green]👋 Goodbye![/bold green]")
            break


if __name__ == "__main__":
    main()
