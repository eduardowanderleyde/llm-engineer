"""Base evaluator classes"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field
from enum import Enum


class MetricType(str, Enum):
    """Types of evaluation metrics"""
    RAG = "rag"
    GENERATION = "generation"
    SAFETY = "safety"
    CUSTOM = "custom"


class Metric(BaseModel):
    """Metric definition"""
    name: str
    type: MetricType
    description: str
    score_range: tuple[float, float] = (0.0, 1.0)


class EvaluationResult(BaseModel):
    """Result of an evaluation"""
    example_id: str
    model: str
    task: str
    question: str
    prediction: str
    ground_truth: Optional[str] = None
    metrics: Dict[str, float] = Field(default_factory=dict)
    metadata: Dict[str, Any] = Field(default_factory=dict)
    
    def get_metric(self, metric_name: str) -> Optional[float]:
        """Get specific metric value"""
        return self.metrics.get(metric_name)
    
    def add_metric(self, metric_name: str, value: float):
        """Add a metric to results"""
        self.metrics[metric_name] = value


class BaseEvaluator(ABC):
    """Abstract base class for evaluators"""
    
    @abstractmethod
    def evaluate(
        self,
        prediction: str,
        ground_truth: Optional[str] = None,
        context: Optional[List[str]] = None,
        question: Optional[str] = None,
        **kwargs
    ) -> Dict[str, float]:
        """Evaluate a prediction and return metrics"""
        pass
    
    @abstractmethod
    def get_supported_metrics(self) -> List[Metric]:
        """Get list of supported metrics"""
        pass

