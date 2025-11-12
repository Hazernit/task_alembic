from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, select
from sqlalchemy.orm import registry, declarative_base, as_declarative, declared_attr, Session

# машина соединений
engine = create_engine('sqlite+pysqlite:///:memory:', echo=True, future=True)
# mapper_registry = registry()
# print(mapper_registry)
# Base = mapper_registry.generate_base()
# одна функция которая делает то что сверху

# Base = declarative_base()

# class AbstactModel(Base):
@as_declarative() # Вместо Base
class AbstactModel():
    id = Column(Integer, autoincrement=True, primary_key=True)

    @classmethod
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()


class UserModel(AbstactModel):
    __tablename__ = 'user'
    name = Column(String(30))
    full_name = Column(String(50))


class AddressModel(AbstactModel):
    __tablename__ = 'address'
    email = Column(String(30), nullable=False)
    user_id = Column(Integer, ForeignKey('user.id'))


# создаём модели
user = UserModel(name='John', full_name='John Doe')
# добавление пользователя в бд
with Session(engine) as session:
    with session.begin():
        AbstactModel.metadata.create_all(engine)
        session.add(user)
        # session.commit()
    with session.begin():
        res = session.execute(select(UserModel).where(UserModel.id == 1))
        user = res.scalars().one()
# print(UserModel.__table__.__dict__)
# print(AddressModel.__table__)

