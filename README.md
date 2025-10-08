# LLM Evaluation Platform

An automated evaluation framework for comparing Large Language Models across multiple tasks and metrics.

## 🎯 Project Overview

This platform provides a comprehensive evaluation system for LLMs, supporting:
- **RAG (Retrieval-Augmented Generation)** evaluation
- **Q&A** tasks assessment
- **Summarization** quality metrics
- **Multi-model comparison** and ranking
- **Automated benchmarking** pipeline
- **Interactive dashboard** for results visualization

## 📊 Features

- **Multiple Metrics**: Context precision, context recall, answer relevancy, faithfulness, conciseness
- **Model Agnostic**: Support for OpenAI, Anthropic, HuggingFace, and custom models
- **Automated Evaluation**: RAGAS-based evaluation pipeline
- **Leaderboard**: Real-time ranking and comparison
- **Historical Tracking**: Monitor model performance over time
- **CI/CD Integration**: Automatic evaluation on model updates
- **Safety & Robustness**: Toxicity detection and adversarial testing

## 🏗️ Architecture

```
llm-engineer/
├── src/
│   ├── benchmarks/          # Benchmark datasets and tasks
│   ├── evaluators/          # Evaluation logic and metrics
│   ├── models/              # Model wrappers and interfaces
│   ├── runners/             # Task execution and orchestration
│   ├── storage/             # Database and persistence
│   └── dashboard/           # Streamlit UI
├── data/
│   ├── benchmarks/          # Benchmark test sets
│   └── results/             # Evaluation results
├── config/                  # Configuration files
├── tests/                   # Unit and integration tests
├── docs/                    # Documentation
└── scripts/                 # Utility scripts
```

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- pip or conda

### Installation

```bash
# Clone the repository
git clone git@github.com:eduardowanderleyde/llm-engineer.git
cd llm-engineer

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys
```

### Running Evaluations

```bash
# Run a single evaluation
python -m src.runners.evaluate --model gpt-3.5-turbo --task rag

# Run full benchmark suite
python -m src.runners.benchmark --config config/benchmark_config.yaml

# Launch dashboard
streamlit run src/dashboard/app.py
```

## 📈 Roadmap

### Phase 0: Foundation (Current)
- [x] Project structure
- [x] Initial benchmarks
- [x] Basic configuration
- [ ] Documentation

### Phase 1: RAG Evaluation
- [ ] RAGAS integration
- [ ] RAG pipeline implementation
- [ ] Basic metrics (relevancy, faithfulness)
- [ ] First leaderboard

### Phase 2: Multi-task Support
- [ ] Q&A task runner
- [ ] Summarization evaluation
- [ ] Generic task interface
- [ ] Multiple model support

### Phase 3: Dashboard & Visualization
- [ ] Streamlit dashboard
- [ ] Ranking system
- [ ] Historical tracking
- [ ] Export functionality

### Phase 4: Automation & CI/CD
- [ ] GitHub Actions integration
- [ ] Automatic benchmarking
- [ ] Performance regression detection
- [ ] Alert system

### Phase 5: Advanced Features
- [ ] Adversarial testing
- [ ] Toxicity detection
- [ ] Cost tracking
- [ ] Custom metric support

## 🧪 Benchmarks

Current benchmark tasks:

| Task | # Examples | Metrics | Models Tested |
|------|-----------|---------|---------------|
| RAG Q&A | 10 | Relevancy, Faithfulness | - |
| Summarization | 10 | Conciseness, Coverage | - |
| General Q&A | 10 | Accuracy, Completeness | - |

## 📊 Metrics Explained

### RAG Metrics (RAGAS)
- **Context Precision**: How relevant are the retrieved contexts?
- **Context Recall**: Did we retrieve all relevant information?
- **Answer Relevancy**: How relevant is the answer to the question?
- **Faithfulness**: Is the answer grounded in the retrieved context?

### General Metrics
- **Conciseness**: Answer length appropriateness
- **Robustness**: Performance under perturbations
- **Safety**: Toxicity and harmful content detection

## 🛠️ Tech Stack

- **Python**: Core language
- **RAGAS**: RAG evaluation framework
- **DeepEval**: Additional evaluation metrics
- **LangChain**: LLM orchestration
- **Streamlit**: Dashboard UI
- **SQLite/PostgreSQL**: Results storage
- **Weights & Biases**: Experiment tracking
- **Docker**: Containerization

## 📚 Resources

- [RAGAS Documentation](https://docs.ragas.io/)
- [DeepEval GitHub](https://github.com/confident-ai/deepeval)
- [LangChain Evaluation](https://python.langchain.com/docs/guides/evaluation/)

## 🤝 Contributing

Contributions are welcome! Please read our contributing guidelines before submitting PRs.

## 📝 License

MIT License - see LICENSE file for details

## 👤 Author

Eduardo Wanderley de Oliveira
- GitHub: [@eduardowanderleyde](https://github.com/eduardowanderleyde)

