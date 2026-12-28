# tradeoff-crucible — Architecture

## 1. Architectural Overview

`tradeoff-crucible` (`v1.0.2`) is a zero-runtime-dependency, deterministic engineering trade-off and contradiction-resolution toolkit built solely on Python 3.11+ standard library modules (`dependencies = []`). It combines a **39×39 engineering contradiction matrix** (`src/tradeoff_crucible/matrix_data.py`), an **Ideal Final Result (IFR)** ideality scorer, a **5-stage Metis protocol**, a **Minimum Viable Experiment (MVE)** budget slicer, and an **Atlas traceability gate** behind a typed Python API, CLI (`tradeoff-crucible`), and stdio JSON-RPC 2.0 MCP server (`tradeoff-crucible-mcp`).

## 2. Processing Pipeline Diagram

```text
+-----------------------------------------------------------------------------+
|                    tradeoff-crucible (Python 3.11+ stdlib)                  |
|                                                                             |
|  Improving Param (1..39) & Worsening Param (1..39) + SeparationAxis         |
|  |  IFR Benefit/Cost/Harm  |  Feature Backlog  |  Atlas Traceability Map    |
|                                     |                                       |
|                                     v                                       |
|  [matrix_data.py]   39x39 Contradiction Matrix Lookup Data                  |
|  [models.py]        Typed Dataclasses & Enums                               |
|                     (SeparationAxis, InventivePrinciple,                    |
|                      ContradictionResolution, IfrResult,                    |
|                      MetisProtocolResult, MveSliceResult, AtlasLinkReport)  |
|                                     |                                       |
|         +---------------------------+---------------------------+           |
|         v                           v                           v           |
|  [engine.py]                 [engine.py]                 [engine.py]        |
|  decode_contradiction()      compile_ifr()               reduce_to_mve()    |
|  -> inventive principles     -> ideality_score           verify_atlas_links |
|  run_metis_protocol()        (benefit / (cost + harm))   -> traceable: bool |
|         |                           |                           |           |
|         +---------------------------+---------------------------+           |
|                                     v                                       |
|  [cli.py]  decode | ifr | metis | mve | atlas |          [mcp_server.py]    |
|            selftest | version                             stdio JSON-RPC    |
+-----------------------------------------------------------------------------+
```

## 3. Source Module Map (`src/tradeoff_crucible/`)

| Module | Primary Responsibility | Key Contracts / Guarantees |
| :--- | :--- | :--- |
| `__init__.py` | Public SDK exports | Typed (`py.typed`), clean public API |
| `models.py` | Typed dataclasses & `SeparationAxis` enum | JSON-serializable structured outputs |
| `matrix_data.py` | Embedded 39×39 contradiction matrix data | Offline lookup; zero external DB |
| `engine.py` | `decode_contradiction`, `compile_ifr`, `run_metis_protocol`, `reduce_to_mve`, `verify_atlas_links` | Pure deterministic functions |
| `cli.py` | CLI entrypoint (`tradeoff-crucible`) | `decode`, `ifr`, `metis`, `mve`, `atlas`, `selftest`, `version` |
| `mcp_server.py` | Stdio JSON-RPC 2.0 MCP server (`tradeoff-crucible-mcp`) | Bounded stdio framing; no stdout log leakage |

## 4. Core Capabilities

1. **39×39 Contradiction Matrix (`decode_contradiction`)**: Maps `(improving_param, worsening_param)` pairs plus a `SeparationAxis` (e.g., `SeparationAxis.TIME`) to ranked `InventivePrinciple` recommendations.
2. **Ideal Final Result Scorer (`compile_ifr`)**: Evaluates `ideality_score` from benefit units, cost units, and harm count to quantify architectural simplification.
3. **5-Stage Metis Protocol (`run_metis_protocol`)**: Structures trade-off exploration through disciplined iterative steps.
4. **MVE Slicer (`reduce_to_mve`)**: Selects the highest-value feature subset fitting within an explicit `effort_budget`.
5. **Atlas Traceability Gate (`verify_atlas_links`)**: Verifies every declared requirement ID maps to at least one implementing module (`traceable: bool`).

## 5. Core Design Invariants

