from collections.abc import AsyncGenerator
import uuid

from sqlalchemy import Column, String, Text, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from datetime import datetime

# Define the SQLite connection URL. 
# We are using aiosqlite, which is the asynchronous driver required for async FastAPI apps.
DATABASE_URL = "sqlite+aiosqlite:///./db"

# Create a base class for all SQLAlchemy declarative models
class Base(DeclarativeBase):
    pass

# Define the Post model which represents the 'posts' table in your database
class Post(Base):
    __tablename__ = "posts" # The actual name of the table in the database

    # Unique identifier for each post, automatically generated as a UUID4 string
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    # Optional text caption provided by the user
    caption = Column(Text)
    # The remote URL where the file is hosted (returned by ImageKit)
    url = Column(String, nullable=False)
    # The type of file uploaded (e.g., 'image' or 'video')
    file_type = Column(String, nullable=False)
    # The final name of the file as saved in ImageKit
    file_name = Column(String, nullable=False)
    # Timestamp of when the record was created, defaults to the current UTC time
    created_at = Column(DateTime, default=datetime.utcnow)

# Create the asynchronous database engine
engine = create_async_engine(DATABASE_URL)

# Create a session factory that generates asynchronous database sessions.
# expire_on_commit=False prevents issues where accessing an object's attributes 
# after the transaction is committed raises an unexpected error.
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)

# Helper function to create all tables in the database based on the models defined above.
# This is automatically called during the FastAPI lifespan startup event in app.py.
async def create_db_and_tables():
    async with engine.begin() as conn:
        # run_sync is used to run synchronous SQLAlchemy schema generation safely in an async context
        await conn.run_sync(Base.metadata.create_all)

# Dependency function to provide an active database session for your FastAPI endpoints.
# Yields an AsyncSession that is used to interact with the database, and closes it automatically when done.
async def get_async_session() -> AsyncGenerator[AsyncSession, None]:  
    async with async_session_maker() as session:
        yield session