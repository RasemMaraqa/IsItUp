from pydantic import BaseModel, HttpUrl


class WebsiteCreate(BaseModel):
    name: str
    url: HttpUrl
