from sqlalchemy import create_engine, text, MetaData, Table, Column, Integer, String, BigInteger, ForeignKey
from sqlalchemy.orm import Session

# машина соединений
engine = create_engine('sqlite+pysqlite:///:memory:', echo=True, future=True)
# один объект методанных - одна схема
metadata = MetaData()

user_table = Table(
    'user',
    metadata,
    Column('id', Integer, primary_key=True),
    Column('user_id', BigInteger, unique=True),
    Column('fullname', String),

)

# Таблица ссылается на эту
address = Table(
    "address",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("user_id", Integer, ForeignKey("user.user_id")),
    Column("email_address", String, nullable=False),

)
# Создали бд
metadata.create_all(engine)
# Дропаем бд
# Если таблицы связаны, то сначала нужно удалить таблицу, что ссылается, на которую ссылается
metadata.drop_all(engine)

# использовать утилиты для миграций - alembic

# c - коллекция всех столбцов(columns)
print(user_table.c.keys())