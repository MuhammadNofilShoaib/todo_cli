"""
Task model representing a single todo item.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with the following attributes:
    - ID: Unique identifier (integer) assigned automatically
    - Title: Brief description of the task (string, required)
    - Description: Detailed explanation of the task (string, optional)
    - Status: Completion status (boolean, default: false/incomplete)
    """
    id: int
    title: str
    description: Optional[str] = None
    status: bool = False  # False means incomplete, True means complete

    def __post_init__(self):
        """Validate the task attributes after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")