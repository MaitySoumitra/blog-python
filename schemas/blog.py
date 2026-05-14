from pydantic import BaseModel
from typing import Optional

class BlogCreate(BaseModel):
    title:str
    description:str
    image:Optional[str]=None
    user_id:int

class BlogUpdate(BaseModel):
    title:str
    description:str
    image:Optional[str]=None

class BlogResponse(BaseModel):
    id:int
    title:str
    description:str
    image:Optional[str]=None
    user_id:int

class config:
    from_attributes=True