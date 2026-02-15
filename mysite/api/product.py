from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import Product
from mysite.database.schema import ProductOutSchema, ProductInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

product_router = APIRouter(prefix='/product', tags=['Product'])
async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@product_router.post('/', response_model=ProductOutSchema)
async def create_product(product:ProductInputSchema, db:Session = Depends(get_db)):
     product =  Product(**product.dict())
     db.add(product)
     db.commit()
     db.refresh(product)
     return product

@product_router.get('/', response_model=List[ProductOutSchema])
async def list_product(db:Session = Depends(get_db)):
     return db.query(Product).all()

@product_router.get('/{product_id/}', response_model=ProductOutSchema)
async def detail_product(product: int, db:Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id==product).first()
    if not product:
        raise HTTPException(detail='error!', status_code=400)
    return product

@product_router.put('/{product_id}', response_model=dict)
async def update_product(product_id: int,product:ProductInputSchema,
                          db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(detail='error', status_code=400)

    for product_key, product_value in product.dict().items():
        setattr(product_db, product_key, product_value)
    db.commit()
    db.refresh(product_db)
    return {'message': 'update'}


@product_router.delete('/{product_id}', response_model=dict)
async def delete_product(product_id: int, db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id == product_id).first()
    if not product_db:
        raise HTTPException(detail='error', status_code=400)
    db.delete(product_db)
    db.commit()
    return {'message': 'succes'}
