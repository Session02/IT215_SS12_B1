from model import ProductCreate, ProductModel, ProductUpdate
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

def create_pro(db: Session, product: ProductCreate):
    try:
        new_product = ProductModel(
            sku= product.sku,
            name= product.name,
            price= product.price
        )
        db.add(new_product)
        db.commit()
        db.refresh(new_product)
        return {
            "status_code": status.HTTP_201_CREATED,
            "message": "THÊM THÀNH CÔNG!"
        }
    except Exception as e:
        db.rollback()
        raise HTTPException (
            status_code= status.HTTP_400_BAD_REQUEST,
            detail= {
                "message": "KHÔNG THỂ THÊM SẢN PHẨM MỚI!"
            }
        )
    
def update_product(db: Session, pro: ProductUpdate, id: int):
    curr_pro = db.query(ProductModel).filter(ProductModel.id == id).first()
    if not curr_pro:
        return None
    curr_pro.name = pro.name
    curr_pro.price = pro.price
    db.commit()
    db.refresh(curr_pro)
    return curr_pro