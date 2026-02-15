from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import SubCategory
from mysite.database.schema import SubCategoryOutSchema, SubCategoryInputSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

subcategory_router = APIRouter(prefix='/sub_category', tags=['SubCategory'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@subcategory_router.post('/', response_model=SubCategoryOutSchema)
async def create_sub_category(sub_category:SubCategoryInputSchema, db:Session = Depends(get_db)):
     sub_category =  SubCategory(**sub_category.dict())
     db.add(sub_category)
     db.commit()
     db.refresh(sub_category)
     return sub_category

@subcategory_router.get('/', response_model=List[SubCategoryOutSchema])
async def list_sub_category(db:Session = Depends(get_db)):
     return db.query(SubCategory).all()

@subcategory_router.get('/{sub_category_id/}', response_model=SubCategoryOutSchema)
async def detail_sub_category(sub_category: int, db:Session = Depends(get_db)):
    sub_category = db.query(SubCategory).filter(SubCategory.id==sub_category).first()
    if not sub_category:
        raise HTTPException(detail='error!', status_code=400)
    return sub_category

@subcategory_router.put('/{subcategory_id}', response_model=dict)
async def update_subcategory(subcategory_id: int,subcategory:SubCategoryInputSchema,
                          db: Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()
    if not subcategory:
        raise HTTPException(detail='error', status_code=400)

    for subcategory_key, subcategory_value in subcategory.dict().items():
        setattr(subcategory_db, subcategory_key, subcategory_value)
    db.commit()
    db.refresh(subcategory_db)
    return {'message': 'update'}


@subcategory_router.delete('/{subcategory_id}', response_model=dict)
async def delete_subcategory(subcategory_id: int, db: Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()
    if not subcategory_db:
        raise HTTPException(detail='error', status_code=400)
    db.delete(subcategory_db)
    db.commit()
    return {'message': 'succes'}
