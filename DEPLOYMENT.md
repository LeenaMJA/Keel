# Keel - Deployment Guide

## Production Deployment Options

### Option 1: Docker Deployment (Recommended)

```dockerfile
# Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
# Build and run
docker build -t keel-enterprise .
docker run -p 8000:8000 keel-enterprise
```

### Option 2: Cloud Deployment

#### AWS EC2/ECS
- Use the provided Dockerfile
- Configure ALB for load balancing
- Set up RDS for production database
- Use ElastiCache for Redis

#### Google Cloud Run
```bash
gcloud run deploy keel-enterprise \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

#### Azure Container Instances
```bash
az container create \
  --resource-group myResourceGroup \
  --name keel-enterprise \
  --image keel-enterprise:latest \
  --ports 8000
```

### Option 3: Traditional Server

```bash
# Install system dependencies
sudo apt-get update
sudo apt-get install python3 python3-pip python3-venv nginx

# Set up application
git clone <your-repo>
cd keel-enterprise-platform
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Configure nginx reverse proxy
sudo nano /etc/nginx/sites-available/keel
```

## Environment Configuration

### Production Environment Variables
```bash
# .env.production
DATABASE_URL=postgresql://user:pass@localhost/keel_prod
REDIS_URL=redis://localhost:6379
SECRET_KEY=your-super-secure-secret-key
ENVIRONMENT=production
LOG_LEVEL=INFO
CORS_ORIGINS=https://yourdomain.com
```

### Security Considerations
- Use HTTPS in production
- Configure proper CORS origins
- Set strong SECRET_KEY
- Use environment variables for sensitive data
- Enable rate limiting
- Configure proper logging

## Monitoring & Maintenance

### Health Checks
- Endpoint: `GET /health`
- Database connectivity check
- Redis connectivity check
- Agent status verification

### Logging
- Structured JSON logging
- Log rotation configured
- Error tracking integration ready

### Backup Strategy
- Database backups (automated)
- Configuration backups
- Log archival

## Scaling Considerations

### Horizontal Scaling
- Stateless application design
- Load balancer configuration
- Session management via Redis

### Performance Optimization
- Database connection pooling
- Redis caching
- Async request handling
- Background task processing

## Support

For production deployment support:
- Review logs in `/logs` directory
- Check health endpoint status
- Monitor agent performance metrics
- Verify database connectivity
