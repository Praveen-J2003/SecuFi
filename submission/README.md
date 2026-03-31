# SecuFi Gap Analyzer - Take-Home Project

This repository contains the implementation of the SecuFi Gap Analyzer, a tool designed to calculate household financial protection gaps (Emergency Fund and Life Cover).

## Project Structure
```
submission/
├── CONTEXT.md          # Part A: AI Context File
├── src/                # Part B: Core Logic
│   ├── __init__.py     # Package Init
│   ├── models.py       # Pydantic Data Models
│   ├── analyzer.py     # Gap Analysis Calculations
│   └── tests.py        # Unit Tests (Pytest)
├── prompts/            # Part C: AI Prompts & Skills
│   ├── system_prompt.md # SecuFi Agent Mission
│   └── skills/
│       └── indian-insurance-basics/
│           └── SKILL.md # Insurance Domain Knowledge
├── REFLECTION.md       # Part D: Task Reflection Log
└── README.md           # Setup Instructions
```

## Setup & Running the Code

### 1. Prerequisites
- Python 3.8 or higher.
- `pip` package manager.

### 2. Install Dependencies
This project uses **Pydantic** for data validation and **Pytest** for unit testing.
```bash
pip install pydantic pytest
```

### 3. Run the Gap Analysis Tests
The logic is verified using `pytest`. Run the following command from the root directory:
```bash
python -m pytest src/tests.py
```
This will execute the tests for the Sharma family, an "All Adequate" household, and edge cases (elderly zero-income households).

## Parts & Deliverables
- **Part A (Context)**: `CONTEXT.md` contains the engineering spec used to guide the AI.
- **Part B (Implementation)**: Python code in the `src/` directory.
- **Part C (Prompts & Skills)**: System prompts and insurance knowledge base located in `prompts/`.
- **Part D (Reflection)**: `REFLECTION.md` detailing the AI-assisted development process.
