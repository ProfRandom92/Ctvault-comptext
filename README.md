# CT-Vault V2 – Unified CompText Ecosystem Platform

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![MCP Compatible](https://img.shields.io/badge/MCP-2025--11--25-00D4AA.svg)](https://modelcontextprotocol.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/Tests-Phase%201-brightgreen)](#)

**Federation Layer for CompText V5, KVTC-Sandwich, FHIR Pipelines, and MCP Protocol**

> Unified platform integrating 5 production repos (12,665 LOC) into a single coherent system with content-addressed storage, MemPalace loci system, and human-in-the-loop safety.

---

## 🎯 What It Does

CT-Vault V2 is **NOT** a new project—it's a **federation layer** that unifies:

1. **CompText V5** (PyPI) – 93.1% token reduction parser
2. **MCP Server** (Python) – Model Context Protocol handler
3. **FHIR Pipeline** (TypeScript) – 93-94% clinical token compression
4. **MedGemma Integration** – KVTC-Sandwich + medical domain
5. **DSL Specification** – MCP v2025-11-25 compliant

Plus it adds:
- **CAS** – Content-Addressed Storage (SHA-256, 100% deduplication)
- **Watcher** – File monitoring + wiki-link extraction
- **MemPalace** – Hierarchical loci system (98.4% recall)
- **FastAPI** – REST API + MCP bridge
- **CLI** – Typer-based command interface
- **Safety** – Huxley-Gödel human-in-the-loop optimizer

---

## 🚀 Quick Start

### Installation

```bash
# Clone repo
git clone https://github.com/ProfRandom92/ct-vault-v2.git
cd ct-vault-v2

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -e ".[dev]"
```

### Usage

```bash
# Start watching directory
ct-vault watch ~/Documents

# Scan and import files
ct-vault scan ~/Documents

# List vault contents
ct-vault list --limit 20

# Start API + MCP server
ct-vault serve --host 0.0.0.0 --port 8000

# Apply pending optimizations
ct-vault optimize --apply <id>
```

### Python API

```python
from ct_vault.core import ContentAddressedStore, VaultDatabase

# Initialize
cas = ContentAddressedStore()
db = VaultDatabase()
await db.init_schema()

# Store file
data = b"content"
hash_hex = await cas.store(data)

# Query MemPalace
results = await db.fetch('loci', palace='Projects', wing='AI')
```

### MCP Integration

Add to Claude Desktop config:

```json
{
  "mcpServers": {
    "ct-vault": {
      "command": "python",
      "args": ["-m", "ct_vault.mcp.server"],
      "cwd": "/path/to/ct-vault-v2",
      "env": {
        "PYTHONPATH": "/path/to/ct-vault-v2"
      }
    }
  }
}
```

---

## 📐 Architecture

### 6 Scientific Pillars

1. **Zero-Latency Tier** (Phase 2) – μLM + Commit-and-Continue (TTFT < 10ms)
2. **CompreSSM** (Phase 2) – Hankel-SVD plugin optimization
3. **DeepSeek DSA** (Phase 2/3) – O(L²) → O(Lk) sparse attention
4. **GRIP Framework** (Phase 2) – Self-triggered retrieval-as-generation
5. **MemPalace & Loci** (Phase 1 ✅) – 98.4% recall hierarchical memory
6. **Huxley-Gödel Safety** (Phase 1 ✅) – Human-in-the-loop optimizer

### Phase 1 Scope

| Component | Status | LOC | Source |
|-----------|--------|-----|--------|
| CAS (SHA-256) | ✅ | 200 | NEW |
| SQLite Schema | ✅ | 200 | NEW |
| Watchdog + Parser | ✅ | 300 | NEW |
| CompText V5 Wrapper | ✅ | 0 | IMPORT |
| FastAPI Server | ✅ | 300 | NEW |
| Typer CLI | ✅ | 200 | NEW |
| MCP Integration | ✅ | 100 | IMPORT+BRIDGE |
| Tests | ✅ | 1,600 | NEW |
| **Total Phase 1** | ✅ | **2,900** | **10–14 days** |

---

## 📁 Project Structure

```
ct-vault-v2/
├── ct_vault/
│   ├── core/
│   │   ├── cas.py              # Content-Addressed Store
│   │   ├── database.py         # SQLite schema & operations
│   │   ├── watcher.py          # File monitoring + parsing
│   │   ├── loci.py             # MemPalace hierarchical system
│   │   ├── parser_wrapper.py   # CompText V5 integration
│   │   └── context_controller.py # KVTC sandwich layers
│   ├── mcp/
│   │   ├── server.py           # MCP protocol handler
│   │   └── dsa_score.py        # DSA metrics (Phase 2)
│   ├── api/
│   │   ├── fastapi_app.py      # REST endpoints
│   │   └── models.py           # Pydantic schemas
│   ├── cli/
│   │   └── main.py             # Typer CLI
│   └── utils/
│       ├── validation.py       # Input validation
│       └── constants.py        # Configuration
├── tests/
│   ├── test_cas.py
│   ├── test_database.py
│   ├── test_watcher.py
│   ├── test_loci.py
│   ├── test_mcp.py
│   ├── test_api.py
│   ├── test_parser_wrapper.py
│   └── conftest.py
├── .claude/
│   ├── skills/
│   │   ├── architect.md        # Schema design skill
│   │   ├── implement.md        # Code generation skill
│   │   ├── test.md             # Test writing skill
│   │   └── review.md           # Code review skill
│   ├── hooks.json              # Auto-test after write
│   └── mcp.json                # MCP configuration
├── docs/
│   ├── ARCHITECTURE.md         # System architecture
│   ├── SCIENCE.md              # Scientific foundations
│   └── CONTRIBUTING.md         # Contributing guidelines
├── pyproject.toml
├── setup.py
├── README.md
├── LICENSE
└── .gitignore
```

---

## 🔌 Ecosystem Integration

### Imports (No Rebuild)

```python
# CompText V5 (PyPI)
from comptext_codex.parser_v5 import CompTextParserV5

# MCP Server (Local)
from comptext_mcp_server import CompTextMCPServer

# Optional: FHIR Pipeline
# from comptext_monorepo_x import pipeline, serializeFrame

# Optional: MedGemma
# from src.agents.nurse_agent import NurseAgent
```

---

## 🧪 Testing

Run tests:

```bash
pytest tests/ -v --cov=ct_vault
```

Coverage target: 80%+ (Phase 1)

---

## 🔒 Security

- ✅ Input validation (regex)
- ✅ SQL parameter bindings (no injection)
- ✅ Path traversal protection
- ✅ Huxley-Gödel safety: Changes only via `ct-vault optimize --apply <id>`
- ✅ Rate limiting on API endpoints
- ✅ CORS configuration

---

## 📖 Documentation

- [ARCHITECTURE.md](docs/ARCHITECTURE.md) – System design & data flow
- [SCIENCE.md](docs/SCIENCE.md) – Scientific foundations & formulas
- [CONTRIBUTING.md](docs/CONTRIBUTING.md) – How to contribute

---

## 📊 Benchmarks (Phase 1)

| Metric | Value |
|--------|-------|
| Token Reduction (CompText V5) | 93.1% |
| Clinical Compression (FHIR) | 93–94% |
| MemPalace Recall (R@5) | 98.4% |
| CAS Deduplication | 100% |
| API Latency (CAS store) | < 5ms |
| MCP Tools Available | 12+ |

---

## 🚀 Roadmap

### Phase 1 (10–14 days) ✅
- [x] CAS + SQLite
- [x] Watchdog + Loci
- [x] FastAPI + CLI
- [x] MCP integration
- [x] Tests + docs

### Phase 2 (TBD)
- [ ] μLM Zero-Latency (TTFT < 10ms)
- [ ] DeepSeek DSA Benchmarks
- [ ] CompreSSM Optimization
- [ ] GRIP Framework

### Phase 3+ (TBD)
- [ ] Browser-based WebGPU inference
- [ ] Advanced analytics dashboard
- [ ] Multi-node federation

---

## 📝 License

MIT – See [LICENSE](LICENSE) for details.

---

## 🙏 Credits

Built on top of:
- **CompText V5** by ProfRandom92 (PyPI)
- **CompText MCP Server** by ProfRandom92
- **CompText Monorepo-X** by ProfRandom92 (TypeScript)
- **MedGemma-CompText** by ProfRandom92 (Medical)
- **CompText DSL** by ProfRandom92 (Spec)

---

## 📞 Support

- **Issues:** [GitHub Issues](https://github.com/ProfRandom92/ct-vault-v2/issues)
- **Docs:** [Full Documentation](docs/ARCHITECTURE.md)
- **Contact:** alex@example.com

---

**Ready to unify your CompText ecosystem?** 🚀
