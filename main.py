from fastapi import FastAPI, HTTPException, Query
from sqlalchemy.exc import IntegrityError
from fastapi.responses import FileResponse
from pathlib import Path
from schemas import WebsiteCreate
from crud import (
    add_website,
    get_website,
    get_website_status,
    get_check_history,
    get_websites
)

app = FastAPI(title="IsItUp")


@app.get("/")
def root():
    return {"message": "IsItUp API is UP"}


@app.get("/websites")
def list_websites():
    return get_websites()


@app.post("/websites", status_code=201)
def create_website(website: WebsiteCreate):
    try:
        website_id = add_website(
            website.name,
            str(website.url)
        )

        return {
            "id": website_id,
            "message": "Website Registered ya Basha"
        }

    except IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="website could not be added"
        )


@app.get("/websites/{website_id}")
def website_details(website_id: int):
    website = get_website(website_id)

    if website is None:
        raise HTTPException(
            status_code=404,
            detail="Website not found"
        )

    return website


@app.get("/websites/{website_id}/history")
def website_history(
    website_id: int,
    limit: int = Query(default=10, ge=1, le=100)
):
    if get_website(website_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Website not found"
        )
    return get_check_history(website_id, limit)


@app.get("/websites/{website_id}/stats")
def website_stats(website_id: int):
    if get_website(website_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Website not found"
        )
    return get_website_status(website_id)


@app.get("/dashboard")
def dashboard():
    return FileResponse(
        Path(__file__).resolve().parent / "dashboard.html"
    )