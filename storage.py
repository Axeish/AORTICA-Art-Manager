import json
from pathlib import Path
from typing import List, Dict, Any
from models import Project, Item, Idea, Reminder

class Storage:
    def __init__(self, data_file: str = "data.json"):
        self.data_file = Path(data_file)
        self.data = self._load()
    
    def _load(self) -> Dict[str, List[Dict]]:
        if self.data_file.exists():
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return {"projects": [], "items": [], "ideas": [], "reminders": []}
    
    def _save(self):
        with open(self.data_file, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def add_project(self, project: Project):
        self.data["projects"].append(project.__dict__)
        self._save()
    
    def add_item(self, item: Item):
        self.data["items"].append(item.__dict__)
        self._save()
    
    def add_idea(self, idea: Idea):
        self.data["ideas"].append(idea.__dict__)
        self._save()
    
    def add_reminder(self, reminder: Reminder):
        self.data["reminders"].append(reminder.__dict__)
        self._save()
    
    def get_projects(self) -> List[Project]:
        return [Project(**p) for p in self.data["projects"]]
    
    def get_items(self, project_id: str = None) -> List[Item]:
        items = [Item(**i) for i in self.data["items"]]
        if project_id:
            return [i for i in items if i.project_id == project_id]
        return items
    
    def get_ideas(self) -> List[Idea]:
        return [Idea(**i) for i in self.data["ideas"]]
    
    def get_reminders(self, pending_only: bool = False) -> List[Reminder]:
        reminders = [Reminder(**r) for r in self.data["reminders"]]
        if pending_only:
            return [r for r in reminders if not r.completed]
        return reminders
    
    def update_item_status(self, item_id: str, new_status: str):
        for item in self.data["items"]:
            if item["id"] == item_id:
                item["status"] = new_status
                self._save()
                return True
        return False
    
    def complete_reminder(self, reminder_id: str):
        for reminder in self.data["reminders"]:
            if reminder["id"] == reminder_id:
                reminder["completed"] = True
                self._save()
                return True
        return False
