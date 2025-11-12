from sqlalchemy import create_engine, text

# машина соединений
engine = create_engine('sqlite+pysqlite:///:memory:', echo=True, future=True)

# создавать соединения с помощью контекстного менеджера
with engine.connect() as conn:
    result = conn.execute(text("SELECT 'Hello world'"))
    # если генератор
    for entery in result.scalars():
        print(entery)

    for entery in result:
        print(entery)


    # Методы
    # print(result)
    # print()
    # print(result.all())
    # print(result.scalar())
    # print(result.scalars().all())
    # print(result.scalars().one_or_none())
    # print(result.scalar_one())
    # print(result.scalar_one_or_none())

