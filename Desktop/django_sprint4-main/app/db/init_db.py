from app.db.base import Base
from app.db.session import engine


def init_db() -> None:
    # На этапе учебного переноса достаточно автосоздания таблиц,
    # Alembic позже сделает нормальную схему/миграции.
    Base.metadata.create_all(bind=engine)

