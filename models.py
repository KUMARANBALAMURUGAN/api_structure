from database import Base
from sqlalchemy.types import Integer,String,BigInteger
from sqlalchemy.schema import Column
from sqlalchemy import (
    Column, BigInteger, String, Integer
)
from sqlalchemy.sql import func

class testModel(Base):
    __tablename__="employee_details"
    id = Column(Integer,primary_key=True, autoincrement= True)
    emp_id = Column(Integer, unique=True)
    emp_name = Column(String(200))
    email = Column(String(200),unique=True)
    age = Column(Integer)
    phone_num = Column(BigInteger)
    department = Column(String(100))
    jobtitle = Column(String(100))
    

