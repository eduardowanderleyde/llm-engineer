"""Setup configuration for LLM Evaluation Platform"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name="llm-evaluation-platform",
    version="0.1.0",
    author="Eduardo Wanderley de Oliveira",
    author_email="",
    description="Automated evaluation framework for Large Language Models",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/eduardowanderleyde/llm-engineer",
    packages=find_packages(exclude=["tests*", "docs*"]),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.9",
    install_requires=[
        "python-dotenv>=1.0.0",
        "pydantic>=2.5.0",
        "pyyaml>=6.0.1",
        "openai>=1.12.0",
        "anthropic>=0.18.1",
        "langchain>=0.1.9",
        "ragas>=0.1.5",
        "streamlit>=1.31.0",
        "pandas>=2.2.0",
        "numpy>=1.26.3",
    ],
    extras_require={
        "dev": [
            "pytest>=8.0.0",
            "pytest-cov>=4.1.0",
            "pytest-asyncio>=0.23.4",
            "black>=24.1.1",
            "flake8>=7.0.0",
            "mypy>=1.8.0",
            "isort>=5.13.2",
        ],
    },
    entry_points={
        "console_scripts": [
            "llm-eval=scripts.run_evaluation:main",
        ],
    },
)

