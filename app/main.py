from fastapi import FastAPI
from app.database import Base, engine
from app.routes import user_routes, finance_routes, dashboard_routes, auth_routes

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(auth_routes.router)
app.include_router(user_routes.router)
app.include_router(finance_routes.router)
app.include_router(dashboard_routes.router)


@app.get("/")
def home():
    return {"message": "Finance Backend Running 🚀"}