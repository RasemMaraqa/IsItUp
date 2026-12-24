from database import SessionLocal
from models import Website, Check


def add_website(name: str, url: str):
    db = SessionLocal()

    try:
        website = Website(
            name=name,
            url=url
        )

        db.add(website)
        db.commit()
        db.refresh(website)

        return website.id

    finally:
        db.close()


def save_check(website_id: int, result: dict):
    db = SessionLocal()

    try:
        check = Check(
            website_id=website_id,
            status_code=result["status_code"],
            response_time=result["response_time"],
            is_successful=result["is_successful"],
            error=result["error"],
            checked_at=result["checked_at"]
        )

        db.add(check)
        db.commit()

    finally:
        db.close()
