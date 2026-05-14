from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.blog import BlogCreate, BlogResponse, BlogUpdate

from controller.blog_controller import (
    create_blog, get_blogs, get_single_blog, update_blog, delete_blog
)

router=APIRouter(
    prefix="/blogs",
    tags="Blogs"
)

@router.post("/", response_model=BlogResponse)
def add_blog(blog:BlogCreate, db:Session=Depends(get_db)):
    return create_blog(db, blog)

@router.get("/")
def get_blog(db:Session=Depends(get_db)):
    return get_blogs(db)

@router.get("/{id}")
def get_single_blog(id:int, db:Session=Depends(get_db)):
    return get_single_blog(id, db)

@router.put("/{id}")
def update_single_blog(id:int, updated_blog: BlogUpdate, db:Session=Depends(get_db)):
    return update_blog(id, updated_blog, db)

@router.delete("/{id}")
def remove_blog(id:int, db:Session=Depends(get_db)):
    return delete_blog(id, db)