# Contributing Guidelines

## Welcome!

Thank you for your interest in contributing to the LLM Evaluation Platform. This document provides guidelines and best practices for contributing.

## Getting Started

### Prerequisites

- Python 3.9 or higher
- Git
- Basic understanding of LLMs and evaluation metrics

### Setup Development Environment

```bash
# Clone the repository
git clone git@github.com:eduardowanderleyde/llm-engineer.git
cd llm-engineer

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt  # If available

# Set up pre-commit hooks (if configured)
pre-commit install

# Copy environment template
cp .env.example .env
# Edit .env with your API keys
```

## Development Workflow

### Branching Strategy

- `main`: Production-ready code
- `develop`: Integration branch for features
- `phase-N`: Phase-specific development branches
- `feature/*`: Individual feature branches
- `bugfix/*`: Bug fix branches

### Creating a Feature Branch

```bash
# Update main branch
git checkout main
git pull origin main

# Create feature branch
git checkout -b feature/your-feature-name

# Make changes and commit
git add .
git commit -m "Description of changes"

# Push to remote
git push origin feature/your-feature-name
```

### Commit Message Guidelines

Follow conventional commits format:

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples**:
```
feat(evaluators): add RAGAS integration for RAG evaluation

fix(models): handle timeout errors in API calls

docs(readme): update installation instructions
```

## Code Standards

### Python Style Guide

- Follow PEP 8
- Use type hints
- Maximum line length: 100 characters
- Use docstrings for all public functions/classes

### Code Formatting

```bash
# Format code with black
black src/ tests/

# Sort imports
isort src/ tests/

# Check with flake8
flake8 src/ tests/

# Type checking with mypy
mypy src/
```

### Docstring Format

```python
def evaluate_model(
    model: BaseModel,
    benchmark: Benchmark,
    metrics: List[str]
) -> List[EvaluationResult]:
    """
    Evaluate a model on a benchmark using specified metrics.
    
    Args:
        model: The model to evaluate
        benchmark: Benchmark containing test examples
        metrics: List of metric names to compute
        
    Returns:
        List of evaluation results for each example
        
    Raises:
        ValueError: If metrics are not supported
        ModelError: If model fails to generate predictions
        
    Example:
        >>> model = ModelFactory.create(config)
        >>> results = evaluate_model(model, benchmark, ["accuracy"])
    """
    pass
```

## Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src tests/

# Run specific test file
pytest tests/test_evaluators.py

# Run specific test
pytest tests/test_evaluators.py::test_ragas_evaluator
```

### Writing Tests

```python
import pytest
from src.evaluators import RAGASEvaluator

def test_ragas_evaluator_basic():
    """Test basic RAGAS evaluation"""
    evaluator = RAGASEvaluator()
    result = evaluator.evaluate(
        prediction="Paris is the capital of France.",
        ground_truth="Paris",
        context=["Paris is the capital and largest city of France."],
        question="What is the capital of France?"
    )
    
    assert "answer_relevancy" in result
    assert 0.0 <= result["answer_relevancy"] <= 1.0

@pytest.mark.asyncio
async def test_async_evaluation():
    """Test asynchronous evaluation"""
    # Test implementation
    pass
```

## Adding New Components

### Adding a New Model Provider

1. **Create model class** in `src/models/`:

```python
from src.models.base import BaseModel, ModelConfig, ModelResponse

class CustomModel(BaseModel):
    def __init__(self, config: ModelConfig):
        super().__init__(config)
        # Initialize your model
        
    async def generate(self, prompt: str, **kwargs) -> ModelResponse:
        # Implementation
        pass
        
    def estimate_cost(self, input_tokens: int, output_tokens: int) -> float:
        # Implementation
        pass
```

2. **Register in factory**:

```python
from src.models.factory import ModelFactory
from src.models.base import ModelProvider

ModelFactory.register(ModelProvider.CUSTOM, CustomModel)
```

3. **Add configuration** to `config/models_config.yaml`

4. **Write tests** in `tests/test_models.py`

### Adding a New Metric

1. **Create evaluator** in `src/evaluators/`:

```python
from src.evaluators.base import BaseEvaluator, Metric, MetricType

class CustomEvaluator(BaseEvaluator):
    def evaluate(self, prediction: str, **kwargs) -> Dict[str, float]:
        # Implementation
        return {"custom_metric": score}
    
    def get_supported_metrics(self) -> List[Metric]:
        return [
            Metric(
                name="custom_metric",
                type=MetricType.CUSTOM,
                description="Description of metric"
            )
        ]
```

2. **Integrate with pipeline**

3. **Add documentation**

4. **Write tests**

### Adding a New Benchmark

1. **Create JSON file** in `data/benchmarks/`:

```json
{
  "name": "task_name",
  "type": "task_type",
  "description": "Task description",
  "metrics": ["metric1", "metric2"],
  "examples": [
    {
      "id": "example_001",
      "question": "Question text",
      "ground_truth": "Expected answer",
      "context": ["context1", "context2"],
      "metadata": {}
    }
  ]
}
```

2. **Validate format**:

```python
from src.benchmarks import BenchmarkLoader

task = BenchmarkLoader.load_from_json("data/benchmarks/task_name.json")
```

3. **Add to benchmark suite configuration**

## Pull Request Process

### Before Submitting

- [ ] Code follows style guidelines
- [ ] All tests pass
- [ ] New tests added for new features
- [ ] Documentation updated
- [ ] No linting errors
- [ ] Commit messages follow guidelines

### PR Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
Describe testing performed

## Checklist
- [ ] Code follows style guidelines
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] No breaking changes (or documented)
```

### Review Process

1. Submit PR from feature branch to target branch
2. Automated checks run (CI/CD)
3. Code review by maintainers
4. Address feedback
5. Approval and merge

## Documentation

### Code Documentation

- All public APIs must have docstrings
- Complex logic should have inline comments
- Type hints required

### User Documentation

- Update README.md for user-facing changes
- Add examples to docs/
- Update ARCHITECTURE.md for structural changes

## Community Guidelines

- Be respectful and inclusive
- Provide constructive feedback
- Help others learn
- Ask questions when unclear

## Getting Help

- Open an issue for bugs or questions
- Check existing issues first
- Provide detailed information
- Include code examples when relevant

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

