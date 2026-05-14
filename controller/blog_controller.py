from sqlalchemy.orm import Session

from models.blog import Blog
from schemas.blog import BlogCreate, BlogUpdate

def create_blog(db:Session, blog:BlogCreate):
    new_blog=Blog(
        title=blog.title,
        description=blog.description,
        image=blog.image,
        user_id=blog.user_id
    )
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

def get_blogs(db:Session):
    return db.query(Blog).all()

def get_single_blog(id:int, db:Session):
    blog=db.query(Blog).filter(Blog.id==id).first()
    if not blog:
        return {"message":"Blog not found"}
    return blog

def update_blog(id:int, update_blog:BlogUpdate, db:Session):
    blog=db.query(Blog).filter(Blog.id==id).first()
    if not blog:
        return {"message":"Blog not found"}
    blog.title=update_blog.title
    blog.description=update_blog.description
    blog.image=update_blog.image
    db.commit()
    db.refresh(blog)
    return blog

def delete_blog(id:int, db=Session):
    blog=db.query(Blog).filter(Blog.id==id).first()
    if not blog:
        return {"message":"Blog not found"}
    db.delete()
    db.commit()
    return {"message": "Blog Deleted successfully"}
