# Data Platform Engineering Masterclass

A local, non-production learning repository for Python, SQL, Git, Databricks, Spark, PySpark, Delta Lake, ETL, Power BI, Power Query, DAX and Azure.

**Status:** Starter release with a complete 120-lesson topic map, 120 structured lesson study guides, 120 practice prompts, 120 senior interview prompts, an executable Python/SQL sample, tests, and sample data. These are **not** 120 fully authored textbook chapters or 1,600 completed interview answers.

## Quick start
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m unittest discover -s tests -v
python examples/python/transaction_etl.py
```

No cloud account, production environment or deployment is required. Work only with synthetic data.

## Layout
- `01-*` through `15-*`: lesson study guides and practice prompts.
- `examples/`: runnable Python and SQL examples.
- `datasets/`: synthetic data.
- `interview-preparation/`: senior scenario question bank.
- `architecture-diagrams/`: Mermaid source diagrams.
- `docs/`: learning and assessment guidance.

## Progression
Read a lesson, predict the output, run the lab, explain failures, then complete its senior challenge. Track completed exercises in Git commits.
