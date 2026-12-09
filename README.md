# Inspect Eval: MMLU College Biology MCQ

This project evaluates the open-weight language model Ollama 3.1:8b on the college biology subset of MMLU using [Inspect](https://inspect.aisi.org.uk/), UK AISI's framework for LLM evaluations. It loads the `cais/mmlu` dataset directly from Hugging Face, uses Inspect's built-in `multiple_choice()` solver and `choice()` scorer, and runs against `llama3.1:8b` served locally via Ollama. 
No API keys or paid inference were required. 
To reproduce: install dependencies with `pip install inspect-ai`, and if not already installed, `pip install openai` and `pip install datasets` pull the model with `ollama pull llama3.1:8b`, and run `inspect eval task.py --model ollama/llama3.1:8b --limit 50`. On a 50-question run, the model scored **76.0% accuracy** (stderr ±6.1%); full results and per-question transcripts are in the included eval log, viewable with `inspect view`.
