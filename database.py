

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-7f7568e199824866919a44b038ff9016-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc5NjQ4NDcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRmNmY2LThiMDEtNzk3ZC05YWYwLTI3ZDM5NzMzNmFiNiJdfSwicnciOnsibnMiOlsiMDE5ZGY2ZjYtOGIwMS03OTdkLTlhZjAtMjdkMzk3MzM2YWI2Il19fSwicmlkIjoiYjJkNzFkN2ItZDA1NC00MTdkLTk3ZTQtNWI0NmQwNWM2YzczIn0.UKFVmnJFUwbsk1MiGhkVfgDsBAb5_dbKGPcIi63u9fzFKc38XEQH28l20K-pxcYsM0Uy43eqtLC16c2fteziAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

