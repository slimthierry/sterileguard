# SterileGuard

**Module SIH de surveillance des infections nosocomiales et traçabilité de stérilisation**

SterileGuard is a Hospital Information System (SIH) module for nosocomial infection surveillance and sterilization traceability. It provides FHIR-compatible APIs, comprehensive audit trails, and role-based access control for healthcare professionals.

## Architecture

- **Backend**: FastAPI (Python) with PostgreSQL and Redis
- **Frontend**: React + Vite + Tailwind CSS
- **Monorepo**: pnpm workspaces + Turborepo
- **API**: FHIR-compatible (Condition, Device, Procedure)

## Roles (RBAC)

| Role | Description |
|------|-------------|
| `admin` | System administrator |
| `medecin_hygieniste` | Infection control physician |
| `infirmier_hygieniste` | Infection control nurse |
| `technicien_sterilisation` | Sterilization technician |
| `cadre_bloc` | Operating room manager |
| `pharmacien` | Pharmacist |

## Getting Started

### Prerequisites

- Node.js >= 20
- pnpm >= 9
- Python >= 3.11
- Docker & Docker Compose

### Development

```bash
# Start infrastructure
docker compose up -d postgres redis

# Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload --port 9500

# Frontend
pnpm install
pnpm dev:web
```

### Docker

```bash
docker compose up -d
```

## Ports

| Service | Port |
|---------|------|
| Web | 3800 |
| Backend API | 9500 |
| PostgreSQL | 5432 |
| Redis | 6379 |

## Webhook Events

- `infection_detected` - New infection case reported
- `sterilization_failure` - Sterilization cycle failed
- `instrument_recall` - Instrument recalled due to failed cycle

## License

Proprietary - All rights reserved.
