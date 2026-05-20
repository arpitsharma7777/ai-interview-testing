# AI Interview Backend - Testing & Reliability Engineering System

Welcome to the Testing & Reliability Engineering system for the AI Interview backend. This project is built using **FastAPI** and showcases best practices in modern web services, mock integration pipelines, custom normalization metrics, and robust unit, integration, and edge-case testing suites.

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have **Python 3.8+** installed on your system.

### 2. Installation
To install the project dependencies, run the following command in your terminal:

```bash
pip install -r requirements.txt
```

---

## 🧪 Running the Test Suite

We use `pytest` with `pytest-asyncio` for executing asynchronous integration and edge case tests.

To run all tests in the project, execute:

```bash
pytest
```

---

## 📊 Generating Coverage Reports

To analyze the code coverage of the application and verify our test suite reliability, use `pytest-cov`.

### 1. Terminal Coverage Report
To view a detailed statement-by-statement coverage report directly in the terminal:

```bash
pytest --cov=app --cov-report=term-missing
```

### 2. HTML Coverage Report
To generate an interactive HTML report to visually inspect covered and uncovered lines:

```bash
pytest --cov=app --cov-report=html
```

This will generate a `htmlcov/` directory. You can open `htmlcov/index.html` in your browser to explore the visual coverage map.

---

## 📂 Project Architecture

```directory
app/
├── evaluation/
│   └── scorer.py       # Score normalization logic (0-100 percentage)
├── services/
│   └── llm.py          # Bedrock LLM integrations and service layers
├── main.py             # FastAPI App with POST /submit-answer
└── pipeline.py         # Mock Whisper STT -> Bedrock LLM process pipeline
tests/
├── edge_cases/
│   └── test_llm_timeout.py      # Resiliency & 503 recovery on timeout
├── integration/
│   ├── test_stt_to_llm_pipeline.py  # End-to-end integration mapping
│   └── test_submit_answer.py        # /submit-answer integration tests
└── unit/
    └── test_scorer.py  # Thorough unit testing of normalizer
```
