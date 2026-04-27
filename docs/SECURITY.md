# CT-Vault Security Guide

## Overview

This document outlines security measures, best practices, and recommendations for deploying and operating CT-Vault.

## Implemented Security Measures

### Input Validation

**SQL Injection Prevention:**
- All database queries use parameterized statements
- No string concatenation in SQL
- SQLAlchemy ORM handles query escaping

**Path Traversal Protection:**
- File paths validated against `..` and absolute paths
- Path resolution normalized and checked
- See `ct_vault/utils/validation.py`

**Content Validation:**
- Maximum size limits enforced (1MB default)
- Content type validation
- Unicode handling with proper encoding

**Link Format Validation:**
- Wikilink format (`[[...]]`) enforced
- Link targets validated

### Database Security

**Configuration:**
- SQLite default with WAL mode for concurrency
- Database file with restricted permissions (600 on Unix)
- No database credentials in code

**Access Control:**
- Single-user access model (SQLite)
- Future: User authentication per connection

## Security Best Practices

### Deployment

1. **Use HTTPS/TLS**
   ```nginx
   listen 443 ssl;
   ssl_certificate /path/to/cert.pem;
   ssl_certificate_key /path/to/key.pem;
   ssl_protocols TLSv1.2 TLSv1.3;
   ```

2. **Environment Variables**
   ```bash
   # Never commit .env files
   # Use secure vaults: AWS Secrets Manager, HashiCorp Vault
   
   export DATABASE_URL="sqlite:///secure/path/vault.db"
   export SECRET_KEY="$(openssl rand -base64 32)"
   ```

3. **File Permissions**
   ```bash
   # Restrict database access
   chmod 600 /var/lib/ctvault/vault.db
   
   # Restrict storage directory
   chmod 700 /var/lib/ctvault/vault_storage
   
   # Restrict application directory
   chmod 755 /opt/ctvault
   ```

4. **Firewall Rules**
   ```bash
   # Only allow API traffic on needed ports
   iptables -A INPUT -p tcp --dport 8000 -s <trusted-ip> -j ACCEPT
   iptables -A INPUT -p tcp --dport 8000 -j DROP
   ```

### Application Security

1. **Content Validation**
   - All user input validated before processing
   - Maximum content size: 1MB (configurable)
   - File path validation prevents directory traversal

2. **Error Handling**
   - Errors logged with details
   - Generic error messages returned to clients
   - No sensitive information in error responses

3. **Logging**
   - Log all authentication attempts (future)
   - Log administrative actions
   - Monitor for suspicious patterns
   - Don't log sensitive data (passwords, keys)

## Future Security Enhancements

### Authentication

**JWT Tokens** (planned):
```python
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer

security = HTTPBearer()

async def verify_token(credentials: HTTPCredentials = Depends(security)):
    token = credentials.credentials
    # Verify JWT signature and claims
    payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    return payload
```

**API Keys** (alternative):
```python
API_KEY_HEADER = Header(...)

async def verify_api_key(api_key: str = API_KEY_HEADER):
    if api_key not in valid_keys:
        raise HTTPException(status_code=403, detail="Invalid API key")
```

### Rate Limiting

**Prevent Brute Force Attacks:**
```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app = FastAPI()
app.state.limiter = limiter

@app.post("/hash")
@limiter.limit("100/minute")
async def hash_content(request: Request, data: ContentHashRequest):
    ...
```

### Encryption

**At Rest** (planned):
- Encrypt sensitive database fields
- Use cryptography library

**In Transit:**
- HTTPS/TLS mandatory
- Certificate pinning optional

### Audit Logging

**Track Changes:**
```python
await db.log_audit(
    action="store_content",
    user_id=user_id,
    resource_id=hash_val,
    timestamp=datetime.utcnow(),
    ip_address=request.client.host
)
```

## Vulnerability Scanning

### Regular Scanning

**Automated Tools:**
```bash
# Code vulnerabilities (SAST)
bandit -r ct_vault

# Dependency vulnerabilities
safety check

# Container scanning
trivy scan ctvault:latest
```

**GitHub Actions:**
- Runs automatically on push/PR
- Daily scheduled security scans
- See `.github/workflows/security.yml`

### Dependency Management

**Keep Dependencies Updated:**
```bash
# Check for outdated packages
pip list --outdated

# Update all packages
pip install --upgrade -r requirements.txt

# Pin specific versions
pip install fastapi==0.110.0
```

### OWASP Top 10 Mitigation

| Vulnerability | Status | Mitigation |
|---|---|---|
| Injection | ✅ Mitigated | Parameterized queries |
| Broken Auth | ⏳ Planned | JWT/API Key tokens |
| Sensitive Data | ✅ Mitigated | HTTPS + .env files |
| XXE | ✅ Safe | FastAPI uses JSON only |
| Broken Access Control | ⏳ Planned | Role-based access |
| Security Misconfiguration | ✅ Mitigated | Secure defaults |
| XSS | ✅ Safe | JSON API, no templates |
| Insecure Deserialization | ✅ Safe | Pydantic validation |
| Using Components with Vulns | ✅ Monitored | Safety + Bandit |
| Insufficient Logging | ⏳ Enhanced | Audit logging planned |

## Security Incident Response

### Reporting a Vulnerability

**Do NOT create public GitHub issues for security vulnerabilities.**

1. Email: security@example.com (configure this)
2. Include:
   - Vulnerability description
   - Impact assessment
   - Reproduction steps
   - Suggested fix (optional)

3. Expected response time: 48 hours

### Response Process

1. **Acknowledge** receipt within 24 hours
2. **Assess** severity and impact
3. **Develop** fix in private branch
4. **Test** thoroughly
5. **Release** security patch
6. **Disclose** vulnerability responsibly

## Compliance

### Data Protection

**GDPR Considerations:**
- No personal data collection by default
- Users responsible for compliance
- Support for data deletion (future)

**HIPAA (if handling PHI):**
- Encryption required
- Access logging mandatory
- Business associate agreement needed

## Security Checklist

- [ ] All dependencies up-to-date
- [ ] No hardcoded credentials in codebase
- [ ] Database file permissions: 600
- [ ] Application running as non-root user
- [ ] HTTPS/TLS enabled in production
- [ ] Firewall rules configured
- [ ] Regular backups encrypted
- [ ] Monitoring and alerting active
- [ ] Security scanning enabled
- [ ] Access logs retained
- [ ] Incident response plan documented
- [ ] Security testing in CI/CD

## Additional Resources

### Security Standards
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [CWE/SANS Top 25](https://cwe.mitre.org/top25/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)

### Tools
- [OWASP Dependency-Check](https://owasp.org/www-project-dependency-check/)
- [Trivy Container Scanner](https://github.com/aquasecurity/trivy)
- [SonarQube](https://www.sonarqube.org/)

### Python Security
- [Python Security Documentation](https://docs.python.org/3/library/security_warnings.html)
- [Bandit Documentation](https://bandit.readthedocs.io/)
- [Safety Documentation](https://safetycli.com/)

## Support

For security questions or concerns:
- GitHub Issues (non-sensitive): [GitHub Issues](https://github.com/ProfRandom92/Ctvault-comptext/issues)
- Security Policy: [SECURITY.md](SECURITY.md)

---

Last Updated: 2026-04-27
