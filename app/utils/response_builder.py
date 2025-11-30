# app/utils/response_builder.py
from typing import Any, Dict, Optional


class ResponseBuilder:
    """Utility class for building consistent API responses"""
    
    @staticmethod
    def success(
        message: str = "Success",
        data: Any = None,
        status_code: int = 200,
        meta: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Build a successful response
        
        Args:
            message: Success message
            data: Response data
            status_code: HTTP status code
            meta: Additional metadata
        
        Returns:
            Formatted success response
        """
        response = {
            "success": True,
            "message": message,
            "status_code": status_code,
        }
        
        if data is not None:
            response["data"] = data
            
        if meta:
            response["meta"] = meta
            
        return response
    
    @staticmethod
    def error(
        message: str = "Error occurred",
        error: Optional[str] = None,
        status_code: int = 400,
        details: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Build an error response
        
        Args:
            message: Error message
            error: Error type or code
            status_code: HTTP status code
            details: Additional error details
        
        Returns:
            Formatted error response
        """
        response = {
            "success": False,
            "message": message,
            "status_code": status_code,
        }
        
        if error:
            response["error"] = error
            
        if details:
            response["details"] = details
            
        return response
    
    @staticmethod
    def paginated(
        data: list,
        page: int = 1,
        page_size: int = 10,
        total_count: int = 0,
        message: str = "Success"
    ) -> Dict[str, Any]:
        """
        Build a paginated response
        
        Args:
            data: List of items
            page: Current page number
            page_size: Number of items per page
            total_count: Total number of items
            message: Success message
        
        Returns:
            Formatted paginated response
        """
        total_pages = (total_count + page_size - 1) // page_size
        
        return {
            "success": True,
            "message": message,
            "status_code": 200,
            "data": data,
            "meta": {
                "pagination": {
                    "page": page,
                    "page_size": page_size,
                    "total_count": total_count,
                    "total_pages": total_pages,
                    "has_next": page < total_pages,
                    "has_prev": page > 1
                }
            }
        }

