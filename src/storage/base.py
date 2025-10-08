"""Base storage interfaces"""

from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any
from datetime import datetime


class BaseStorage(ABC):
    """Abstract base class for result storage"""
    
    @abstractmethod
    def save_result(self, result: Dict[str, Any]) -> str:
        """Save evaluation result and return ID"""
        pass
    
    @abstractmethod
    def get_result(self, result_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve result by ID"""
        pass
    
    @abstractmethod
    def query_results(
        self,
        model: Optional[str] = None,
        task: Optional[str] = None,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> List[Dict[str, Any]]:
        """Query results with filters"""
        pass
    
    @abstractmethod
    def get_leaderboard(self, task: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get leaderboard rankings"""
        pass

