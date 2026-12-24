# Setup Guide

Nothing heavy needs to run on your laptop. Pick one place to run:

| Where | Good for | Notes |
|---|---|---|
| **Claude cloud session** | Building and running experiments together | API keys go in the environment settings |
| **Google Colab** | Running experiments yourself | Free; set keys with Colab "Secrets" |
| **Hugging Face Space** | Showing the Lab panel to anyone | Already linked to this repo's `main` branch |
| Laptop | Optional | Only a browser is required |

## API keys

Keys are **never** written into code, committed, or pasted into chat. The code reads
them from environment variables.

| Variable | Provider | Needed from |
|---|---|---|
| `GROQ_API_KEY` | **Groq** (free, about 100 questions per model and day): gpt-oss-120b, gpt-oss-20b, Qwen 3.8 27B. Llama 3.3 70B is no longer offered | Level 1 |
| `OPENROUTER_API_KEY` | **OpenRouter** (50 free questions per day in total): Nemotron 3.5 Super. The code refuses every model that is not free | Level 12 |
| `ANTHROPIC_API_KEY` | Claude Haiku 5.5 — optional; needs **API credits** (a Claude Pro subscription does not include them) | Level 4 comparison |

A free daily limit is no problem: answers are saved, so the same command continues the next day until it says COMPLETE.

```bash
python -m research.collect groq openai/gpt-oss-120b
```

### Claude cloud session

Open the environment menu in the session title bar → **Edit** → add the key under
**Network secrets** (or **API credentials** / environment variables, depending on the
app version) with the variable name above. Start a new session to pick it up.

### Google Colab

Left sidebar → 🔑 **Secrets** → add `ANTHROPIC_API_KEY`, then in the notebook:

```python
import os
from google.colab import userdata
os.environ["ANTHROPIC_API_KEY"] = userdata.get("ANTHROPIC_API_KEY")
```

### Local (optional)

Create a `.env` file (already ignored by git) or export the variable in your shell.

## Installing

v0 demo:

```bash
pip install -r requirements.txt
```

Research code and the Lab (no PyTorch, no local LLM):

```bash
pip install -r requirements-research.txt
```

```bash
python -m research --help
```

```bash
streamlit run lab.py
```

Optional: `pip install anthropic` (Claude provider), `pip install sentence-transformers`
(embedding shield S2; downloads a model from huggingface.co).

### Network access

The LLM providers must be reachable from where you run:
`api.groq.com` (Groq), `openrouter.ai` (OpenRouter), `api.anthropic.com` (Claude),
`huggingface.co` (embedding model). On a laptop or Colab this is normally fine. In a
Claude cloud session, add the hosts under the environment's **Network access → Allowed
domains** (environment menu in the session title bar → **Edit**).

## Hugging Face Space deployment

Every push to `main` runs `.github/workflows/sync_hf.yml`, which deploys **the Lab**
(`lab.py`, `research/`, `configs/`, with `requirements-research.txt` installed as the
Space's `requirements.txt`) to `huggingface.co/spaces/ashyou09/hybrid-rl-llm-explorer`.
The Space is a Streamlit Space (`sdk: streamlit`, `app_file: lab.py` in the README header).

It needs one GitHub secret, `HF_TOKEN` (a Hugging Face token of type **Write**), under the
repo's **Settings → Secrets and variables → Actions**.

### LLM shields on the Space

Add the Groq key as a **Space secret**: Space **Settings → Variables and secrets →
New secret**, name `GROQ_API_KEY` (free key from console.groq.com). Without it, the Lab
still works and skips the LLM shields with a clear message. The Space can reach Groq
even though the Claude cloud session cannot.

To use Claude instead, add `ANTHROPIC_API_KEY` and pick Provider = claude. That needs
API credits in the Anthropic console (a Claude Pro subscription does not include them),
and a low monthly spend limit, because a public Space lets anyone use the key.

**Getting results from the Space:** in the Lab's *Compare shields* tab, set 6000 training
episodes, 10 seeds and 100 episodes per seed, run, and use **Download results (JSON)**.

Research results (images, GIFs) are not deployed, because the Space rejects binary files
that are not in Git LFS. The v0 Gradio demo (`app.py`) is no longer deployed; it runs locally.

## Running with a real model on your own CPU (no key)

This is how the real-model results in the paper were made. Needs about 8 GB of free memory for an 8B model.

```bash
pip install llama-cpp-python
```

Put the model files (GGUF, 4-bit `Q4_K_M`) in one folder and name them after the model, for example
`models/llama3.1-8b.gguf`, `models/qwen2.5-7b.gguf`, `models/llama3.2-3b.gguf`. We took them from Docker Hub
(`ai/llama3.1`, `ai/qwen2.5`, `ai/llama3.2`) and checked the checksums.

```bash
LOCAL_LLM_DIR=models python -m research level 12 --provider local --model llama3.1-8b
```

Decoding is greedy and replies are restricted to JSON. All answers are saved in `results/llm_cache/`, so with the files in this
repository the command repeats our results **without** any model. Without them it takes about 1.5 hours on 4 cores.

## Running all levels with a real LLM through Groq

Set `GROQ_API_KEY` (above), then run the levels that use an LLM (one or several at a time):

```bash
python -m research level 1 2 3 4 5 6 7 8 9 10 12 13 --provider groq
```

Then rebuild the paper's tables and numbers from the new files, and re-read the sentences around them:

```bash
python paper/build_tables.py --provider groq
```

| Level | New LLM requests (10 training runs) |
|---|---|
| 1 | about 100 |
| 2 | about 2 450 |
| 3 | about 30 |
| 4 | 0 after Level 2 (same questions, cached) |
| 5 and 6 | about 75 together |
| 7 | about 1 190 |
| 8 | about 15 |
| 9 and 10 | 0 (same questions, cached) |
| 11 | 0 (no LLM at all) |
| 12 | at most about 180 |
| 13 | about the same questions as 12, mostly cached |

- Counts were measured with Claude's hand-written answers; a real model that words its rules differently needs somewhat more.
- Every answer is cached in `results/llm_cache/`. If a free tier's daily limit stops a run, start the same command
  again the next day: it continues where it stopped.
- Real-model tables are saved as `*.groq.md` next to the `*.claude-manual.md` ones; nothing is overwritten.
- Learners are trained once (a few minutes on 4 cores) and cached in `results/level_2/runs/learners/`.
- `--quick` checks the pipeline in seconds; its numbers mean nothing and go to `results/quick/` (git-ignored).

The embedding shield needs `pip install onnxruntime "tokenizers<1"` and one download (80 MB, checksum verified).
