# app/utils/validators.py
from app.core.database import db
from fastapi import HTTPException


def validate_email_uniqueness(email: str, exclude_user_id: str = None) -> bool:
    """
    Validate that an email is unique in the database
    
    Args:
        email: Email address to validate
        exclude_user_id: User ID to exclude from check (for updates)
    
    Returns:
        True if email is unique
    
    Raises:
        HTTPException: If email already exists
    """
    query = {"email": email}
    
    if exclude_user_id:
        from bson import ObjectId
        query["_id"] = {"$ne": ObjectId(exclude_user_id)}
    
    existing_user = db.users.find_one(query)
    
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail=f"Email '{email}' is already registered"
        )
    
    return True

