# 60-second Demo Script

## Preparation

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Recording script

1. Open the repository in VS Code.
2. Show `README.md` and the workflow diagram.
3. Run:

```bash
python run_demo.py
```

4. Show the generated output folder:

```text
outputs/demo_study_timer/
├─ generated_project/
├─ agent_trace.jsonl
├─ run_report.md
└─ token_usage_report.md
```

5. Open `generated_project/README.md`.
6. Open `agent_trace.jsonl` to show each Agent step.
7. Open `token_usage_report.md` to show estimated token usage.
8. End with this sentence:

> This project demonstrates an end-to-end Agent workflow: planning, project generation, local validation, documentation, and trace logging. It can switch from the mock backend to MiMo by configuring an OpenAI-compatible endpoint in `.env`.
