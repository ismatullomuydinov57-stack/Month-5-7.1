from pathlib import Path
import shutil
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import  HTTPException, UploadFile

from schemas import  CreateCategory, ResponseCategory, CreateNew, ResponseNew
from models import Category, New
from database import MEDIA_DIR

async def create_category(category:CreateCategory, db:AsyncSession)-> ResponseCategory:
    db_category=Category(**category.model_dump())
    db.add(db_category)
    await db.commit()
    await db.refresh(db_category)
    return ResponseCategory.validate(db_category)


async def read_categories(db:AsyncSession)-> list[ResponseCategory]:
    results= await db.execute(select(Category))
    return [ResponseCategory.model_validate(category) for category in results.scalars().all()]

async def read_category(category_id:int, db:AsyncSession)->ResponseCategory:
    category=await db.get(Category, category_id)
    if not category:
        raise HTTPException(status_code=404, detail="category not found")
    return ResponseCategory.model_validate(category)

async def update_category(category_id:int, category:CreateCategory, db:AsyncSession)-> ResponseCategory:
    db_category=await db.get(Category, category_id)
    if not db_category:
        raise HTTPException(status_code=404, detail="category not found")
    for attr, value in category.__dict__.items():
        setattr(db_category, attr, value)

    await db.commit()
    await db.refresh(db_category)
    return ResponseCategory.model_validate(category)


async def delete_category(category_id:int, db:AsyncSession)-> dict:
    category=await db.get(Category, category_id)
    if not category:
        raise HTTPException(status_code=404, detail="category not found")
    await db.delete(category)
    await db.commit()

    return {"message":"category deleted successfully"}



async def create_new(new:CreateNew, db:AsyncSession, picture:UploadFile=None, video:UploadFile=None)->ResponseNew:

    if picture:
       picture_extension=picture.filename.split(".")[-1]
       if picture_extension.lower() not in ["jpg", "jpeg", "png", "bmp"]:
           raise HTTPException(status_code=404, detail="File type is not compatible")

    if video:
        video_extension=video.filename.split(".")[-1]
        if video_extension.lower() not in ["mp4", "avi", "mow"]:
            raise HTTPException(status_code=404, detail="File type is not compatible")


    db_new=New(**new.model_dump())
    db.add(db_new)
    await db.commit()
    await db.refresh(db_new)

    if picture:
        picture_path =Path(MEDIA_DIR) / f"new_{db_new.id}_picture.{picture_extension}"
        with picture_path.open(mode="wb") as buffer:
            shutil.copyfileobj(picture.file, buffer)
        db_new.picture=str(picture_path)

    if video:
        video_path=Path(MEDIA_DIR) / f"new_{db_new.id}_video.{video_extension}"
        with video_path.open(mode="wb") as buffer:
            shutil.copyfileobj(video.file, buffer)
        db_new.video=str(video_path)

    await db.commit()
    await db.refresh(db_new)
    return ResponseNew.validate(db_new)



async def read_news(db:AsyncSession)-> list[ResponseNew]:
    results=await db.execute(select(New))
    return [ResponseNew.model_validate(new) for new in results.scalars().all()]

async def read_new(new_id:int, db:AsyncSession)-> ResponseNew:
    new=await db.get(New, new_id)
    if not new:
        raise HTTPException(status_code=404, detail="new not found")
    return ResponseNew.model_validate(new)

async def update_new(new_id:int, new:CreateNew, db:AsyncSession)-> ResponseNew:
    db_new=await db.get(New, new_id)
    if not db_new:
        raise HTTPException(status_code=404, detail="newnot found")
    for attr, value in new.__dict__.items():
        setattr(db_new,attr, value)
    await db.commit()
    await db.refresh(db_new)
    await ResponseNew.model_validate(new)


async def delete_new(new_id:int, db:AsyncSession)-> dict:
    new=await db.get(New, new_id)
    if not new:
        raise HTTPException(status_code=404, detail="new not found")
    await db.delete(new)
    await db.commit()
    return {"message":"new deleted successfull"}




