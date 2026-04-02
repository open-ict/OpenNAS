# Deployment Notes

## MVP
- Use Docker Compose on Ubuntu 24.04
- Expose through Nginx Proxy Manager / Traefik / reverse proxy
- Store persistent volumes on dedicated SSD
- Enable regular snapshotting and off-device backup

## Production hardening
- move secrets to .env or vault
- add SSO
- enable TLS
- separate database credentials
- configure backups
- add metrics and alerting
