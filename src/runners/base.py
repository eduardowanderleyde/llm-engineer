"""Base runner classes"""

from typing import List, Optional
from pydantic import BaseModel, Field


class RunConfig(BaseModel):
    """Configuration for evaluation runs"""
    run_id: str
    models: List[str]
    tasks: List[str]
    batch_size: int = 5
    parallel_requests: int = 3
    retry_failed: bool = True
    save_intermediate: bool = True
    output_dir: str = "data/results"


class TaskRunner:
    """Base task runner"""
    
    def __init__(self, config: RunConfig):
        self.config = config
    
    async def run(self):
        """Execute the evaluation run"""
        raise NotImplementedError("Subclasses must implement run()")

