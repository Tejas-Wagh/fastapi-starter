from fastapi import FastAPI
from routers.auth import router as authRouter
import core.models as dbModels
from core.database import engine


dbModels.Base.metadata.create_all(bind = engine)

app = FastAPI()


app.include_router(authRouter)