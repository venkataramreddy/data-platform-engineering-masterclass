# 15.02 — Healthcare operational analytics

## Learning objectives
- Define healthcare operational analytics and explain its role in a data platform.
- Identify prerequisites, inputs, outputs, failure modes, and correctness checks.
- Apply the concept to a synthetic transaction pipeline.

## Concept map
```text
Source → Validation → Transformation → Storage → Analytics
            ↑              ↑
       correctness      performance
```

## Practice (complete independently)
1. **Beginner:** Explain healthcare operational analytics using a small five-record example; write down expected results before running code.
2. **Intermediate:** Add missing values, duplicates, and inconsistent types; define explicit handling rules.
3. **Advanced:** Extend to multiple sources and an incremental processing requirement; identify join keys and audit fields.
4. **Production:** Define tests, metrics, retries, security, and recovery behavior for this feature.
5. **Expert:** Compare two implementations for correctness, latency, cost, maintainability, and operational risk.

## Senior interview question
You own a production pipeline where healthcare operational analytics is involved in an incident. Explain your first 15 minutes of read-only investigation, the evidence you collect, your root-cause hypothesis, the safe remediation approval path, and how you prevent recurrence.

## Answer evaluation checklist
- States assumptions and data contracts.
- Covers edge cases and deterministic behavior.
- Includes verification and monitoring.
- Justifies performance/cost/security tradeoffs.

## Reference lab
See `examples/python/transaction_etl.py`, `examples/sql/analytics.sql`, and `tests/test_transaction_etl.py` for the starter pipeline. Further topic-specific executable labs are future work.
