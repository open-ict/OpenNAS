# Architecture Overview

## Design goal
Build a modular platform for sovereign data infrastructure that can run on small edge hardware, commodity x86 systems, or distributed multi-node setups.

## Logical layers

### 1. Hardware layer
- Open enclosure and mechanical design
- Replaceable storage/media layout
- SBC/x86 compatibility
- Low-power and homelab profiles

### 2. Base operating layer
- Linux host
- Storage mounts and device management
- Optional immutable host path in later versions

### 3. Service layer
- Object/file services
- Sync/share services
- Backup services
- Control plane API
- Reverse proxy
- Metadata database

### 4. Management layer
- Admin dashboard
- Provisioning wizard
- Node registration
- Health status
- Update and maintenance workflows

### 5. Federation layer
- Trust model for node-to-node replication
- Metadata exchange
- Backup target registration
- Optional identity and access federation

## MVP architecture
- Nginx: reverse proxy
- FastAPI: control plane
- PostgreSQL: metadata
- MinIO: object storage
- Nextcloud: user-facing collaboration/storage
- Adminer: convenience DB UI for local development

## Future extensions
- SSO/RBAC
- OpenID Connect
- Metrics/alerts
- Peer discovery
- Distributed backup orchestration
- Encrypted cross-node replication
- Open hardware BOM + manufacturing files
