from sqlalchemy import JSON, BigInteger, Column, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///currency.db"

DEFAULT_BASE = "EUR"
DEFAULT_CODES = ["USD", "GBP", "NOK"]

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)
Base = declarative_base()


class UserSettings(Base):
    __tablename__ = "user_settings"

    user_id = Column(BigInteger, primary_key=True)
    base = Column(String, nullable=False)
    codes = Column(JSON, nullable=False)


Base.metadata.create_all(engine)


def load_settings(user_id: int) -> UserSettings:
    with SessionLocal() as session:
        settings = session.get(UserSettings, user_id)
    if settings is None:
        return UserSettings(user_id=user_id, base=DEFAULT_BASE, codes=DEFAULT_CODES)
    return settings


def save_codes(user_id: int, codes: list[str]) -> None:
    with SessionLocal() as session:
        settings = session.get(UserSettings, user_id)
        if settings is None:
            settings = UserSettings(user_id=user_id, base=DEFAULT_BASE)
            session.add(settings)
        settings.codes = codes
        session.commit()


if __name__ == "__main__":
    print("before:", load_settings(1).codes)
    save_codes(1, ["PLN", "JPY"])
    print("after:", load_settings(1).codes)