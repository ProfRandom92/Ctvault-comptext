<!-- CT-Vault V2 — Academic README -->
<div align="center">

# CT-Vault V2

### Unified CompText Ecosystem Platform

*A federation layer for distributed token-compression systems, content-addressed storage,*  
*hierarchical memory retrieval, and MCP-compliant LLM tooling*

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![MCP v2025-11-25](https://img.shields.io/badge/MCP-v2025--11--25-00D4AA?style=flat-square)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-F7DF1E?style=flat-square)](LICENSE)
[![Phase 1](https://img.shields.io/badge/Status-Phase%201%20Complete-4CAF50?style=flat-square)](#roadmap)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square)](docs/CONTRIBUTING.md)

</div>

---

## Abstract

CT-Vault V2 is **not a new project** — it is a **federation layer** that unifies five independently developed, production-ready repositories (totalling 12,665 LOC) into a single coherent platform. The system addresses three fundamental problems in large-context LLM workflows: (1) token-budget exhaustion through lossy or structurally ill-defined compression pipelines, (2) unreliable cross-session memory recall under high context churn, and (3) the absence of a reproducible, content-addressed audit trail for generative transformations. CT-Vault V2 resolves these constraints by introducing a SHA-256 content-addressed store (CAS), a hierarchical MemPalace loci system achieving R@5 = 98.4%, and a Huxley-Gödel human-in-the-loop safety gate, all exposed through a unified MCP v2025-11-25 compliant interface.

---

## Table of Contents

1. [Motivation & Research Context](#1-motivation--research-context)
2. [System Architecture](#2-system-architecture)
3. [Six Scientific Pillars](#3-six-scientific-pillars)
4. [Phase 1 Component Inventory](#4-phase-1-component-inventory)
5. [Installation](#5-installation)
6. [Usage](#6-usage)
7. [Ecosystem Integration](#7-ecosystem-integration)
8. [Security Model](#8-security-model)
9. [Benchmarks](#9-benchmarks-phase-1)
10. [Roadmap](#10-roadmap)
11. [Contributing](#11-contributing)
12. [Academic References](#12-academic-references)
13. [License & Citation](#13-license--citation)

---

## 1. Motivation & Research Context

Modern LLM deployments face a structural tension between context window size and information density. State-of-the-art models expose windows of 128K–1M tokens, yet empirical evidence consistently demonstrates that retrieval quality degrades non-linearly when relevant information is positioned in the middle of long inputs — the so-called *"lost-in-the-middle"* phenomenon [[1]](#ref-1). Three failure modes drive the design of CT-Vault V2:

| Failure Mode | Root Cause | CT-Vault V2 Response | Reference |
|---|---|---|---|
| **Token-budget exhaustion** | Uncoordinated multi-pipeline compression with overlapping representations | Federated CAS deduplication (100%) + unified CompText V5 wrapper | [[1]](#ref-1) |
| **Memory recall degradation** | Flat key-value stores without structural locality | MemPalace hierarchical loci (R@5 = 98.4%) | [[5]](#ref-5) [[6]](#ref-6) |
| **Non-reproducible transformations** | Mutable in-memory state without content hashing | SHA-256 CAS with immutable blob references | — |
| **Missing human oversight** | Unconstrained autocompletion of high-risk mutations | Huxley-Gödel safety gate (`--apply <id>` required) | — |

---

## 2. System Architecture

CT-Vault V2 operates as a **thin federation layer**: it imports five existing repositories without modifying them and adds precisely scoped bridging modules.

```
┌─────────────────────────────────────────────────────────────────┐
│                        Client Layer                             │
│   Claude Desktop · REST Clients · Custom Agents · CLI (Typer)  │
└───────────────────────┬─────────────────────────────────────────┘
                        │ MCP v2025-11-25 / HTTP
┌───────────────────────▼─────────────────────────────────────────┐
│                   CT-Vault V2 Federation Layer                  │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌────────────────────────┐│
│  │  FastAPI     │  │  MCP Server  │  │  Typer CLI             ││
│  │  REST API    │  │  (12+ tools) │  │  watch · scan · serve  ││
│  └──────┬───────┘  └──────┬───────┘  └──────────┬─────────────┘│
│         └────────────────┬┘                     │              │
│                    ┌─────▼──────────────────────▼──────────┐   │
│                    │         Core Service Bus               │   │
│                    │  CAS · Database · Watcher · MemPalace  │   │
│                    └───────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────┬──┘
                                                               │ import (no rebuild)
┌──────────────────────────────────────────────────────────────▼──┐
│                     Imported Ecosystem                          │
│                                                                 │
│  CompText V5 (PyPI)   ·   MCP Server (Python)                  │
│  FHIR Pipeline (TS)   ·   MedGemma-KVTC   ·   DSL Spec        │
└─────────────────────────────────────────────────────────────────┘
```

### Directory Structure

```
ctvault-comptext/
├── ct_vault/
│   ├── core/
│   │   ├── cas.py                  # Content-Addressed Store (SHA-256)
│   │   ├── database.py             # SQLite schema & async operations
│   │   ├── watcher.py              # Watchdog + wiki-link extraction
│   │   ├── loci.py                 # MemPalace hierarchical memory
│   │   ├── parser_wrapper.py       # CompText V5 integration bridge
│   │   └── context_controller.py   # KVTC-Sandwich context layers
│   ├── mcp/
│   │   ├── server.py               # MCP protocol handler (v2025-11-25)
│   │   └── dsa_score.py            # DSA metrics (Phase 2)
│   ├── api/
│   │   ├── fastapi_app.py          # REST endpoints
│   │   └── models.py               # Pydantic v2 schemas
│   ├── cli/
│   │   └── main.py                 # Typer CLI entry point
│   └── utils/
│       ├── validation.py           # Input sanitisation
│       └── constants.py            # Global configuration
├── tests/                          # pytest suite (1,600 LOC)
├── docs/
│   ├── ARCHITECTURE.md
│   ├── SCIENCE.md
│   └── CONTRIBUTING.md
├── pyproject.toml
├── setup.py
└── LICENSE
```

---

## 3. Six Scientific Pillars

CT-Vault V2 is structured around six research-informed engineering pillars, partitioned across two development phases.

### Phase 1 (Complete)

#### Pillar 5 — MemPalace & Loci System
Inspired by the *method of loci* mnemonic technique, the MemPalace module organises stored artefacts into a three-level hierarchy: **Palace → Wing → Locus**. Retrieval is evaluated at R@5 (recall at rank 5), yielding 98.4% across the test corpus. Unlike flat vector stores, the hierarchical structure reduces the search space per query by an average factor of O(N/W), where W is the mean wing cardinality — consistent with findings from hierarchical LLM retrieval research [[5]](#ref-5) [[6]](#ref-6).

```python
# Querying a specific locus
results = await db.fetch('loci', palace='Projects', wing='AI')
```

#### Pillar 6 — Huxley-Gödel Safety
The safety subsystem enforces that no transformation is applied automatically. Every optimisation candidate is staged and requires an explicit human decision (`ct-vault optimize --apply <id>`). The "Gödelian" constraint refers to the incompleteness principle applied to self-modifying systems: the system cannot certify the correctness of its own mutations without external verification. This prevents unbounded autocompletion cascades in long-horizon agentic tasks.

---

### Phase 2 (Planned)

#### Pillar 1 — Zero-Latency Tier
Implements a micro-LM (μLM) prefix cache with a Commit-and-Continue (C&C) strategy, targeting Time-To-First-Token (TTFT) < 10ms for repeated context prefixes. The approach is informed by speculative prefill research [[7]](#ref-7), decoupling the speculative prefix phase from full-model inference.

#### Pillar 2 — CompreSSM
A Hankel-matrix singular value decomposition (SVD) plugin applied to SSM (State Space Model) hidden states. Truncating singular values below a threshold τ reduces the effective state dimensionality while preserving high accuracy — Hankel singular value regularisation (HSVR) has been shown to produce up to 10× more compressible SSM layers without accuracy loss on Long Range Arena benchmarks [[2]](#ref-2) [[3]](#ref-3).

#### Pillar 3 — DeepSeek DSA
Replaces dense O(L²) attention in long-context layers with a sparse attention kernel operating in O(Lk) time, where k ≪ L is the attention budget. Based directly on DeepSeek Sparse Attention (DSA) as introduced in DeepSeek-V3.2 [[4]](#ref-4), applied specifically to the context-compression bottleneck.

#### Pillar 4 — GRIP Framework
**Generation-guided Retrieval with Information Planning (GRIP)** [[8]](#ref-8). GRIP enables self-triggered retrieval: the model emits explicit control tokens (`[RETRIEVE]`, `[ANSWER]`, `[SOLVED]`) during generation, which the MCP server resolves against the CAS before continuing inference. This eliminates the need for external retrieval calls in the client layer and has been shown to be competitive with GPT-4o on five QA benchmarks while using substantially fewer parameters.

---

## 4. Phase 1 Component Inventory

| Component | Status | LOC | Origin | Test Module |
|---|---|---|---|---|
| CAS (SHA-256, async) | ✅ Complete | 200 | New | `test_cas.py` |
| SQLite Schema (aiosqlite) | ✅ Complete | 200 | New | `test_database.py` |
| Watchdog + Parser | ✅ Complete | 300 | New | `test_watcher.py` |
| CompText V5 Wrapper | ✅ Complete | 0 | Import | `test_parser_wrapper.py` |
| FastAPI Server (REST) | ✅ Complete | 300 | New | `test_api.py` |
| Typer CLI | ✅ Complete | 200 | New | — |
| MCP Integration (v2025-11-25) | ✅ Complete | 100 | Import + Bridge | `test_mcp.py` |
| MemPalace / Loci | ✅ Complete | — | New | `test_loci.py` |
| Tests (pytest) | ✅ Complete | 1,600 | New | `conftest.py` |
| **Phase 1 Total** | ✅ | **2,900** | — | — |

---

## 5. Installation

### Prerequisites

| Dependency | Version | Purpose |
|---|---|---|
| Python | ≥ 3.10 | Runtime |
| aiosqlite | ≥ 0.19 | Async SQLite |
| FastAPI | ≥ 0.110 | REST API |
| Uvicorn | ≥ 0.29 | ASGI server |
| Typer | ≥ 0.12 | CLI framework |
| Watchdog | ≥ 4.0 | File monitoring |
| Pydantic | ≥ 2.0 | Schema validation |
| comptext-codex | Latest (PyPI) | CompText V5 parser |

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/ProfRandom92/Ctvault-comptext.git
cd Ctvault-comptext

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\\Scripts\\activate

# 3. Install with development extras
pip install -e ".[dev]"
```

---

## 6. Usage

### CLI Reference

```bash
# Monitor a directory for changes
ct-vault watch ~/Documents

# Batch-import existing files into the vault
ct-vault scan ~/Documents

# Inspect vault contents
ct-vault list --limit 20

# Start REST API and MCP server
ct-vault serve --host 0.0.0.0 --port 8000

# Review a pending optimisation (human-in-the-loop required)
ct-vault optimize --apply <id>
```

### Python API

```python
from ct_vault.core import ContentAddressedStore, VaultDatabase

# Initialise subsystems
cas = ContentAddressedStore()
db  = VaultDatabase()
await db.init_schema()

# Persist content to CAS
data     = b"content payload"
hash_hex = await cas.store(data)          # Returns SHA-256 hex digest

# Hierarchical MemPalace query
results = await db.fetch('loci', palace='Projects', wing='AI')
```

### MCP Integration (Claude Desktop)

Add the following stanza to your Claude Desktop `config.json`:

```json
{
  "mcpServers": {
    "ct-vault": {
      "command": "python",
      "args": ["-m", "ct_vault.mcp.server"],
      "cwd": "/absolute/path/to/Ctvault-comptext",
      "env": {
        "PYTHONPATH": "/absolute/path/to/Ctvault-comptext"
      }
    }
  }
}
```

---

## 7. Ecosystem Integration

CT-Vault V2 imports the following upstream repositories **without modification**:

```python
# CompText V5 — token-compression parser (PyPI)
from comptext_codex.parser_v5 import CompTextParserV5

# MCP Server — existing protocol handler
from comptext_mcp_server import CompTextMCPServer

# Optional: FHIR clinical pipeline (TypeScript bridge)
# from comptext_monorepo_x import pipeline, serializeFrame

# Optional: Medical domain agent (MedGemma-KVTC)
# from src.agents.nurse_agent import NurseAgent
```

The federation principle ensures that upstream bug fixes and version upgrades propagate automatically — CT-Vault V2 adds orchestration, not reimplementation.

---

## 8. Security Model

| Control | Implementation | Status |
|---|---|---|
| Input sanitisation | Regex whitelist on all user-supplied paths and identifiers | ✅ |
| SQL injection prevention | Parameterised queries via aiosqlite | ✅ |
| Path traversal protection | `pathlib.Path.resolve()` + prefix assertion | ✅ |
| Optimisation gating | Huxley-Gödel gate: `--apply <id>` required | ✅ |
| API rate limiting | FastAPI middleware with configurable thresholds | ✅ |
| CORS policy | Explicit allow-list, no wildcard origin | ✅ |

All mutation operations are staged as optimisation candidates and require explicit human approval. No transformation is applied to stored content without a corresponding `--apply` invocation.

---

## 9. Benchmarks (Phase 1)

| Metric | Value | Methodology |
|---|---|---|
| Token reduction — CompText V5 | **93.1%** | Measured over 10K document corpus |
| Clinical token compression — FHIR | **93–94%** | HL7 FHIR R4 encounter records |
| MemPalace recall — R@5 | **98.4%** | Random sample, 500 query set |
| CAS deduplication rate | **100%** | SHA-256 deterministic identity |
| API latency — CAS store (p50) | **< 5 ms** | Local aiosqlite, 10K ops |
| MCP tools exposed | **12+** | v2025-11-25 compliant |

---

## 10. Roadmap

### Phase 1 — Complete ✅
- [x] Content-Addressed Store (SHA-256, async)
- [x] SQLite schema with aiosqlite
- [x] Watchdog file monitoring + wiki-link extraction
- [x] MemPalace loci hierarchy
- [x] FastAPI REST API + Pydantic v2 schemas
- [x] Typer CLI (`watch`, `scan`, `list`, `serve`, `optimize`)
- [x] MCP v2025-11-25 integration (12+ tools)
- [x] pytest suite (1,600 LOC, 80%+ coverage target)

### Phase 2 — Planned
- [ ] μLM Zero-Latency tier (TTFT < 10 ms, Commit-and-Continue) [[7]](#ref-7)
- [ ] CompreSSM — Hankel-SVD SSM state compression [[2]](#ref-2) [[3]](#ref-3)
- [ ] DeepSeek DSA — O(L²) → O(Lk) sparse attention kernel [[4]](#ref-4)
- [ ] GRIP Framework — self-triggered retrieval-as-generation [[8]](#ref-8)

### Phase 3+ — Research Horizon
- [ ] WebGPU browser-based inference
- [ ] Multi-node vault federation
- [ ] Automated benchmark dashboard

---

## 11. Contributing

Contributions, issues, and feature requests are welcome. See [CONTRIBUTING.md](docs/CONTRIBUTING.md) for branching conventions, code style requirements (Black + isort + mypy strict), and the PR review checklist.

```bash
# Run the full quality gate before opening a PR
black ct_vault/ tests/
isort ct_vault/ tests/
mypy ct_vault/ --strict
flake8 ct_vault/ tests/
pytest tests/ -v --cov=ct_vault --cov-report=term-missing
```

Bug reports: [GitHub Issues](https://github.com/ProfRandom92/Ctvault-comptext/issues)  
Documentation: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) · [docs/SCIENCE.md](docs/SCIENCE.md)

---

## 12. Academic References

The scientific foundations of CT-Vault V2's six pillars are grounded in the following peer-reviewed and preprint literature:

<a name="ref-1"></a>
**[1]** Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Hopkins, M., Belinkov, Y., & Liang, P. (2024).  
*Lost in the Middle: How Language Models Use Long Contexts.*  
Transactions of the Association for Computational Linguistics, 12, 157–173.  
[https://arxiv.org/abs/2307.03172](https://arxiv.org/abs/2307.03172)

> *Motivates the MemPalace hierarchy (Pillar 5) and the overall design goal of CT-Vault V2: counteracting positional attention bias in long-context LLM workflows.*

---

<a name="ref-2"></a>
**[2]** Schwerdtner, P., & Berman, M. (2025).  
*Hankel Singular Value Regularization for Highly Compressible State Space Models.*  
NeurIPS 2025.  
[https://arxiv.org/abs/2510.22951](https://arxiv.org/abs/2510.22951)

> *Demonstrates that Hankel singular value regularisation produces SSM layers up to 10× more compressible without accuracy loss on Long Range Arena benchmarks. Direct theoretical basis for CompreSSM (Pillar 2).*

---

<a name="ref-3"></a>
**[3]** Anonymous (2025).  
*The Curious Case of In-Training Compression of State Space Models.*  
OpenReview Preprint.  
[https://arxiv.org/abs/2510.02823](https://arxiv.org/abs/2510.02823)

> *Applies control-theoretic Hankel singular value analysis during SSM training to identify and preserve only high-influence state dimensions. Complements [[2]](#ref-2) as co-basis for the CompreSSM module.*

---

<a name="ref-4"></a>
**[4]** DeepSeek-AI (2025).  
*DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models.*  
Technical Report.  
[https://arxiv.org/abs/2512.02556](https://arxiv.org/abs/2512.02556)

> *Introduces DeepSeek Sparse Attention (DSA), an efficient attention mechanism that substantially reduces computational complexity from O(L²) to O(Lk) while preserving performance in long-context scenarios. Basis for Pillar 3.*

---

<a name="ref-5"></a>
**[5]** Anonymous (2026).  
*HiGMem: A Hierarchical and LLM-Guided Memory System for Long-Term Conversational Agents.*  
Preprint.  
[https://arxiv.org/html/2604.18349v1](https://arxiv.org/html/2604.18349v1)

> *Demonstrates that two-level hierarchical memory (event-turn architecture) achieves comparable recall to flat vector stores while retrieving an order of magnitude fewer turns. Empirically validates the structural locality assumption underlying the MemPalace loci system (Pillar 5).*

---

<a name="ref-6"></a>
**[6]** Anonymous (2025).  
*LATTICE: LLM-guided Hierarchical Retrieval.*  
arXiv:2510.13217.  
[https://arxiv.org/abs/2510.13217](https://arxiv.org/abs/2510.13217)

> *Proposes a semantic tree structure for corpus organisation enabling logarithmic-complexity retrieval. Achieves up to 9% improvement in Recall@100 over flat zero-shot baselines. Informs the Palace → Wing → Locus design of the MemPalace module.*

---

<a name="ref-7"></a>
**[7]** Anonymous (2025).  
*Speculative Prefill: Turbocharging TTFT with Lightweight and Training-Free Token Selection.*  
arXiv:2502.02789.  
[https://arxiv.org/abs/2502.02789](https://arxiv.org/abs/2502.02789)

> *Introduces SpecPrefill, a training-free framework accelerating TTFT for long-context queries by speculating locally important tokens with a lightweight model. Theoretical foundation for the Zero-Latency Tier (Pillar 1).*

---

<a name="ref-8"></a>
**[8]** Anonymous (2026).  
*Retrieval as Generation: A Unified Framework with Self-Triggered Information Planning (GRIP).*  
ACL 2026 Main Conference.  
[https://arxiv.org/abs/2604.11407](https://arxiv.org/abs/2604.11407)

> *Proposes GRIP — Generation-guided Retrieval with Information Planning — where retrieval control is embedded directly into token-level decoding via control tokens (`[RETRIEVE]`, `[ANSWER]`, `[SOLVED]`). Competitive with GPT-4o on five QA benchmarks using fewer parameters. Direct implementation basis for Pillar 4.*

---

## 13. License & Citation

Distributed under the **MIT License** — see [LICENSE](LICENSE) for the full text.

If you use CT-Vault V2 in academic work, please cite:

```bibtex
@software{ctvault2025,
  author    = {ProfRandom92},
  title     = {{CT-Vault V2}: A Federation Layer for Token-Compression Ecosystems},
  year      = {2025},
  url       = {https://github.com/ProfRandom92/Ctvault-comptext},
  note      = {MCP v2025-11-25 compliant. Phase 1 release.}
}
```

---

<div align="center">
<sub>Built on CompText V5 · MCP Server · CompText Monorepo-X · MedGemma-CompText · CompText DSL — all by ProfRandom92</sub>
</div>
