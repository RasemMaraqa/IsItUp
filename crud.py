from database import SessionLocal
from models import Website, Check
from sqlalchemy import func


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


def get_websites():
    db = SessionLocal()

    try:
        websites = db.query(Website).all()

        return websites
    finally:
        db.close()


def get_check_history(website_id: int, limit: int = 15):
    db = SessionLocal()

    try:
        checks = (
            db.query(Check).filter(Check.website_id == website_id)
            .order_by(Check.checked_at.desc())
            .limit(limit)
            .all()
        )

        return checks

    finally:
        db.close()


def get_website_status(website_id: int):
    db = SessionLocal()
    try:
        checks = db.query(Check).filter(
            Check.website_id == website_id
        )

        total = checks.count()

        success = checks.filter(
            Check.is_successful == True
            ).count()

        failed = total - success

        average_response_time = db.query(
            func.avg(Check.response_time)
        ).filter(
            Check.website_id == website_id
        ).scalar()

        uptime = (success/total) * 100 if total > 0 else None

        return {
            "website_id": website_id,
            "total_checks": total,
            "successful_checks": success,
            "failed_checks": failed,
            "uptime": uptime,
            "average_response_time": average_response_time
        }

    finally:
        db.close()


def get_website(website_id: int):
    db = SessionLocal()
    try:
        return db.query(Website).filter(
            Website.id == website_id
        ).first()

    finally:
        db.close()
