from fastapi import APIRouter

from .v1.agents import router as agent_router
from .v1.health import router as health_router
from .v1.users import router as users_router

router = APIRouter(prefix="/api/v1")

router.include_router(health_router)
router.include_router(users_router)
router.include_router(agent_router)

__all__ = ["router"]

if __name__ == "__main__":
    fastapi.run("api:router", host="0.0.0.0", port=8001)