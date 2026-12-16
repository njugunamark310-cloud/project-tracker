def find_user(users, name):
    for user in users:
        if user.name.lower() == name.strip().lower():
            return user 
    raise ValueError(f"No user named '{name}'")


def find_project(projects, title):
    for project in projects:
        if project.title.lower() == title.strip().lower():
            return project
    raise ValueError(f"No project titled '{title}'")

def find_task(project, title):
    for task in project.tasks:
        if task.title.lower() == title.strip().lower():
            return task
    raise ValueError(f"No task titled '{title}' in {project.title}")
