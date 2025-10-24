from fastapi import FastAPI
from Routes.users_routes import router as users_router
from Routes.users_stats_routes import router as users_stats_routes
from Routes.solicitudes_routes import router as solicitudes_routes
from Routes.post_routes import router as posts_routes

# userRouter = users_router()

app = FastAPI(title="EC - En Comunidad")

app.include_router(users_router, prefix="/usuarios", tags=["usuarios"])
app.include_router(users_stats_routes, prefix="/stats", tags=["stats"])
app.include_router(solicitudes_routes, prefix="/solicitudes-de-amistad", tags=["solicitudes"])
app.include_router(posts_routes, prefix= "/posts", tags= ["posts"])

@app.get("/health")
def health():
    return {"status": "ok"}
