from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    daily_calorie_goal: Optional[Union[int, float]]=None
    current_weight_kg: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    daily_calorie_goal: Optional[Union[int, float]]=None
    current_weight_kg: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Foods(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    fat_g: Optional[float]=None


class ReadFoods(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    fat_g: Optional[float]=None
    class Config:
        from_attributes = True


class MealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_id: Optional[Union[int, float]]=None
    quantity_g: Optional[float]=None
    consumed_at_dt: Optional[Any]=None


class ReadMealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_id: Optional[Union[int, float]]=None
    quantity_g: Optional[float]=None
    consumed_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostMealLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_id: Optional[Union[int, float]]=None
    quantity_g: Optional[Any]=None
    consumed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    food_id: Optional[Union[int, float]]=None
    quantity_g: Optional[Any]=None
    consumed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    daily_calorie_goal: Optional[Union[int, float]]=None
    current_weight_kg: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoods(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    fat_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFoodsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    fat_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    daily_calorie_goal: Optional[Union[int, float]]=None
    current_weight_kg: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodsIdQueryParams(BaseModel):
    """Query parameter validation for get_foods_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodsIdQueryParams(BaseModel):
    """Query parameter validation for delete_foods_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
