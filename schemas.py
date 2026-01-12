from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Courses(BaseModel):
    course_name: Optional[str]=None
    description: Optional[str]=None
    duration: Optional[str]=None


class ReadCourses(BaseModel):
    course_name: Optional[str]=None
    description: Optional[str]=None
    duration: Optional[str]=None
    class Config:
        from_attributes = True


class Enrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None


class ReadEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class MaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[int]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[int]=None
    style: Optional[str]=None
    message: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[int]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[int]=None
    style: Optional[str]=None
    message: Optional[str]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None


class ReadStudents(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    class Config:
        from_attributes = True




class PutStudentsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None

    @field_validator('email')
    def validate_email(cls, value: Optional[str]):
        if value is None:
            if True:
                return value
            else:
                raise ValueError("Field 'email' cannot be None")
        # Ensure re is imported in the generated file
        pattern = r'''^[a-zA-Z0-9._+-]+@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*\.[a-zA-Z]{2,}$'''
        if isinstance(value, str) and not re.match(pattern, value):
            # Use repr() for the regex pattern in the error for clarity
            raise ValueError(f"Field 'email' does not match regex pattern")
        return value
    phone: Optional[str]=None

    @field_validator('phone')
    def validate_phone(cls, value: Optional[str]):
        if value is None:
            if True:
                return value
            else:
                raise ValueError("Field 'phone' cannot be None")
        # Ensure re is imported in the generated file
        pattern = r'''^\+?[\d\s\-\(\)\.]{7,20}$'''
        if isinstance(value, str) and not re.match(pattern, value):
            # Use repr() for the regex pattern in the error for clarity
            raise ValueError(f"Field 'phone' does not match regex pattern")
        return value

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetStudentsIdQueryParams(BaseModel):
    """Query parameter validation for get_students_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStudentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_students_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
