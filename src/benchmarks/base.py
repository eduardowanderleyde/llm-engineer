"""Base classes for benchmarks"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum


class TaskType(str, Enum):
    """Supported task types"""
    RAG_QA = "rag_qa"
    SUMMARIZATION = "summarization"
    GENERAL_QA = "general_qa"
    CONVERSATION = "conversation"


class BenchmarkExample(BaseModel):
    """Single benchmark example"""
    id: str
    question: str
    ground_truth: Optional[str] = None
    context: Optional[List[str]] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)


class BenchmarkTask(BaseModel):
    """Benchmark task definition"""
    name: str
    type: TaskType
    description: str
    examples: List[BenchmarkExample]
    metrics: List[str]
    
    def __len__(self) -> int:
        return len(self.examples)
    
    def get_example(self, idx: int) -> BenchmarkExample:
        """Get example by index"""
        return self.examples[idx]


class Benchmark(BaseModel):
    """Complete benchmark suite"""
    name: str
    version: str
    tasks: List[BenchmarkTask]
    description: Optional[str] = None
    
    def get_task(self, task_name: str) -> Optional[BenchmarkTask]:
        """Get task by name"""
        for task in self.tasks:
            if task.name == task_name:
                return task
        return None
    
    def total_examples(self) -> int:
        """Get total number of examples across all tasks"""
        return sum(len(task) for task in self.tasks)

