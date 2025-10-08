"""Model factory for creating model instances"""

from typing import Dict, Type
from .base import BaseModel, ModelConfig, ModelProvider


class ModelFactory:
    """Factory for creating model instances"""
    
    _registry: Dict[ModelProvider, Type[BaseModel]] = {}
    
    @classmethod
    def register(cls, provider: ModelProvider, model_class: Type[BaseModel]):
        """Register a model class for a provider"""
        cls._registry[provider] = model_class
    
    @classmethod
    def create(cls, config: ModelConfig) -> BaseModel:
        """Create a model instance based on configuration"""
        if config.provider not in cls._registry:
            raise ValueError(f"Unsupported model provider: {config.provider}")
        
        model_class = cls._registry[config.provider]
        return model_class(config)
    
    @classmethod
    def list_providers(cls) -> list[str]:
        """List all registered providers"""
        return [provider.value for provider in cls._registry.keys()]

