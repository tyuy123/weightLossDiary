from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import users, auth, diary, weight, water
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="减肥日记 API",
    description="减肥日记应用的后端 API 服务",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["认证"])
app.include_router(users.router, prefix="/api/users", tags=["用户管理"])
app.include_router(diary.router, prefix="/api/diary", tags=["饮食日记"])
app.include_router(weight.router, prefix="/api/weight", tags=["体重记录"])
app.include_router(water.router, prefix="/api/water", tags=["饮水量记录"])


@app.get("/")
def root():
    return {"message": "减肥日记 API 服务运行中", "version": "1.0.0"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
