from app.models.user_model import User
from app.core.database import db
from app.utils.response_builder import ResponseBuilder
from app.utils.validators import validate_email_uniqueness
from bson import ObjectId
from fastapi import HTTPException


# Helper: convert Mongo _id to string
def serialize_user(user):
    """Convert MongoDB _id ObjectId to string"""
    if user and "_id" in user:
        user["_id"] = str(user["_id"])
    return user


def get_all_users():
    """Get all users from database"""
    try:
        users = list(db.users.find({}))
        serialized_users = [serialize_user(user) for user in users]
        
        return ResponseBuilder.success(
            message="Users retrieved successfully",
            data={"users": serialized_users}
        )
    except Exception as e:
        return ResponseBuilder.error(
            message="Failed to retrieve users",
            error=str(e),
            status_code=500
        )


def create_new_user(user: User):
    """Create a new user with email validation"""
    try:
        # Validate email uniqueness
        validate_email_uniqueness(user.email)
        
        # Convert Pydantic model to dict
        user_dict = user.dict()
        
        # Insert user into database
        result = db.users.insert_one(user_dict)
        
        # Fetch the created user
        created_user = db.users.find_one({"_id": result.inserted_id})
        
        return ResponseBuilder.success(
            message="User created successfully",
            data={"user": serialize_user(created_user)},
            status_code=201
        )
    except HTTPException:
        # Re-raise HTTP exceptions from validators
        raise
    except Exception as e:
        return ResponseBuilder.error(
            message="Failed to create user",
            error=str(e),
            status_code=500
        )


def update_existing_user(user_id: str, user: User):
    """Update an existing user with email validation"""
    try:
        # Check if user exists
        existing_user = db.users.find_one({"_id": ObjectId(user_id)})
        if not existing_user:
            raise HTTPException(status_code=404, detail="User not found")
        
        # Validate email uniqueness (exclude current user)
        validate_email_uniqueness(user.email, exclude_user_id=user_id)
        
        # Convert Pydantic model to dict and update
        update_data = user.dict()
        result = db.users.update_one(
            {"_id": ObjectId(user_id)}, 
            {"$set": update_data}
        )
        
        if result.modified_count == 0:
            return ResponseBuilder.error(
                message="No changes detected",
                status_code=200
            )
        
        # Fetch the updated user
        updated_user = db.users.find_one({"_id": ObjectId(user_id)})
        
        return ResponseBuilder.success(
            message="User updated successfully",
            data={"user": serialize_user(updated_user)}
        )
    except HTTPException:
        raise
    except Exception as e:
        return ResponseBuilder.error(
            message="Failed to update user",
            error=str(e),
            status_code=500
        )


def delete_existing_user(user_id: str):
    """Delete an existing user"""
    try:
        # Check if user exists
        existing_user = db.users.find_one({"_id": ObjectId(user_id)})
        if not existing_user:
            raise HTTPException(status_code=404, detail="User not found")
        
        # Delete user
        result = db.users.delete_one({"_id": ObjectId(user_id)})
        
        if result.deleted_count == 0:
            return ResponseBuilder.error(
                message="User could not be deleted",
                status_code=404
            )
        
        return ResponseBuilder.success(
            message="User deleted successfully",
            status_code=200
        )
    except HTTPException:
        raise
    except Exception as e:
        return ResponseBuilder.error(
            message="Failed to delete user",
            error=str(e),
            status_code=500
        )
