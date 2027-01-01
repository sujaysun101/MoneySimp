# MoneySimp

Personal finance and double-entry ledger application with a Next.js / TypeScript frontend, a non-TS **Python** ledger service (`backend/ledger.py`), standalone PostgreSQL 17 + Redis 7 Compose stack, Terraform IaC (`infra/main.tf`), Prometheus monitoring (`monitoring/prometheus.yml`), and k6 smoke tests (`loadtest/k6_smoke.js`).

## Architecture (Frontend-Only TypeScript)
- **Frontend (`src/`):** Next.js + React + TypeScript + Tailwind CSS.
- **Backend (`backend/`):** Python 3.13 exact-`Decimal` double-entry ledger validation & fail-closed secret checks.
- **Database & Cache:** Standalone PostgreSQL 17 (`migrations/001_double_entry_ledger.sql`) + Redis 7 (no Supabase).
- **Cloud IaC & Observability:** Terraform (`infra/main.tf`), non-root `Dockerfile`, Prometheus (`monitoring/prometheus.yml`), k6 (`loadtest/k6_smoke.js`).

## Running Tests

```bash
python3 -B -m unittest discover -s tests
```
