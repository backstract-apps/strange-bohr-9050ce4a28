

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-ce9be193081743929cbe41bc5fec0c47-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzM5OTgwMjcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQwYTg1LTlhMDEtNzM3Mi05ZTU4LWQ3ZDYyMjAwYTNkYyJdfSwicnciOnsibnMiOlsiMDE5ZDBhODUtOWEwMS03MzcyLTllNTgtZDdkNjIyMDBhM2RjIl19fSwicmlkIjoiNTg2MjBiNGYtOTU3Ny00MDViLWJmYjUtZGRiMjk1NzRhNzk4In0.Y_GE47EKEAKx95tGw40rEuT8D4z2R9ctZvMASZqZCpA_9kyOfN3zJeQW3vYLa_GNp_s3_ViKBCjhSpylUi_7Ag",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

