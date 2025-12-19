"""API routers for Saka bouldering app."""

from saka.routers.climbs import router as climbs_router
from saka.routers.gyms import router as gyms_router
from saka.routers.routes import router as routes_router

__all__ = ["climbs_router", "gyms_router", "routes_router"]
