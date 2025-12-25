from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    subscription_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_admin: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    subscription_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_admin: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Subscriptions(BaseModel):
    plan_name: Optional[str]=None
    price_monthly_cents: Optional[int]=None
    stripe_product_id: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSubscriptions(BaseModel):
    plan_name: Optional[str]=None
    price_monthly_cents: Optional[int]=None
    stripe_product_id: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Templates(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    preview_image_url: Optional[str]=None
    is_premium: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadTemplates(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    preview_image_url: Optional[str]=None
    is_premium: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class WebsiteProjects(BaseModel):
    user_id: Optional[int]=None
    template_id: Optional[int]=None
    name: Optional[str]=None
    site_data_json: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadWebsiteProjects(BaseModel):
    user_id: Optional[int]=None
    template_id: Optional[int]=None
    name: Optional[str]=None
    site_data_json: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    subscription_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_admin: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubscriptions(BaseModel):
    plan_name: Optional[str]=None
    price_monthly_cents: Optional[int]=None
    stripe_product_id: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTemplates(BaseModel):
    name: Optional[str]=None
    category: Optional[str]=None
    preview_image_url: Optional[str]=None
    is_premium: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTemplatesId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    category: Optional[str]=None
    preview_image_url: Optional[str]=None
    is_premium: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWebsiteProjects(BaseModel):
    user_id: Optional[int]=None
    template_id: Optional[int]=None
    name: Optional[str]=None
    site_data_json: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWebsiteProjectsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    template_id: Optional[int]=None
    name: Optional[str]=None
    site_data_json: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubscriptionsId(BaseModel):
    id: int = Field(...)
    plan_name: Optional[str]=None
    price_monthly_cents: Optional[int]=None
    stripe_product_id: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    subscription_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_admin: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTemplatesIdQueryParams(BaseModel):
    """Query parameter validation for get_templates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWebsiteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_website_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTemplatesIdQueryParams(BaseModel):
    """Query parameter validation for delete_templates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWebsiteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_website_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for get_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
