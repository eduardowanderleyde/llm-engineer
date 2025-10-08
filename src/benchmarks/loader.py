"""Benchmark loader utilities"""

import json
from pathlib import Path
from typing import List, Optional

from .base import Benchmark, BenchmarkTask, BenchmarkExample, TaskType


class BenchmarkLoader:
    """Load benchmarks from various formats"""
    
    @staticmethod
    def load_from_json(file_path: str) -> BenchmarkTask:
        """Load benchmark task from JSON file"""
        path = Path(file_path)
        
        if not path.exists():
            raise FileNotFoundError(f"Benchmark file not found: {file_path}")
        
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        return BenchmarkTask(**data)
    
    @staticmethod
    def load_benchmark_suite(benchmark_dir: str) -> Benchmark:
        """Load complete benchmark suite from directory"""
        path = Path(benchmark_dir)
        
        if not path.exists():
            raise FileNotFoundError(f"Benchmark directory not found: {benchmark_dir}")
        
        tasks: List[BenchmarkTask] = []
        
        # Load all JSON files in directory
        for json_file in path.glob("*.json"):
            try:
                task = BenchmarkLoader.load_from_json(str(json_file))
                tasks.append(task)
            except Exception as e:
                print(f"Warning: Failed to load {json_file}: {e}")
        
        return Benchmark(
            name="LLM Evaluation Suite",
            version="0.1.0",
            tasks=tasks,
            description="Comprehensive LLM evaluation benchmark"
        )
    
    @staticmethod
    def save_to_json(task: BenchmarkTask, file_path: str) -> None:
        """Save benchmark task to JSON file"""
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(task.model_dump(), f, indent=2, ensure_ascii=False)

