"""
Enterprise Data Reconciliation Platform
Main application entry point
"""

import asyncio
import logging
import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from rich.console import Console
from rich.logging import RichHandler

from src.core.config import get_settings
from src.core.database import init_database
from src.agents.orchestrator import AgentOrchestrator
from src.api.routes import api_router
from src.monitoring.metrics import setup_monitoring
from src.monitoring.logging_config import setup_logging
from src.monitoring.alerts import start_health_monitoring

# Get settings
settings = get_settings()

# Setup comprehensive logging
setup_logging()

logger = logging.getLogger(__name__)

# Global orchestrator instance
orchestrator = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    global orchestrator
    
    logger.info("🚀 Starting Enterprise Data Reconciliation Platform")
    
    # Initialize database
    await init_database()
    logger.info("✅ Database initialized")
    
    # Initialize agent orchestrator
    orchestrator = AgentOrchestrator()
    await orchestrator.start()
    logger.info("✅ Agent swarm activated")
    
    # Set orchestrator reference for routes
    import src.api.routes as routes_module
    routes_module.orchestrator = orchestrator
    
    # Setup monitoring
    setup_monitoring()
    logger.info("✅ Monitoring configured")
    
    # Start health monitoring
    asyncio.create_task(start_health_monitoring())
    logger.info("✅ Health monitoring started")
    
    yield
    
    # Cleanup
    if orchestrator:
        await orchestrator.stop()
    logger.info("🛑 Platform shutdown complete")

# Create FastAPI application
app = FastAPI(
    title="Enterprise Data Reconciliation Platform",
    description="AI-powered data reconciliation and insights platform",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include API routes
app.include_router(api_router, prefix="/api/v1")

# Include dashboard route at root level
app.include_router(api_router)

@app.get("/api")
async def api_root():
    """API root endpoint"""
    return {
        "message": "Enterprise Data Reconciliation Platform API",
        "version": "1.0.0",
        "status": "active",
        "agents": await orchestrator.get_status() if orchestrator else {}
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        # Check database connection
        from src.core.database import get_db_session
        async with get_db_session() as db:
            await db.execute("SELECT 1")
        
        # Check agent status
        agent_status = await orchestrator.get_status() if orchestrator else {}
        
        return {
            "status": "healthy",
            "database": "connected",
            "agents": agent_status,
            "timestamp": "2025-09-13T14:19:10-04:00"
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise HTTPException(status_code=503, detail="Service unavailable")

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.ENVIRONMENT == "development",
        workers=1 if settings.ENVIRONMENT == "development" else settings.WORKERS
    )
