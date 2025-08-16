from sqlalchemy import Column, String, Date, Float
from sqlalchemy.ext.declarative import declarative_base
from database import Base

import uuid


#Base = declarative_base()

class Registration(Base):
    __tablename__ = 'gym_membership'

    user_id = Column(String, primary_key= True, default= lambda: str(uuid.uuid4()))
    name = Column(String)
    email = Column(String)
    address =  Column(String)
    post_code = Column(String)
    city = Column(String)
    date_birth = Column(Date)
    password = Column(String, nullable= False)

