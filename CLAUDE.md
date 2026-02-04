# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Aether-Forge is an ML/DL model training and deployment launcher focused on building semantic matching models. The current task (Task 001) is a binary classifier for evaluating search prompt-to-results matching.

## Development Commands

```bash
# Environment setup
uv venv && source .venv/bin/activate

# Install dependencies (managed by uv)
uv pip install -e .

# Run baseline test
python src/matcher_baseline.py
```

## Code Style: R-Script Linear Scripting

This project follows a **linear, atomic scripting style** inspired by R data analysis workflows:

1. **No error suppression** - Never use try/except to hide errors. Prefer early crashes with full tracebacks. Errors are bugs to fix, not things to catch.

2. **Flat execution flow** - Avoid nested functions, complex class hierarchies, or deep if-else branching. Code should read like a linear narrative.

3. **Atomic step scripts** - Split tasks into numbered scripts where each step's output becomes the next step's input:
   ```
   01_load_and_clean.py → 02_embedding_gen.py → 03_train.py → 04_eval.py
   ```

4. **Strict output mapping** - All outputs go to: `output/<task_name>/<script_name_no_ext>/*`
   - Generate rich intermediate artifacts (pkl, csv, png) for debugging and analysis
   - Never scatter files in the root directory

5. **Code annotations** - Key optimization code must include:
   - `[Theory]`: Why this change is being made
   - `[Expectation]`: Expected impact on metrics

## Architecture

```
src/                    # Model logic and training scripts
docs/tasks/             # Task specifications (Status, Objective, Dataset, Metrics)
data/                   # Training/test datasets (JSONL format)
output/                 # Generated outputs (gitignored)
```

## Task Protocol

All tasks are documented in `docs/tasks/<number>-<name>.md` with required fields:
- Status (Draft/In-Progress/Completed)
- Objective
- Dataset structure and source
- Baseline approach
- Success metrics (Accuracy, F1, etc.)

## Tech Stack

- **Python 3.14** with `uv` package manager
- **PyTorch** + **Transformers** for model development
- **Sentence-Transformers** for embeddings
- **Hugging Face Hub** for deployment (code must include `push_to_hub` capability)

## Agent Workflow

1. **Read task spec first** - Before modifying any code in `src/`, read the corresponding task document in `docs/tasks/`. If code changes conflict with task objectives, do not proceed.

2. **Role awareness**:
   - **Architect**: Maintains `/src` structure and model class definitions
   - **Trainer**: Focuses on loss functions, optimizers, hyperparameter tuning
   - **Evaluator**: Builds benchmarks and accuracy reports

3. **Proactive validation** - After completing training code, always propose running the validation set test. Don't wait to be asked.

## Key Constraints

- All dependencies via `uv` - sync changes to `pyproject.toml`
- Never modify environment variables directly
- Use relative paths from project root - no hardcoded absolute paths
- Dataset transformations only - never modify original input data
- Training loops must include logging and checkpointing
- Every training script needs a companion `eval_quick.py` for validation
