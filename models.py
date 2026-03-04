from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional
from enum import Enum

class ItemStatus(Enum):
    STUDY = "Study"
    SKETCH = "Sketch"
    LINEART = "Lineart"
    COLOR = "Color"
    FINAL = "Final"
    MERCHANDIZED = "Merchandized"
    POSTED_PAT = "Posted Pat"
    POSTED_SOCIAL = "Posted Social"
    POSTED_SHOP = "Posted Shop"
    
    @property
    def progress_percentage(self):
        progress_map = {
            "Study": 0,
            "Sketch": 20,
            "Lineart": 40,
            "Color": 60,
            "Final": 100,
            "Merchandized": 100,
            "Posted Pat": 100,
            "Posted Social": 100,
            "Posted Shop": 100
        }
        return progress_map[self.value]

@dataclass
class Project:
    id: str
    name: str
    description: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

@dataclass
class Item:
    id: str
    name: str
    project_id: str
    status: str = ItemStatus.STUDY.value
    notes: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    
    @property
    def progress(self):
        return ItemStatus[self.status.upper().replace(" ", "_")].progress_percentage

@dataclass
class Idea:
    id: str
    content: str
    tags: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

@dataclass
class Reminder:
    id: str
    title: str
    scheduled_time: str
    completed: bool = False
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
