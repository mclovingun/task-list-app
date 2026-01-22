"""
Core Task Manager Module
Handles task data persistence and CRUD operations for all interfaces
"""
import json
import os
from datetime import datetime
from typing import List, Dict, Optional
from dataclasses import dataclass, asdict


@dataclass
class Task:
    """Task data model"""
    id: int
    title: str
    description: str
    status: str  # pending, in-progress, completed
    priority: str  # low, medium, high
    created_at: str
    updated_at: str


class TaskManager:
    """Manages task storage and operations"""
    
    def __init__(self, storage_file: str = "tasks.json"):
        self.storage_file = storage_file
        self._ensure_storage_exists()
    
    def _ensure_storage_exists(self):
        """Create storage file if it doesn't exist"""
        if not os.path.exists(self.storage_file):
            with open(self.storage_file, 'w') as f:
                json.dump({"tasks": [], "next_id": 1}, f)
    
    def _load_data(self) -> Dict:
        """Load all data from storage"""
        with open(self.storage_file, 'r') as f:
            return json.load(f)
    
    def _save_data(self, data: Dict):
        """Save data to storage"""
        with open(self.storage_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def add_task(self, title: str, description: str = "", priority: str = "medium") -> Task:
        """Create a new task"""
        data = self._load_data()
        
        now = datetime.now().isoformat()
        task = Task(
            id=data["next_id"],
            title=title,
            description=description,
            status="pending",
            priority=priority,
            created_at=now,
            updated_at=now
        )
        
        data["tasks"].append(asdict(task))
        data["next_id"] += 1
        self._save_data(data)
        
        return task
    
    def get_tasks(self, status: Optional[str] = None, priority: Optional[str] = None) -> List[Task]:
        """Get all tasks, optionally filtered by status and/or priority"""
        data = self._load_data()
        tasks = [Task(**task_data) for task_data in data["tasks"]]
        
        if status:
            tasks = [t for t in tasks if t.status == status]
        
        if priority:
            tasks = [t for t in tasks if t.priority == priority]
        
        return tasks
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a specific task by ID"""
        data = self._load_data()
        for task_data in data["tasks"]:
            if task_data["id"] == task_id:
                return Task(**task_data)
        return None
    
    def update_task(self, task_id: int, **kwargs) -> Optional[Task]:
        """Update task fields"""
        data = self._load_data()
        
        for task_data in data["tasks"]:
            if task_data["id"] == task_id:
                # Update allowed fields
                for key in ["title", "description", "status", "priority"]:
                    if key in kwargs:
                        task_data[key] = kwargs[key]
                
                task_data["updated_at"] = datetime.now().isoformat()
                self._save_data(data)
                return Task(**task_data)
        
        return None
    
    def delete_task(self, task_id: int) -> bool:
        """Delete a task"""
        data = self._load_data()
        
        for i, task_data in enumerate(data["tasks"]):
            if task_data["id"] == task_id:
                data["tasks"].pop(i)
                self._save_data(data)
                return True
        
        return False
    
    def change_status(self, task_id: int, new_status: str) -> Optional[Task]:
        """Update task status"""
        if new_status not in ["pending", "in-progress", "completed"]:
            raise ValueError(f"Invalid status: {new_status}")
        
        return self.update_task(task_id, status=new_status)
    
    def get_statistics(self) -> Dict[str, int]:
        """Get task statistics"""
        tasks = self.get_tasks()
        return {
            "total": len(tasks),
            "pending": len([t for t in tasks if t.status == "pending"]),
            "in_progress": len([t for t in tasks if t.status == "in-progress"]),
            "completed": len([t for t in tasks if t.status == "completed"])
        }
