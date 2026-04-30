# MimoForge

**From one-line idea to runnable GitHub project.**

MimoForge is an open-source AI Agent workflow for students, independent developers, and AI beginners. It turns a one-line project idea into a GitHub-ready mini project with source code, tests, README, run report, and an auditable `agent_trace.jsonl`.

It is designed for MiMo / OpenAI-compatible model backends, while also including a deterministic `mock` provider so the repository can run without an API key.

## Why this exists

Many learners have project ideas but get stuck before they can produce a complete GitHub repository:

- they do not know how to split an idea into modules;
- they do not know what files a standard repo should contain;
- LLMs can write code, but the output often remains scattered in chat;
- demos and applications need traceable proof: logs, screenshots, and repeatable runs.

MimoForge solves this by using a multi-step Agent pipeline:

```text
User idea
   ↓
Planner Agent
   ↓
Code Agent
   ↓
Doc Agent
   ↓
Test Agent
   ↓
Trace Agent
   ↓
Runnable project + README + tests + trace log
```

## Core workflow

| Step | Agent | Output |
|---|---|---|
| 1 | Planner Agent | project name, feature list, architecture, file plan |
| 2 | Code Agent | runnable Python source files |
| 3 | Doc Agent | generated README and run guide |
| 4 | Test Agent | generated pytest file and local validation |
| 5 | Trace Agent | `agent_trace.jsonl` and `token_usage_report.md` |

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows PowerShell
pip install -r requirements.txt
python run_demo.py
```

or:

```bash
python -m mimoforge.cli --idea "Build a study timer for graduate students" --output outputs/my_study_timer --provider mock
```

## Optional: MiMo or another OpenAI-compatible backend

Copy `.env.example` to `.env`, then fill your provider settings:

```env
MIMOFORGE_PROVIDER=openai-compatible
MIMOFORGE_BASE_URL=https://your-provider-base-url/v1
MIMOFORGE_API_KEY=your_api_key_here
MIMOFORGE_MODEL=your_model_name_here
```

Then run:

```bash
python -m mimoforge.cli --idea "Build a lightweight expense tracker" --output outputs/expense_tracker --provider openai-compatible
```

The base URL and model name depend on the access granted by your model provider.

## Optional Streamlit UI

```bash
streamlit run app.py
```

## Example output

```text
outputs/demo_study_timer/
├─ generated_project/
│  ├─ README.md
│  ├─ requirements.txt
│  ├─ src/main.py
│  └─ tests/test_main.py
├─ agent_trace.jsonl
├─ token_usage_report.md
└─ run_report.md
```

## Proof materials for an application

1. GitHub repository link.
2. Screenshot of `python run_demo.py`.
3. Screenshot of the generated project tree.
4. Screenshot of `agent_trace.jsonl`.
5. Screenshot of `token_usage_report.md`.
6. 30–60 second recording: input idea → generated project → local validation → trace log.

## License

MIT License.
