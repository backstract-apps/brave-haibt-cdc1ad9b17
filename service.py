from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    subscription_id: int = raw_data.subscription_id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    is_admin: int = raw_data.is_admin
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "is_admin": is_admin,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
        "subscription_id": subscription_id,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_subscriptions(db: Session):

    query = db.query(models.Subscriptions)

    subscriptions_all = query.all()
    subscriptions_all = (
        [new_data.to_dict() for new_data in subscriptions_all]
        if subscriptions_all
        else subscriptions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_all": subscriptions_all},
    }
    return res


async def post_subscriptions(db: Session, raw_data: schemas.PostSubscriptions):
    plan_name: str = raw_data.plan_name
    price_monthly_cents: int = raw_data.price_monthly_cents
    stripe_product_id: str = raw_data.stripe_product_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "plan_name": plan_name,
        "created_at_dt": created_at_dt,
        "stripe_product_id": stripe_product_id,
        "price_monthly_cents": price_monthly_cents,
    }
    new_subscriptions = models.Subscriptions(**record_to_be_added)
    db.add(new_subscriptions)
    db.commit()
    # db.refresh(new_subscriptions)
    subscriptions_inserted_record = new_subscriptions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_inserted_record": subscriptions_inserted_record},
    }
    return res


async def get_templates_id(db: Session, id: int):

    query = db.query(models.Templates)
    query = query.filter(and_(models.Templates.id == id))

    templates_one = query.first()

    templates_one = (
        (
            templates_one.to_dict()
            if hasattr(templates_one, "to_dict")
            else vars(templates_one)
        )
        if templates_one
        else templates_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"templates_one": templates_one},
    }
    return res


async def post_templates(db: Session, raw_data: schemas.PostTemplates):
    name: str = raw_data.name
    category: str = raw_data.category
    preview_image_url: str = raw_data.preview_image_url
    is_premium: int = raw_data.is_premium
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "category": category,
        "is_premium": is_premium,
        "created_at_dt": created_at_dt,
        "preview_image_url": preview_image_url,
    }
    new_templates = models.Templates(**record_to_be_added)
    db.add(new_templates)
    db.commit()
    # db.refresh(new_templates)
    templates_inserted_record = new_templates.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"templates_inserted_record": templates_inserted_record},
    }
    return res


async def put_templates_id(db: Session, raw_data: schemas.PutTemplatesId):
    id: int = raw_data.id
    name: str = raw_data.name
    category: str = raw_data.category
    preview_image_url: str = raw_data.preview_image_url
    is_premium: int = raw_data.is_premium
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Templates)
    query = query.filter(and_(models.Templates.id == id))
    templates_edited_record = query.first()

    if templates_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "category": category,
            "is_premium": is_premium,
            "created_at_dt": created_at_dt,
            "preview_image_url": preview_image_url,
        }.items():
            setattr(templates_edited_record, key, value)

        db.commit()

        # db.refresh(templates_edited_record)

        templates_edited_record = (
            templates_edited_record.to_dict()
            if hasattr(templates_edited_record, "to_dict")
            else vars(templates_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"templates_edited_record": templates_edited_record},
    }
    return res


async def delete_subscriptions_id(db: Session, id: int):

    query = db.query(models.Subscriptions)
    query = query.filter(and_(models.Subscriptions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        subscriptions_deleted = record_to_delete.to_dict()
    else:
        subscriptions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_deleted": subscriptions_deleted},
    }
    return res


async def get_templates(db: Session):

    query = db.query(models.Templates)

    templates_all = query.all()
    templates_all = (
        [new_data.to_dict() for new_data in templates_all]
        if templates_all
        else templates_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"templates_all": templates_all},
    }
    return res


async def post_website_projects(db: Session, raw_data: schemas.PostWebsiteProjects):
    user_id: int = raw_data.user_id
    template_id: int = raw_data.template_id
    name: str = raw_data.name
    site_data_json: str = raw_data.site_data_json
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "status": status,
        "user_id": user_id,
        "template_id": template_id,
        "created_at_dt": created_at_dt,
        "site_data_json": site_data_json,
    }
    new_website_projects = models.WebsiteProjects(**record_to_be_added)
    db.add(new_website_projects)
    db.commit()
    # db.refresh(new_website_projects)
    website_projects_inserted_record = new_website_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"website_projects_inserted_record": website_projects_inserted_record},
    }
    return res


