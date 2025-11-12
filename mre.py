from sqlalchemy import create_engine, MetaData, Integer, String
from sqlalchemy.orm import Mapped, DeclarativeBase, Session, mapped_column


# engine = create_engine('sqlite+pysqlite:///:memory:', echo=True, future=True)
engine = create_engine('postgresql+psycopg2://localhost/sqlalchemy', echo=True, future=True)

class Base(DeclarativeBase):
    metadata: MetaData = MetaData()

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(100))
    phone: Mapped[str] = mapped_column(String(20))

class Room(Base):
    __tablename__ = "rooms"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    capacity: Mapped[int] = mapped_column(Integer)
    price: Mapped[int] = mapped_column(Integer)

class Booking(Base):
    __tablename__ = "bookings"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    room_id: Mapped[int] = mapped_column(Integer)
    start_date: Mapped[str] = mapped_column(String(20))
    end_date: Mapped[str] = mapped_column(String(20))
    created_by: Mapped[int] = mapped_column(Integer)
    created_at: Mapped[str] = mapped_column(String(20))

class BookingUser(Base):
    __tablename__ = "booking_user"
    booking_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, primary_key=True)


Base.metadata.create_all(engine)

# DeclarativeBase.metadata.create_all(engine)
