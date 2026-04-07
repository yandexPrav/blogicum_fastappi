from fastapi import APIRouter

from app.api.routes.categories import router as categories_router
from app.api.routes.comments import router as comments_router
from app.api.routes.locations import router as locations_router
from app.api.routes.posts import router as posts_router
from app.api.routes.users import router as users_router


router = APIRouter()

router.include_router(users_router, prefix="/users", tags=["users"])
router.include_router(
    locations_router, prefix="/locations", tags=["locations"]
)
router.include_router(
    categories_router, prefix="/categories", tags=["categories"]
)
router.include_router(posts_router, prefix="/posts", tags=["posts"])
router.include_router(
    comments_router, prefix="/comments", tags=["comments"]
)

