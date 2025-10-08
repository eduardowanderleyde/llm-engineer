"""Tests for benchmark loading and management"""

import pytest
from pathlib import Path
from src.benchmarks import BenchmarkLoader, BenchmarkTask, TaskType


def test_load_rag_qa_benchmark():
    """Test loading RAG QA benchmark"""
    task = BenchmarkLoader.load_from_json("data/benchmarks/rag_qa.json")
    
    assert task.name == "rag_qa"
    assert task.type == TaskType.RAG_QA
    assert len(task.examples) == 10
    assert "context_precision" in task.metrics


def test_load_summarization_benchmark():
    """Test loading summarization benchmark"""
    task = BenchmarkLoader.load_from_json("data/benchmarks/summarization.json")
    
    assert task.name == "summarization"
    assert task.type == TaskType.SUMMARIZATION
    assert len(task.examples) == 10


def test_load_general_qa_benchmark():
    """Test loading general QA benchmark"""
    task = BenchmarkLoader.load_from_json("data/benchmarks/general_qa.json")
    
    assert task.name == "general_qa"
    assert task.type == TaskType.GENERAL_QA
    assert len(task.examples) == 10


def test_benchmark_example_structure():
    """Test benchmark example has required fields"""
    task = BenchmarkLoader.load_from_json("data/benchmarks/rag_qa.json")
    example = task.examples[0]
    
    assert example.id
    assert example.question
    assert example.ground_truth
    assert example.context is not None
    assert isinstance(example.metadata, dict)


def test_load_benchmark_suite():
    """Test loading complete benchmark suite"""
    benchmark = BenchmarkLoader.load_benchmark_suite("data/benchmarks")
    
    assert len(benchmark.tasks) >= 3
    assert benchmark.total_examples() >= 30


def test_get_task_by_name():
    """Test retrieving task by name"""
    benchmark = BenchmarkLoader.load_benchmark_suite("data/benchmarks")
    task = benchmark.get_task("rag_qa")
    
    assert task is not None
    assert task.name == "rag_qa"


def test_invalid_benchmark_path():
    """Test error handling for invalid path"""
    with pytest.raises(FileNotFoundError):
        BenchmarkLoader.load_from_json("data/benchmarks/nonexistent.json")

