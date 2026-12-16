import argparse
import sys

from rich.console import Console
from rich.table import Table

from tracker.models import User, Project
from tracker.storage import load_data, save_data
from tracker.utils import find_user, find_project

console = Console()

def add_user(args, users, projects):
    if any(u.name.lower() == args.name.strip().lower() for u in users):
        raise ValueError(f"Added user '{args.email}' already exists")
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
    

