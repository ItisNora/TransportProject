from sqlmodel import SQLModel, create_engine, Session
from models import *
from supabase import Client,create_client
from config import SUPABASE_URL,SUPABASE_KEY
engine= create_engine('sqlite:///database.db')

def init_db():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

supabase : Client = create_client(supabase_key=SUPABASE_KEY,supabase_url=SUPABASE_URL)
