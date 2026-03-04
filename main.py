#!/usr/bin/env python3
import uuid
from datetime import datetime
from storage import Storage
from models import Project, Item, Idea, Reminder, ItemStatus

def generate_id():
    return str(uuid.uuid4())[:8]

def main_menu():
    print("\n=== Creative Project Manager ===")
    print("1. Post Schedule Reminder")
    print("2. Ideas Bag Storage")
    print("3. Create Art Schedule Reminder")
    print("4. Track Items & Progress")
    print("0. Exit")
    return input("\nChoose option: ").strip()

def post_reminder(storage: Storage):
    print("\n--- Schedule Reminder ---")
    title = input("Reminder title: ")
    scheduled_time = input("Schedule time (YYYY-MM-DD HH:MM): ")
    
    reminder = Reminder(
        id=generate_id(),
        title=title,
        scheduled_time=scheduled_time
    )
    storage.add_reminder(reminder)
    print(f"✓ Reminder created: {title}")

def ideas_bag(storage: Storage):
    print("\n--- Ideas Bag ---")
    print("1. Add new idea")
    print("2. View all ideas")
    choice = input("Choose: ").strip()
    
    if choice == "1":
        content = input("Idea: ")
        tags = input("Tags (comma-separated): ").split(",")
        tags = [t.strip() for t in tags if t.strip()]
        
        idea = Idea(id=generate_id(), content=content, tags=tags)
        storage.add_idea(idea)
        print("✓ Idea saved!")
    
    elif choice == "2":
        ideas = storage.get_ideas()
        if not ideas:
            print("No ideas yet.")
        for idea in ideas:
            print(f"\n[{idea.id}] {idea.content}")
            if idea.tags:
                print(f"  Tags: {', '.join(idea.tags)}")

def art_schedule(storage: Storage):
    print("\n--- Art Schedule Reminder ---")
    post_reminder(storage)

def track_items(storage: Storage):
    print("\n--- Track Items & Progress ---")
    print("1. Create new project")
    print("2. Add item to project")
    print("3. Update item status")
    print("4. View all items")
    choice = input("Choose: ").strip()
    
    if choice == "1":
        name = input("Project name: ")
        description = input("Description: ")
        project = Project(id=generate_id(), name=name, description=description)
        storage.add_project(project)
        print(f"✓ Project created: {name}")
    
    elif choice == "2":
        projects = storage.get_projects()
        if not projects:
            print("No projects. Create one first.")
            return
        
        print("\nProjects:")
        for p in projects:
            print(f"  [{p.id}] {p.name}")
        
        project_id = input("\nProject ID: ").strip()
        name = input("Item name: ")
        notes = input("Notes (optional): ")
        
        item = Item(id=generate_id(), name=name, project_id=project_id, notes=notes)
        storage.add_item(item)
        print(f"✓ Item added: {name}")
    
    elif choice == "3":
        items = storage.get_items()
        if not items:
            print("No items yet.")
            return
        
        print("\nItems:")
        for item in items:
            print(f"  [{item.id}] {item.name} - {item.status} ({item.progress}%)")
        
        item_id = input("\nItem ID: ").strip()
        print("\nStatuses:")
        for i, status in enumerate(ItemStatus, 1):
            print(f"  {i}. {status.value} ({status.progress_percentage}%)")
        
        status_choice = input("Choose status number: ").strip()
        statuses = list(ItemStatus)
        if status_choice.isdigit() and 1 <= int(status_choice) <= len(statuses):
            new_status = statuses[int(status_choice) - 1].value
            if storage.update_item_status(item_id, new_status):
                print(f"✓ Status updated to {new_status}")
            else:
                print("Item not found.")
    
    elif choice == "4":
        projects = storage.get_projects()
        if not projects:
            print("No projects yet.")
            return
        
        for project in projects:
            print(f"\n📁 {project.name}")
            if project.description:
                print(f"   {project.description}")
            
            items = storage.get_items(project.id)
            if items:
                for item in items:
                    print(f"   • {item.name} - {item.status} ({item.progress}%)")
                    if item.notes:
                        print(f"     Notes: {item.notes}")
            else:
                print("   (no items)")

def main():
    storage = Storage()
    
    while True:
        choice = main_menu()
        
        if choice == "1":
            post_reminder(storage)
        elif choice == "2":
            ideas_bag(storage)
        elif choice == "3":
            art_schedule(storage)
        elif choice == "4":
            track_items(storage)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
