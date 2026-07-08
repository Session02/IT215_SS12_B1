from fastapi import FastAPI, Depends, HTTPException, status
from database import Base, engine, get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
from model import ProductModel, ProductCreate, ProductUpdate
from pro_services import create_pro, update_product



app = FastAPI()
Base.metadata.create_all(bind= engine)

@app.get("/test_connection")
def test_connection(db: Session = Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))
        return {
            "message": "KẾT NỐI THÀNH CÔNG!"
        }
    except Exception as e:
        raise HTTPException (
            status_code= status.HTTP_404_NOT_FOUND,
            detail= {
                "status_code": status.HTTP_404_NOT_FOUND,
                "message": "KHÔNG THỂ KẾT NỐI."
            }
        )

@app.post("/products")
def add_pro(product: ProductCreate, db: Session = Depends(get_db)):
    result = create_pro (db, product)
    return result

@app.put("/products/{id}")
def pro_update(id: int, pro: ProductUpdate, db: Session = Depends(get_db)):
    result = update_product(db, pro, id)
    if not result:
        raise HTTPException (
            status_code= status.HTTP_404_NOT_FOUND,
            detail= "ID KHÔNG TỒN TẠI!"
        )
    return {
        "status_code": status.HTTP_200_OK,
        "message": "CẬP NHẬT THÀNH CÔNG.",
        "data": result
    }