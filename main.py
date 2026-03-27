from contextlib import  asynccontextmanager


from fastapi import FastAPI, Depends, UploadFile
from fastapi.staticfiles import StaticFiles
from sqlalchemy.ext.asyncio import AsyncSession
import uvicorn
from watchfiles import awatch

import crud
from schemas import CreateCategory, CreateNew, ResponseCategory, ResponseNew
from database import get_db, engine, Base
from crud import create_category, create_new
from database import MEDIA_DIR



async def init_db():
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

@asynccontextmanager
async def lifespan(app:FastAPI):
    await init_db()
    yield

app=FastAPI(lifespan=lifespan)

app.mount(f"/{MEDIA_DIR}", StaticFiles(directory="media"), name="media")

@app.post("/category/", response_model=ResponseCategory)
async def create_category_endpoint(category:CreateCategory, db:AsyncSession=Depends(get_db)):
    return await create_category(category, db)


@app.get("/category/", response_model=list[ResponseCategory])
async def read_categories_endpoint(db:AsyncSession=Depends(get_db)):
    return await crud.read_categories(db)

@app.get("/category/{category_id/", response_model=ResponseCategory)
async def read_category_endpoint(category_id:int, db:AsyncSession=Depends(get_db)):
    return await crud.read_category(category_id, db)


@app.put("/category/{category_id}", response_model=ResponseCategory)
async def update_category_endpoint(category:CreateCategory,category_id:int, db:AsyncSession=Depends(get_db)):
    return await crud.update_category(category_id, category, db)


@app.delete("/category/{category_id", response_model=ResponseCategory)
async def delete_category_endpoint(category_id:int, db:AsyncSession=Depends(get_db)):
    return await crud.delete_category(category_id, db)




@app.post("/new/", response_model=ResponseNew)
async def create_new_endpoint(name:str,
                              summery:str,
                              category_id:int,
                              picture:UploadFile=None,
                              video:UploadFile=None,
                              db:AsyncSession=Depends(get_db)):
    new=CreateNew(name=name, summery=summery,category_id=category_id)
    return await create_new(new, db, picture, video)

@app.get("/new/", response_model=list[ResponseNew])
async def read_news_endpoint(db:AsyncSession=Depends(get_db)):
    return await crud.read_news(db)

@app.get("/new/{new_id}/", response_model=ResponseNew)
async def read_new_endpoint(new_id:int, db:AsyncSession=Depends(get_db)):
    return await crud.read_new(new_id, db)

@app.put("/new/{new_id}/", response_model=ResponseNew)
async def update_new_endpoint(new:CreateNew, new_id:int, db:AsyncSession=Depends(get_db)):
    return await crud.update_new(new_id, new, db)

@app.delete("/new/{new_id}", response_model=ResponseNew)
async def delete_new_endpoint(new_id:int, db:AsyncSession=Depends(get_db)):
    return await crud.delete_new(new_id, db)



uvicorn.run(app)