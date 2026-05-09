# from fastapi import FastAPI
# from app.database import engine, Base
# from app.routes.auth import router as auth_router
# from app.routes.solar import router as solar_router
# from app.routes import appliance
# from app.routes.solar_system import router as solar_system_router   # ✅ FIX
# from fastapi.middleware.cors import CORSMiddleware

# app = FastAPI(title="FastAPI Auth Backend")

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# @app.on_event("startup")
# def startup():
#     Base.metadata.create_all(bind=engine)

# # Routes
# app.include_router(auth_router)
# app.include_router(solar_router)
# app.include_router(solar_system_router)   # ✅ FIX
# app.include_router(appliance.router)

# @app.get("/")
# def root():
#     return {"status": "Server running hamza 🚀"}


from fastapi import FastAPI
from app.database import engine, Base
from app.routes.auth import router as auth_router
from app.routes.solar import router as solar_router
from app.routes import appliance
from app.routes.solar_system import router as solar_system_router
from fastapi.middleware.cors import CORSMiddleware
from app.routes.user import router as user_router



app = FastAPI(title="FastAPI Auth Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(solar_router)
app.include_router(solar_system_router)
app.include_router(appliance.router)
app.include_router(user_router)

@app.get("/")
def root():
    return {"status": "Server running 🚀"}