import argparse
import sys

from rich.console import Console
from rich.table import Table

from tracker.models import User, Project, Task
from tracker.storage import load_data, save_data
from tracker.utils import find_user, find_project, find_task

console = Console()

def add_user(args, users, projects):
    if any(u.name.lower() == args.name.strip().lower() for u in users):
        raise ValueError(f"User '{args.name}' already exists")
    users.append(User(args.name, args.email))
    save_data(users, projects)
    console.print(f"Added user {args.name}", style="green")

def list_users(args, users, projects):
    table = Table("Name", "Email")
    for user in users:
        table.add_row(user.name, user.email)
    console.print(table)

def add_projects(args, users, projects):
    owner = find_user(users, args.user)
    if any(p.title.lower() == args.title.strip().lower() for p in projects):
        raise ValueError(f"Project '{args.title}' already exists")
    projects.append(Project(args.title, owner.id, args.description, args.due))
    save_data(users, projects)
    console.print(f"Added project {args.title}", style="green")

def list_projects(args, users, projects):
    found = projects
    if args.user:
        owner = find_user(users, args.user)
        found = [p for p in found if p.owner_id == owner.id]
    if args.search:
         found = [p for p in found if args.search.lower() in p.title.lower()]
    table = Table("Title", "Description", "Due", "Tasks")
    for p in found:
           table.add_row(p.title, p.description, p.due_date or "-", str(len(p.tasks)))
    console.print(table)

def add_task (args, users, projects):
    project = find_project(projects, args.project)
    if any(t.title.lower() == args.title.strip().lower() for t in project.tasks):
        raise ValueError(f"Task '{args.title}' already exists")
    names = [find_user(users, n).name for n in args.contributor]
    project.add_task(Task(args.title, contributors=names))
    save_data(users, projects)
    console.print(f"Added task {args.title}", style="green")

def list_tasks(args, users, projects):
    projects = find_project(projects, args.project)
    table = Table("Title", "Status", "Contributors")
    for task in projects.tasks:
         table.add_row(task.title, task.status, ", ".join(task.contributors))
    console.print(table)

def complete_task(args, users, projects):
    task = find_task(find_project(projects, args.project), args.title)
    task.complete()
    save_data(users, projects)
    console.print(f"Completed {task.title}", style="green")


def assign_task(args, users, projects):
    task = find_task(find_project(projects, args.project), args.title)
    name = find_user(users, args.user).name
    if name not in task.contributors:
        task.contributors.append(name)
    save_data(users, projects)
    console.print(f"Assigned {name} to {task.title}", style="green")

def edit_project(args, users, projects):
    project = find_project(projects, args.project)
    if args.new_title is not None:
        new = args.new_title.strip().lower()
        if any(p is not project and p.title.lower() == new for p in projects):
            raise ValueError(f"Project '{args.new_title}' already exists")
        project.title = args.new_title
    if args.description is not None:
        project.description = args.description
    if args.due is not None:
        project.due_date = args.due
    save_data(users, projects)
    console.print(f"Updated project {project.title}", style="green")


def edit_task(args, users, projects):
    project = find_project(projects, args.project)
    task = find_task(project, args.title)
    if args.new_title is not None:
        new = args.new_title.strip().lower()
        if any(t is not task and t.title.lower() == new for t in project.tasks):
            raise ValueError(f"Task '{args.new_title}' already exists")
        task.title = args.new_title
    if args.status is not None:
        task.status = args.status
    save_data(users, projects)
    console.print(f"Updated task {task.title}", style="green")


def build_parser():
    parser = argparse.ArgumentParser(description="project tracker")
    commands = parser.add_subparsers(dest="command", required=True)

    cmd = commands.add_parser("add-user", help="Create a user")
    cmd.add_argument("--name", required=True)
    cmd.add_argument("--email", default="")
    cmd.set_defaults(func=add_user)

    cmd = commands.add_parser("list-users", help="Show all users")
    cmd.set_defaults(func=list_users)

    cmd = commands.add_parser("add-project", help="Add a project to a user")
    cmd.add_argument("--user", required=True)
    cmd.add_argument("--title", required=True)
    cmd.add_argument("--description", default="")
    cmd.add_argument("--due", help="for example '20 Dec 2026'")
    cmd.set_defaults(func=add_projects)

    cmd = commands.add_parser("list-projects", help="Show or search projects")
    cmd.add_argument("--user")
    cmd.add_argument("--search")
    cmd.set_defaults(func=list_projects)

    for command, func in  [("add-task", add_task), ("complete-task", complete_task),
                          ("assign-task", assign_task)]:
        cmd = commands.add_parser(command, help=command.replace("-", " "))
        cmd.add_argument("--project", required=True)
        cmd.add_argument("--title", required=True)
        cmd.set_defaults(func=func)
        if func == add_task:
            cmd.add_argument("--contributor", action="append", default=[])
        if func == assign_task:
            cmd.add_argument("--user", required=True)

    cmd = commands.add_parser("list-tasks", help="Show a project's tasks")
    cmd.add_argument("--project", required=True)
    cmd.set_defaults(func=list_tasks)

    cmd = commands.add_parser("edit-project", help="Change a project")
    cmd.add_argument("--project", required=True)
    cmd.add_argument("--new-title")
    cmd.add_argument("--description")
    cmd.add_argument("--due")
    cmd.set_defaults(func=edit_project)

    cmd = commands.add_parser("edit-task", help="Change a task")
    cmd.add_argument("--project", required=True)
    cmd.add_argument("--title", required=True)
    cmd.add_argument("--new-title")
    cmd.add_argument("--status")
    cmd.set_defaults(func=edit_task)
    return parser

def main():
    args = build_parser().parse_args()
    try:
        users, projects = load_data()
        args.func(args, users, projects)
    except ValueError as error:
        console.print(f"Error: {error}", style="red")
        sys.exit(1)

if __name__ == "__main__":
    main()
    

