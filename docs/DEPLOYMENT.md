# CT-Vault Deployment Guide

## Prerequisites

- Python 3.10 or higher
- pip or poetry
- SQLite (included with Python)
- Optional: Docker for containerized deployment

## Production Setup

### 1. Install CT-Vault

```bash
# Clone repository
git clone https://github.com/ProfRandom92/Ctvault-comptext.git
cd Ctvault-comptext

# Install in production mode
pip install .
```

### 2. Configure Environment

Create a `.env` file with configuration:

```bash
# Database
DATABASE_URL=sqlite:////var/lib/ctvault/vault.db

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
API_WORKERS=4

# Logging
LOG_LEVEL=INFO
LOG_FILE=/var/log/ctvault/ctvault.log

# Features
MCP_ENABLED=true
ENABLE_CORS=true
CORS_ORIGINS=*
```

### 3. Initialize Database

```bash
# Create database directory
mkdir -p /var/lib/ctvault
chmod 700 /var/lib/ctvault

# Run initialization
ct-vault init-db
```

### 4. Start Service

#### Option A: Direct

```bash
ct-vault serve --host 0.0.0.0 --port 8000
```

#### Option B: With Systemd

Create `/etc/systemd/system/ctvault.service`:

```ini
[Unit]
Description=CT-Vault Content Management Service
After=network.target

[Service]
Type=simple
User=ctvault
Group=ctvault
WorkingDirectory=/opt/ctvault
Environment="PATH=/opt/ctvault/venv/bin"
ExecStart=/opt/ctvault/venv/bin/ct-vault serve --host 0.0.0.0 --port 8000
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable ctvault
sudo systemctl start ctvault
sudo systemctl status ctvault
```

#### Option C: With Gunicorn

```bash
pip install gunicorn uvicorn

gunicorn ct_vault.api.fastapi_app:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000 \
  --access-logfile - \
  --error-logfile - \
  --log-level info
```

## Docker Deployment

### Build Image

```bash
docker build -t ctvault:latest .
```

### Run Container

```bash
docker run -d \
  --name ctvault \
  -p 8000:8000 \
  -v ctvault-data:/var/lib/ctvault \
  -e DATABASE_URL=sqlite:////var/lib/ctvault/vault.db \
  -e LOG_LEVEL=INFO \
  ctvault:latest
```

### Docker Compose

```bash
docker-compose up -d
```

See `docker-compose.yml` for configuration.

## Nginx Reverse Proxy

```nginx
upstream ctvault {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name ctvault.example.com;

    client_max_body_size 100M;

    location / {
        proxy_pass http://ctvault;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_redirect off;
    }

    location /health {
        access_log off;
        proxy_pass http://ctvault;
    }
}
```

## SSL/TLS Configuration

### Let's Encrypt with Certbot

```bash
sudo apt-get install certbot python3-certbot-nginx

sudo certbot certonly --standalone -d ctvault.example.com

# Update Nginx config
# ssl_certificate /etc/letsencrypt/live/ctvault.example.com/fullchain.pem;
# ssl_certificate_key /etc/letsencrypt/live/ctvault.example.com/privkey.pem;
```

## Database Migration

### SQLite to PostgreSQL (optional)

```bash
# Install PostgreSQL driver
pip install psycopg2-binary

# Update DATABASE_URL
# DATABASE_URL=postgresql://user:password@localhost:5432/ctvault

# Run migration
ct-vault migrate
```

## Monitoring

### Health Check

```bash
curl http://localhost:8000/health
```

### Logging

Check logs:
```bash
# System logs
sudo journalctl -u ctvault -f

# Application logs
tail -f /var/log/ctvault/ctvault.log
```

### Metrics

Enable Prometheus metrics (future enhancement):
```
GET /metrics
```

## Backup & Recovery

### Backup Database

```bash
# SQLite backup
cp /var/lib/ctvault/vault.db /backup/vault.db.$(date +%Y%m%d)

# Or with compression
tar czf /backup/ctvault-$(date +%Y%m%d).tar.gz /var/lib/ctvault/
```

### Restore Database

```bash
# From backup
cp /backup/vault.db.20260427 /var/lib/ctvault/vault.db

# Restart service
sudo systemctl restart ctvault
```

## Performance Tuning

### Database Optimization

```bash
ct-vault optimize
```

### Caching

Configure caching policy in configuration:
- Redis (future enhancement)
- In-memory caching for frequently accessed content

### Connection Pooling

Adjust in `DATABASE_URL`:
```
sqlite:////var/lib/ctvault/vault.db?check_same_thread=false
```

## Troubleshooting

### Service Won't Start

```bash
# Check status
sudo systemctl status ctvault

# View logs
sudo journalctl -u ctvault -n 50

# Test connection
ct-vault status
```

### High Memory Usage

```bash
# Clear cache
ct-vault optimize

# Check running processes
ps aux | grep ct-vault
```

### Database Locked

```bash
# SQLite database locked - check for stale connections
# Solution: Restart service
sudo systemctl restart ctvault
```

### Port Already in Use

```bash
# Find process using port 8000
lsof -i :8000

# Use different port
ct-vault serve --port 8001
```

## Security Best Practices

1. **Use HTTPS/TLS** - Always use SSL certificates
2. **Set DATABASE_URL** - Don't hardcode credentials
3. **Restrict Access** - Use firewall rules
4. **Keep Updated** - Regular security updates
5. **Monitor Logs** - Watch for suspicious activity
6. **Backup Regularly** - Daily automated backups

## Scaling

### Horizontal Scaling (future)

- Load balancing with multiple instances
- Distributed caching with Redis
- Shared database (PostgreSQL recommended)

### Vertical Scaling

- Increase server resources (CPU, RAM)
- Optimize database queries
- Enable connection pooling

## Update Process

```bash
# Backup first
cp /var/lib/ctvault/vault.db /backup/vault.db.backup

# Update package
pip install --upgrade ctvault

# Restart service
sudo systemctl restart ctvault

# Verify
curl http://localhost:8000/health
```

## Support

- GitHub Issues: [https://github.com/ProfRandom92/Ctvault-comptext/issues](https://github.com/ProfRandom92/Ctvault-comptext/issues)
- Documentation: [README.md](../README.md)
- API Reference: [API_ENDPOINTS.md](API_ENDPOINTS.md)

---

Last Updated: 2026-04-27
