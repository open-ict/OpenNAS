# OpenNAS

**OpenNAS — Open Source Modular Hardware & Software Platform for Sovereign Data Infrastructure**

OpenNAS is a grant-oriented starter repository for an open hardware + open software, self-hostable and federation-ready NAS platform designed for digital sovereignty, portability, and user control.

## Why this project
OpenNAS positions itself as a sovereign, modular and self-hostable alternative to closed storage ecosystems. The platform combines:

- modular open hardware enclosure designs
- reproducible software stack
- self-hosted storage services
- API-first management layer
- federation-ready architecture for multi-node deployments
- strong alignment with open standards and libre/open licensing

## Core value proposition
- **Sovereign by design**: users keep control of hardware, data location, and software stack
- **Modular**: multiple hardware profiles from low-power edge nodes to larger homelab units
- **Portable**: deployable on SBCs, x86 mini PCs, or commodity hardware
- **Interoperable**: API-first design and open standards
- **Extensible**: backup, sync, identity, observability, and federation modules
- **Reproducible**: containerized MVP for easy validation

## MVP scope
This repository currently includes:
- architecture overview
- roadmap
- Docker-based MVP stack
- FastAPI starter backend
- placeholder frontend
- hardware concept notes
- deployment notes
- CI starter

## Suggested stack
- **Storage services**: MinIO / Nextcloud / Syncthing (depending on deployment profile)
- **API**: FastAPI
- **Database**: PostgreSQL
- **Auth**: Keycloak or Authelia in later phases
- **Observability**: Prometheus + Grafana in later phases
- **Reverse proxy**: Nginx
- **Containers**: Docker Compose for MVP, Kubernetes optional later
- **Hardware targets**: Raspberry Pi 5, x86 mini PCs, AMD/Intel NUC-class devices

## Repository structure
```text
docs/                    Architecture, roadmap, grant notes
docker/                  Compose files and env examples
backend/                 FastAPI control plane starter
frontend/                Minimal UI placeholder
hardware/                Open hardware enclosure concepts
deploy/                  Production deployment notes
scripts/                 Utility scripts
.github/workflows/       CI starter
```

## Initial use cases
1. Personal sovereign storage node
2. Small organization private collaboration node
3. Edge site cache / sync node
4. Backup target in a federated network
5. Training/demo appliance for digital sovereignty workshops

## Near-term roadmap
See [docs/ROADMAP.md](docs/ROADMAP.md).

## Licensing intent
- Software: AGPL-3.0-or-later or Apache-2.0 for selected components
- Hardware design files: CERN-OHL-S or CERN-OHL-W
- Documentation: CC-BY-SA-4.0

## Demo commands
```bash
cp docker/.env.example docker/.env
docker compose -f docker/docker-compose.yml up -d
```

## Grant-ready differentiators
- Open hardware + open software combination
- Strong digital sovereignty framing
- Federation-ready expansion path
- Reproducible MVP
- Community-oriented documentation and licensing strategy
