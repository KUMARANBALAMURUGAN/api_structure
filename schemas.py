from pydantic import BaseModel
from datetime import date
class testSchemas(BaseModel):
    emp_id : int
    emp_name : str
    email : str
    age : int
    phone_num : int
    department : str
    jobtitle : str
    
class updateSchemas(BaseModel):
    emp_name : str
    email : str
    age : int
    phone_num : int
    department : str
    jobtitle : str
    
