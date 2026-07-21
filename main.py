from fastapi import Depends,HTTPException,FastAPI
import uvicorn

#Database
from database import SessionLocal,engine,Base
from sqlalchemy.orm import Session

#models
from models import testModel

#Schemas
from schemas import testSchemas,updateSchemas


import uvicorn

app = FastAPI()


def get_database():
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()
        
Base.metadata.create_all(bind=engine)

        


@app.get("/")
def test():
    return{"test":"welcome to Fastapi"}

@app.get("/get_emp_details")
def getting_value(
    db: Session= Depends(get_database)
):
    try:
        getdata = db.query(testModel).all()
        return {"message":"Data retirived Success","data": getdata}
    except Exception as e:
        return HTTPException(status_code=400, detail= str(e))
    
@app.get("/get_emp_byID/{emp_id}")
def getting_byid(
    emp_id : int,
    db:Session = Depends(get_database)  
):
    try:
        get_BYID = db.query(testModel).filter(testModel.emp_id == emp_id).first()
        return {"message":"Retrived Successfully", "data": get_BYID}
    except Exception as e:
        return HTTPException(status_code=400,detail=str(e))
    
@app.post("/add_emp_details")
def posting_job(
    data : testSchemas,
    db: Session = Depends(get_database)
):
    try:
        my_data = testModel(
            emp_id = data.emp_id,
            emp_name = data.emp_name,
            email =  data.email,
            age = data.age,
            phone_num = data.phone_num,
            department = data.department,
            jobtitle =  data.jobtitle,
        )
        db.add(my_data)
        db.commit()
        return{"Message":"Data uploaded Successfully"}
    except Exception as e:
        return HTTPException(status_code=400, detail=str(e))
    
@app.patch("/update_emp_details/{id}")
async def updating_emp_list(
    id : int,
    data : updateSchemas,
    db: Session = Depends(get_database)
):
    try:
        db.query(testModel).filter(testModel.emp_id == id).update(
            {
                'emp_name': data.emp_name,
                'email': data.email,
                'age':data.age,
                'phone_num':data.phone_num,
                'department': data.department,
                'jobtitle': data.jobtitle,
            }
        )
        db.commit()
        return {"Data":"Updated Successfully"}
    except Exception as e:
        return HTTPException(status_code=400,detail=str(e))




if __name__ == "__main__":
    uvicorn.run(app, host="192.168.2.27", port=8010)

    