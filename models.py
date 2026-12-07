from datetime import datetime,date,timezone
from sqlmodel import SQLModel, Field

def get_utc_now() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


class Category(SQLModel, table=True):
    __tablename__ = "categories"

    id: int | None = Field(default=None, primary_key=True)
    title: str = Field()
    slug: str = Field()
    description: str = Field()


class Content(SQLModel, table=True):
    __tablename__ = "contents"

    id: int | None = Field(default=None, primary_key=True)
    title: str = Field()
    slug: str = Field()
    category_id: int = Field(foreign_key="categories.id")
    description: str = Field()
    poster_image: str | None = Field(default=None)
    release_date: date = Field()
    total_episodes: int | None = Field(default=None)
    runtime: str = Field()
    budget: float = Field()
    language: str = Field()
    country: str = Field()
    director: str = Field()
    created_at: datetime = Field(default_factory=get_utc_now,nullable=False)
    updated_at: datetime = Field(default_factory=get_utc_now,nullable=False,sa_column_kwargs={"onupdate": get_utc_now})

class AnimeCast(SQLModel, table=True):
    __tablename__ = "anime_casts"

    id: int | None = Field(default=None, primary_key=True)
    anime_id: int = Field()
    cast_name: str = Field()
    gender: str = Field()
    photo: str = Field()
    character_name: str = Field()
    description: str = Field()
    created_at: datetime = Field(default_factory=get_utc_now, nullable=False)
    updated_at: datetime = Field(default_factory=get_utc_now, nullable=False,sa_column_kwargs={"onupdate": get_utc_now})

class Genre(SQLModel, table=True):
    __tablename__ = "genres"

    id: int | None = Field(default=None, primary_key=True)
    title: str = Field()
    slug: str = Field()
    description: str = Field()
    created_at: datetime = Field(default_factory=get_utc_now, nullable=False)
    updated_at: datetime = Field(default_factory=get_utc_now, nullable=False,sa_column_kwargs={"onupdate": get_utc_now})

class Review(SQLModel, table=True):
    __tablename__="reviews"

    id: int | None = Field(default=None, primary_key=True)
    anime_id: int = Field()
    user_id: int = Field()
    message: str = Field()
    rating: float = Field()
    created_at: datetime = Field(default_factory=get_utc_now, nullable=False)
    updated_at: datetime = Field(default_factory=get_utc_now, nullable=False,sa_column_kwargs={"onupdate": get_utc_now})

class User(SQLModel, table=True):
    __tablename__ = "users"

    id: int | None = Field(default=None, primary_key=True)
    fullname: str = Field()
    email: str = Field()
    username: str = Field()
    phone: int = Field()
    password: str = Field()
    profile_image: str = Field()
    bio: str = Field()
    created_at: datetime = Field(default_factory=get_utc_now, nullable=False)
    updated_at: datetime = Field(default_factory=get_utc_now, nullable=False,sa_column_kwargs={"onupdate": get_utc_now})

class Menu(SQLModel, table=True):
    __tablename__ = "menus"

    id: int | None = Field(default=None, primary_key=True)
    title: str = Field()
    url: str = Field()

class Slider(SQLModel, table=True):
    __tablename__ = "sliders"

    id: int | None = Field(default=None, primary_key=True)
    image: str = Field()
    title: str = Field()
    details: str = Field()
    url: str = Field()
    button_label: str = Field()
