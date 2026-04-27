# CT-Vault V2 Architecture

## Overview

CT-Vault V2 is a federation layer that unifies 5 production repositories into a single coherent platform.

## Core Components

1. **CAS**: Content-Addressed Store (SHA-256)
2. **Database**: SQLite with 5 tables
3. **Loci**: MemPalace hierarchical system
4. **Watcher**: File monitoring + link extraction
5. **FastAPI**: REST API server
6. **CLI**: Typer command interface
7. **MCP**: Model Context Protocol bridge

## Phase 1: 2,900 LOC, 10–14 days
