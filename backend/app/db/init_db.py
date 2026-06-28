from app.db import models
from app.db.database import Base, engine


def init_database():
    Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    init_database()
    print("MySQL 数据表创建成功")##根据models.py中定义的模型，创建SQL数据表