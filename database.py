

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-454504558b544ffaa2c3e17dc9b21b93-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY3NTc4NDIsInAiOnsicm9hIjp7Im5zIjpbIjM4ZDQ4MDQ5LTVjYmItNDkyNy05MDNlLWFiMWY1YjNkMGMwNSJdfSwicnciOnsibnMiOlsiMzhkNDgwNDktNWNiYi00OTI3LTkwM2UtYWIxZjViM2QwYzA1Il19fSwicmlkIjoiZmVmZTcyMmEtMmQyYS00ZGY3LWIxOTctMDg5OGJlMzE3OGE2In0.TDPVAxt_SIQxfFH6kw9i8yX43Xe-OVZuJR8i1rRRwv0ynsZ1CdayeOh_PuywGyDUDPzfJjDcftDQqU1GCRWeCQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