async def put_website_projects_id(db: Session, raw_data: schemas.PutWebsiteProjectsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    template_id: int = raw_data.template_id
    name: str = raw_data.name
    site_data_json: str = raw_data.site_data_json
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.WebsiteProjects)
    query = query.filter(and_(models.WebsiteProjects.id == id))
    website_projects_edited_record = query.first()

    if website_projects_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "status": status,
            "user_id": user_id,
            "template_id": template_id,
            "created_at_dt": created_at_dt,
            "site_data_json": site_data_json,
        }.items():
            setattr(website_projects_edited_record, key, value)

        db.commit()

        # db.refresh(website_projects_edited_record)

        website_projects_edited_record = (
            website_projects_edited_record.to_dict()
            if hasattr(website_projects_edited_record, "to_dict")
            else vars(website_projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"website_projects_edited_record": website_projects_edited_record},
    }
    return res


async def delete_website_projects_id(db: Session, id: int):

    query = db.query(models.WebsiteProjects)
    query = query.filter(and_(models.WebsiteProjects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        website_projects_deleted = record_to_delete.to_dict()
    else:
        website_projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"website_projects_deleted": website_projects_deleted},
    }
    return res


async def delete_templates_id(db: Session, id: int):

    query = db.query(models.Templates)
    query = query.filter(and_(models.Templates.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        templates_deleted = record_to_delete.to_dict()
    else:
        templates_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"templates_deleted": templates_deleted},
    }
    return res


async def get_website_projects(db: Session):

    query = db.query(models.WebsiteProjects)

    website_projects_all = query.all()
    website_projects_all = (
        [new_data.to_dict() for new_data in website_projects_all]
        if website_projects_all
        else website_projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"website_projects_all": website_projects_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_website_projects_id(db: Session, id: int):

    query = db.query(models.WebsiteProjects)
    query = query.filter(and_(models.WebsiteProjects.id == id))

    website_projects_one = query.first()

    website_projects_one = (
        (
            website_projects_one.to_dict()
            if hasattr(website_projects_one, "to_dict")
            else vars(website_projects_one)
        )
        if website_projects_one
        else website_projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"website_projects_one": website_projects_one},
    }
    return res


async def put_subscriptions_id(db: Session, raw_data: schemas.PutSubscriptionsId):
    id: int = raw_data.id
    plan_name: str = raw_data.plan_name
    price_monthly_cents: int = raw_data.price_monthly_cents
    stripe_product_id: str = raw_data.stripe_product_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Subscriptions)
    query = query.filter(and_(models.Subscriptions.id == id))
    subscriptions_edited_record = query.first()

    if subscriptions_edited_record:
        for key, value in {
            "id": id,
            "plan_name": plan_name,
            "created_at_dt": created_at_dt,
            "stripe_product_id": stripe_product_id,
            "price_monthly_cents": price_monthly_cents,
        }.items():
            setattr(subscriptions_edited_record, key, value)

        db.commit()

        # db.refresh(subscriptions_edited_record)

        subscriptions_edited_record = (
            subscriptions_edited_record.to_dict()
            if hasattr(subscriptions_edited_record, "to_dict")
            else vars(subscriptions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_edited_record": subscriptions_edited_record},
    }
    return res


async def get_subscriptions_id(db: Session, id: int):

    query = db.query(models.Subscriptions)
    query = query.filter(and_(models.Subscriptions.id == id))

    subscriptions_one = query.first()

    subscriptions_one = (
        (
            subscriptions_one.to_dict()
            if hasattr(subscriptions_one, "to_dict")
            else vars(subscriptions_one)
        )
        if subscriptions_one
        else subscriptions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscriptions_one": subscriptions_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    subscription_id: int = raw_data.subscription_id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    is_admin: int = raw_data.is_admin
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "is_admin": is_admin,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
            "subscription_id": subscription_id,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res
