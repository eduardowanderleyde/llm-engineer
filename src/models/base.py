"""Base model interfaces"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from pydantic import BaseModel as PydanticBaseModel, Field
from enum import Enum


class ModelProvider(str, Enum):
    """Supported model providers"""
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    HUGGINGFACE = "huggingface"
    CUSTOM = "custom"


class ModelConfig(PydanticBaseModel):
    """Model configuration"""
    name: str
    provider: ModelProvider
    temperature: float = 0.0
    max_tokens: int = 1000
    top_p: float = 1.0
    additional_params: Dict[str, Any] = Field(default_factory=dict)


class ModelResponse(PydanticBaseModel):
    """Model response wrapper"""
    content: str
    model: str
    provider: str
    tokens_used: Optional[int] = None
    cost: Optional[float] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)


class BaseModel(ABC):
    """Abstract base class for LLM models"""
    
    def __init__(self, config: ModelConfig):
        self.config = config
    
    @abstractmethod
    async def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        **kwargs
    ) -> ModelResponse:
        """Generate response from the model"""
        pass
    
    @abstractmethod
    def estimate_cost(self, input_tokens: int, output_tokens: int) -> float:
        """Estimate cost for given token counts"""
        pass
    
    def get_name(self) -> str:
        """Get model name"""
        return self.config.name
    
    def get_provider(self) -> str:
        """Get provider name"""
        return self.config.provider.value

