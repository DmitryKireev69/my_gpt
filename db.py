from sqlalchemy import create_engine, select, insert
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Mapped, mapped_column



engine = create_engine('sqlite:///db.sqlite3')

session = sessionmaker(engine)



class Base(DeclarativeBase):
    pass


class ChatRequest(Base):
    __tablename__ = 'chat_request'

    id: Mapped[int] = mapped_column(primary_key=True)
    ip_address: Mapped[str] = mapped_column(index=True)
    message: Mapped[str]
    answer: Mapped[str]


def get_user_requests(ip_address:str) -> list[ChatRequest]:
    with session() as new_session:
        query = select(ChatRequest).filter_by(ip_address=ip_address)
        response = new_session.execute(query)
        return response.scalars().all()

def add_request_data(ip_address:str, message:str, answer:str) -> None:
    with session() as new_session:
        new_request = ChatRequest(
            ip_address=ip_address,
            message=message,
            answer=answer)
        new_session.add(new_request)
        new_session.commit()