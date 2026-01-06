from fastapi import FastAPI
from app.routes import auth_routes, book_routes
from app.db.database import engine
from app.db.base import Base
from app.models import user, book,author

app = FastAPI(title="Role Based Book API")

Base.metadata.create_all(bind=engine)

app.include_router(auth_routes.router)
app.include_router(book_routes.router)