1. **Zero Runtime Dependencies**: `pyproject.toml` declares `dependencies = []` — runs on Python 3.11+ stdlib alone.
2. **Strict Typing & Security Linting**: Configured with `mypy --strict` and `ruff` (`E`, `F`, `W`, `I`, `UP`, `B`, `SIM`, `S`).
3. **Deterministic Outputs**: Identical matrix indices, IFR inputs, and budgets always produce identical results.
4. **Offline Privacy**: Proprietary product roadmaps and engineering trade-offs never leave the local machine.

## 6. AIAG-VDA FMEA (Failure Mode and Effects Analysis)

| ID | Failure Mode | Potential Effect | S | O | D | RPN | Mitigation & Control |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| F1 | Out-of-range parameter ID (`<1` or `>39`) | Invalid matrix lookup | 5 | 2 | 1 | 10 | Explicit bounds validation in `decode_contradiction` |
| F2 | Zero cost + zero harm in `compile_ifr` | Division by zero | 6 | 2 | 1 | 12 | Safe denominator handling in `engine.py` |
| F3 | Negative effort or budget in `reduce_to_mve` | Invalid slice selection | 5 | 2 | 1 | 10 | Input validation before knapsack/greedy slicing |
| F4 | Unmapped requirement ID in Atlas | Silent traceability gap | 7 | 3 | 1 | 21 | `verify_atlas_links` returns `traceable=False` |
| F5 | Continuous LP problem forced into MVE | Suboptimal fractional allocation | 4 | 3 | 2 | 24 | Explicit non-goal recommending SciPy/OR-Tools |
| F6 | CAD/FEA physics problem expected | Out-of-scope qualitative output | 5 | 2 | 2 | 20 | Explicit non-goal under `When NOT to Use` |

## 7. CLI & MCP Integration Surface

- **Matrix Lookup**: `tradeoff-crucible decode` resolves `(improving, worsening)` parameter pairs.
- **Ideality Scoring**: `tradeoff-crucible ifr` computes IFR `ideality_score`.
- **Metis / MVE / Atlas**: `metis`, `mve`, and `atlas` subcommands run structured trade-off protocols and traceability gates.
- **Health Check**: `tradeoff-crucible selftest` validates installation integrity.
- **Agent Integration**: Configure `tradeoff-crucible-mcp` in stdio MCP clients for structured engineering trade-off resolution.

## 8. Verification & Quality Gates

- **Test Suite**: `pytest -v --strict-markers`
- **Lint & Security**: `ruff check` (`E`, `F`, `W`, `I`, `UP`, `B`, `SIM`, `S`)
- **Strict Typing**: `mypy --strict`
- **Runnable Example**: `python examples/quickstart.py`
- **Related Docs**: `docs/spec.md`, `docs/COMPETITIVE_RESEARCH.md`

## 9. Scope Boundaries

`tradeoff-crucible` does **not** perform CAD/FEA physics simulation, patent-database semantic search, continuous linear programming (use SciPy/OR-Tools), or open-ended generative LLM brainstorming.

## 10. Glossary

- **Contradiction Matrix**: Classical 39×39 matrix mapping conflicting engineering parameters to inventive principles.
- **IFR (Ideal Final Result)**: Ratio balancing delivered benefit against cost and harm.
- **MVE (Minimum Viable Experiment)**: Smallest effort-bounded slice maximizing validated value.
- **Separation Axis**: Dimension (e.g., `TIME`, `SPACE`) along which conflicting constraints can be decoupled.

*Verified for `tradeoff-crucible` `v1.0.2` (`Apache-2.0`).*

## 11. Operational Notes

- Run `python examples/quickstart.py` to verify `decode_contradiction`, `compile_ifr`, `reduce_to_mve`, and `verify_atlas_links`.
- Use `tradeoff-crucible --help` for full CLI subcommand arguments and JSON output modes.
- Parameter indices in `matrix_data.py` span `1..39`; supply valid `SeparationAxis` values such as `SeparationAxis.TIME`.

## 12. Related Specifications

- Technical specification: `docs/spec.md`
- Competitive comparison: `docs/COMPETITIVE_RESEARCH.md`
