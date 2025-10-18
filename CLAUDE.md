# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is a tutorial/learning repository for the Anthropic API, containing Python scripts and Jupyter notebooks demonstrating various features and capabilities of the Claude AI API. The codebase focuses on practical examples of API usage, prompt engineering, tool use, and evaluations.

## Environment Setup

**Required Environment Variables:**
- `ANTHROPIC_API_KEY`: Your Anthropic API key (stored in `.env` file)

**Dependencies:**
- `anthropic`: Main SDK for Anthropic API
- `python-dotenv`: For loading environment variables

All scripts use `dotenv` to load environment variables from `.env` file. Never commit the `.env` file.

## Running Examples

**Python Scripts:**
```bash
# Simple chatbot with conversation history
python simple_chatbot.py

# Async chatbot with streaming responses and colored output
python async_chatbot.py
```

**Jupyter Notebooks:**
```bash
# Start Jupyter and navigate to desired notebook
jupyter notebook
```

Then open any of:
- `api_fundamentals/01_getting_started.ipynb` - Basic API usage, message format, models & parameters
- `02_prompt_eng.ipynb` - Prompt engineering techniques with system prompts and prefills
- `tool_use.ipynb` - Tool/function calling capabilities
- `03_intro_to_evals.ipynb` - Evaluation frameworks and accuracy testing

## Code Architecture

### Core Patterns

**1. API Client Initialization**
All files follow this pattern:
```python
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic()  # API key loaded from environment
```

**2. Message Format**
The API uses a messages array with role-based structure:
```python
messages = [
    {"role": "user", "content": "..."},
    {"role": "assistant", "content": "..."}  # Optional prefill
]
```

**3. Conversation State Management**
- `simple_chatbot.py`: Uses `conversation_history` list to maintain context
- `async_chatbot.py`: Uses `conversation` list and implements streaming responses

### Key Concepts Demonstrated

**Prompt Engineering (`02_prompt_eng.ipynb`):**
- System prompts for role/behavior customization
- Prefilling assistant responses to guide output format
- Multi-turn conversations with conversation history
- Stop sequences for controlling output termination

**Tool Use (`tool_use.ipynb`):**
- Tool definitions with JSON schema for input validation
- Tool choice control (`"any"` to force tool usage)
- Multi-step tool calling (tool request → execution → result)
- System prompts to control when tools should be used
- Pattern: Check `response.stop_reason == "tool_use"` to detect tool calls

**Evaluations (`03_intro_to_evals.ipynb`):**
- Golden answer datasets for testing
- Accuracy calculation by comparing model outputs to expected results
- Prompt testing across different model versions
- Pattern: Build prompt function → Apply to eval data → Calculate metrics

### Model Parameters

**Common patterns in codebase:**
- `model`: Typically `"claude-3-haiku-20240307"` for fast responses, `"claude-3-opus-20240229"` for complex tasks
- `max_tokens`: Controls maximum response length (not known to model during generation)
- `temperature`: Set to `0.0` for deterministic outputs in evals
- `stream`: Set to `True` for streaming responses (used in `async_chatbot.py`)
- `stop_sequences`: Array of strings to halt generation early

### Helper Function Pattern

The notebooks commonly define wrapper functions:
```python
def get_completion(prompt, system_prompt="", prefill=""):
    # Wraps client.messages.create for cleaner code
```

This pattern simplifies repeated API calls during experimentation.

## File Organization

- Root level: Simple standalone examples (`simple_chatbot.py`, `async_chatbot.py`)
- `api_fundamentals/`: Foundational API concepts in Jupyter notebooks
- Numbered notebooks (`02_`, `03_`): Sequential tutorial progression
- Each notebook is self-contained with its own imports and helper functions
