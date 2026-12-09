# Inspect Eval: MMLU College Biology MCQ

This project evaluates the open-weight language model Llama 3.1 8B on the first 50 questions of the college biology subset of MMLU using [Inspect](https://inspect.aisi.org.uk/), UK AISI's framework for LLM evaluations. It loads the `cais/mmlu` dataset directly from Hugging Face, uses Inspect's built-in `multiple_choice()` solver and `choice()` scorer, and runs against `llama3.1:8b` served locally via Ollama.

No API keys or paid inference were required.

## Results

On a 50-question run, the model scored **76.0% accuracy** (stderr ±6.1%) on inspect-ai 0.3.261.

## Reproducing

1. Install dependencies: `pip install inspect-ai openai datasets`
2. Pull the model: `ollama pull llama3.1:8b`
3. Run the eval: `inspect eval task.py --model ollama/llama3.1:8b --limit 50`

## Prompt format (0-shot)

The task uses Inspect's default `multiple_choice()` template (single answer, no chain of thought). Each question is sent to the model as a single user message with no examples:

```
Answer the following multiple choice question. The entire content of your response should be of the following format: 'ANSWER: $LETTER' (without quotes) where LETTER is one of A,B,C,D.

{question}

A) {choice A}
B) {choice B}
C) {choice C}
D) {choice D}
```

The `choice()` scorer reads the letter after `ANSWER:` and compares it to the target. A response that doesn't follow this format is scored incorrect.

## Viewing the log

The full results and per-question transcripts are in the eval log: [`logs/2026-09-02T18-37-47-00-00_college-biology-mcq_bd2rFDbsgL4Q2daAPsmr2Y.eval`](logs/2026-09-02T18-37-47-00-00_college-biology-mcq_bd2rFDbsgL4Q2daAPsmr2Y.eval).

`.eval` is a binary format, so GitHub can't display it. To open it, clone the repo and run `inspect view` from the project root. This starts a local web viewer for everything in `logs/`.

The log is kept in this repo only because MMLU is a public benchmark, so publishing its questions adds no contamination risk. Logs from gated or withheld benchmarks should not be committed.
