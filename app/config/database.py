# import os
# from typing import Generator
# from sqlalchemy import create_engine
# from sqlalchemy.orm import declarative_base, sessionmaker, Session
# from app.config.settings import settings
# from app.helpers.logger import logger

# Base = declarative_base()

# def _connect_args(database_url: str) -> dict[str, int]:
#     if database_url.startswith(("postgresql://", "postgresql+psycopg://")):
#         return {"connect_timeout": 5}
#     return {}



# engine = create_engine(settings.DATABASE_URL, echo=settings.DATABASE_ECHO, connect_args=_connect_args(settings.DATABASE_URL))

# SessionLocal = sessionmaker(
#     bind=engine,
#     autocommit=False,
#     autoflush=False
# )

# def init_db():
#     try:
#         Base.metadata.create_all(bind=engine)
#         logger.info("Database tables initialized successfully.")
#     except Exception as e:
#         logger.error(f"Error initializing database tables: {e}")

# def get_db() -> Generator[Session, None, None]:
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()