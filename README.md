# Python → Optimized C++ Translator

Translates Python code to high-performance C++, then compiles and runs it so you can compare speed and behavior across models and providers.

**What it does:** Paste Python code (or point to a file). The tool uses an LLM to generate equivalent C++, optionally compiles it with a local C++ compiler, and runs it with timing. Supports multiple providers (OpenAI, Anthropic, Gemini, Grok, OpenRouter, Ollama) for model comparison.

## Concepts

- Model selection and multi-provider APIs
- Code generation and benchmarking
- Performance evaluation (technical and business metrics)

## Setup

### Prerequisites

- Python 3.11+
- C++ compiler (e.g. clang++ or g++) for running translated code
- API key(s) for at least one provider (see `.env.example`)

### Installation

```bash
cd python-cpp-translator
uv sync
```

### Environment

```bash
cp .env.example .env
# Set at least one: OPENAI_API_KEY, ANTHROPIC_API_KEY, GOOGLE_API_KEY,
# GROK_API_KEY, GROQ_API_KEY, OPENROUTER_API_KEY
# Ollama: no key needed if running locally
```

### Run

```bash
# Translate default snippet and optionally compile/run
uv run python -m python_cpp_translator

# From a file
uv run python -m python_cpp_translator --file my_script.py

# List models: --list-models
```

## Project structure

```
python-cpp-translator/
├── README.md
├── pyproject.toml
├── .env.example
├── src/
│   └── python_cpp_translator/
│       ├── __init__.py
│       ├── translate.py   # Multi-provider LLM: Python → C++
│       ├── run_cpp.py     # Write main.cpp, compile, run, time
│       └── __main__.py
```

## Usage

- **Input:** Python code (inline or file).
- **Output:** C++ code; optionally compiled and executed with timing.
- Use different models to compare speed and quality of generated C++.

## License

MIT
