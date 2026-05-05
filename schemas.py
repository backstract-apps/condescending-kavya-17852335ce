from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Table(BaseModel):
    email: Optional[str]=None


class ReadTable(BaseModel):
    email: Optional[str]=None
    class Config:
        from_attributes = True


class TasksTest(BaseModel):
    user_id: int
    title: str
    description: Optional[str]=None
    status: str
    priority: str
    created_at: Optional[str]=None
    updated_at: Optional[str]=None


class ReadTasksTest(BaseModel):
    user_id: int
    title: str
    description: Optional[str]=None
    status: str
    priority: str
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at: Optional[str]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at: Optional[str]=None
    class Config:
        from_attributes = True




class PostTasks(BaseModel):
    id: int = Field(...)
    user_id: int = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    status: str = Field(..., max_length=20)
    priority: str = Field(..., max_length=10)
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: int = Field(...)
    user_id: int = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    status: str = Field(..., max_length=20)
    priority: str = Field(..., max_length=10)
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    id: int = Field(...)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
