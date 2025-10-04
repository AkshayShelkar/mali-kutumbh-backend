from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class People(BaseModel):
    id : Optional[int]
    Name:Optional[str]
    Phone:Optional[str]
    EnglishName:Optional[str]
    EnglishPhone:Optional[str]
    CreatedOn: datetime