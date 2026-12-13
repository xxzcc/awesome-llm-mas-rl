# Orchestration Trace Schema

This directory contains a minimal JSON Schema for replayable LLM-MAS orchestration traces.

## Files

- `trace_schema.json`: JSON Schema for typed orchestration traces.
- `example_trace.json`: Minimal valid example trace.
- `validate_trace.py`: Dependency-free validator for required fields, event types, edge references, duplicate event IDs, and non-negative costs.

## Validate

From the repository root:

```bash
python trace-schema/validate_trace.py trace-schema/example_trace.json
```

The checker reads the local schema and supports its current type, enum, required field, object, array, reference and minimum constraints. It also checks event ID uniqueness, edge references and nonnegative custom costs. It implements a subset of Draft 2020-12. Extend it and its tests when introducing new keywords.

A valid trace records aggregate channels and the declared graph. Recomputing causal credit or parallel speedup requires additional intervention data or timing baselines.
