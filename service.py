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


async def get_customers(db: Session):

    query = db.query(models.Customers)

    customers_all = query.all()
    customers_all = (
        [new_data.to_dict() for new_data in customers_all]
        if customers_all
        else customers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_all": customers_all},
    }
    return res


async def get_product_catalogs(db: Session):

    query = db.query(models.ProductCatalogs)

    product_catalogs_all = query.all()
    product_catalogs_all = (
        [new_data.to_dict() for new_data in product_catalogs_all]
        if product_catalogs_all
        else product_catalogs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_catalogs_all": product_catalogs_all},
    }
    return res


async def get_documents(db: Session):

    query = db.query(models.Documents)

    documents_all = query.all()
    documents_all = (
        [new_data.to_dict() for new_data in documents_all]
        if documents_all
        else documents_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_all": documents_all},
    }
    return res


async def get_s3_source_configs(db: Session):

    query = db.query(models.S3SourceConfigs)

    s3_source_configs_all = query.all()
    s3_source_configs_all = (
        [new_data.to_dict() for new_data in s3_source_configs_all]
        if s3_source_configs_all
        else s3_source_configs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"s3_source_configs_all": s3_source_configs_all},
    }
    return res


async def get_upsell_opportunities(db: Session):

    query = db.query(models.UpsellOpportunities)

    upsell_opportunities_all = query.all()
    upsell_opportunities_all = (
        [new_data.to_dict() for new_data in upsell_opportunities_all]
        if upsell_opportunities_all
        else upsell_opportunities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"upsell_opportunities_all": upsell_opportunities_all},
    }
    return res


async def get_s3_source_configs_id(db: Session, id: int):

    query = db.query(models.S3SourceConfigs)
    query = query.filter(and_(models.S3SourceConfigs.id == id))

    s3_source_configs_one = query.first()

    s3_source_configs_one = (
        (
            s3_source_configs_one.to_dict()
            if hasattr(s3_source_configs_one, "to_dict")
            else vars(s3_source_configs_one)
        )
        if s3_source_configs_one
        else s3_source_configs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"s3_source_configs_one": s3_source_configs_one},
    }
    return res


async def get_documents_id(db: Session, id: int):

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))

    documents_one = query.first()

    documents_one = (
        (
            documents_one.to_dict()
            if hasattr(documents_one, "to_dict")
            else vars(documents_one)
        )
        if documents_one
        else documents_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_one": documents_one},
    }
    return res


async def get_upsell_opportunities_id(db: Session, id: int):

    query = db.query(models.UpsellOpportunities)
    query = query.filter(and_(models.UpsellOpportunities.id == id))

    upsell_opportunities_one = query.first()

    upsell_opportunities_one = (
        (
            upsell_opportunities_one.to_dict()
            if hasattr(upsell_opportunities_one, "to_dict")
            else vars(upsell_opportunities_one)
        )
        if upsell_opportunities_one
        else upsell_opportunities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"upsell_opportunities_one": upsell_opportunities_one},
    }
    return res


async def get_product_catalogs_id(db: Session, id: int):

    query = db.query(models.ProductCatalogs)
    query = query.filter(and_(models.ProductCatalogs.id == id))

    product_catalogs_one = query.first()

    product_catalogs_one = (
        (
            product_catalogs_one.to_dict()
            if hasattr(product_catalogs_one, "to_dict")
            else vars(product_catalogs_one)
        )
        if product_catalogs_one
        else product_catalogs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_catalogs_one": product_catalogs_one},
    }
    return res


async def get_customers_id(db: Session, id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))

    customers_one = query.first()

    customers_one = (
        (
            customers_one.to_dict()
            if hasattr(customers_one, "to_dict")
            else vars(customers_one)
        )
        if customers_one
        else customers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_one": customers_one},
    }
    return res


async def post_upsell_opportunities(
    db: Session, raw_data: schemas.PostUpsellOpportunities
):
    customer_id: int = raw_data.customer_id
    document_id: int = raw_data.document_id
    product_id: int = raw_data.product_id
    talking_points: str = raw_data.talking_points
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "product_id": product_id,
        "customer_id": customer_id,
        "document_id": document_id,
        "created_at_dt": created_at_dt,
        "talking_points": talking_points,
    }
    new_upsell_opportunities = models.UpsellOpportunities(**record_to_be_added)
    db.add(new_upsell_opportunities)
    db.commit()
    # db.refresh(new_upsell_opportunities)
    upsell_opportunities_inserted_record = new_upsell_opportunities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "upsell_opportunities_inserted_record": upsell_opportunities_inserted_record
        },
    }
    return res


async def post_s3_source_configs(db: Session, raw_data: schemas.PostS3SourceConfigs):
    bucket_name: str = raw_data.bucket_name
    s3_path_prefix: str = raw_data.s3_path_prefix
    ingestion_frequency: str = raw_data.ingestion_frequency
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "bucket_name": bucket_name,
        "created_at_dt": created_at_dt,
        "s3_path_prefix": s3_path_prefix,
        "ingestion_frequency": ingestion_frequency,
    }
    new_s3_source_configs = models.S3SourceConfigs(**record_to_be_added)
    db.add(new_s3_source_configs)
    db.commit()
    # db.refresh(new_s3_source_configs)
    s3_source_configs_inserted_record = new_s3_source_configs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "s3_source_configs_inserted_record": s3_source_configs_inserted_record
        },
    }
    return res


async def post_customers(db: Session, raw_data: schemas.PostCustomers):
    external_crm_id: str = raw_data.external_crm_id
    name: str = raw_data.name
    risk_profile_score: float = raw_data.risk_profile_score
    account_status: str = raw_data.account_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "created_at_dt": created_at_dt,
        "account_status": account_status,
        "external_crm_id": external_crm_id,
        "risk_profile_score": risk_profile_score,
    }
    new_customers = models.Customers(**record_to_be_added)
    db.add(new_customers)
    db.commit()
    # db.refresh(new_customers)
    customers_inserted_record = new_customers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_inserted_record": customers_inserted_record},
    }
    return res


async def post_documents(db: Session, raw_data: schemas.PostDocuments):
    customer_id: int = raw_data.customer_id
    s3_config_id: int = raw_data.s3_config_id
    file_path: str = raw_data.file_path
    processing_status: str = raw_data.processing_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "file_path": file_path,
        "customer_id": customer_id,
        "s3_config_id": s3_config_id,
        "created_at_dt": created_at_dt,
        "processing_status": processing_status,
    }
    new_documents = models.Documents(**record_to_be_added)
    db.add(new_documents)
    db.commit()
    # db.refresh(new_documents)
    documents_inserted_record = new_documents.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_inserted_record": documents_inserted_record},
    }
    return res


async def post_product_catalogs(db: Session, raw_data: schemas.PostProductCatalogs):
    product_name: str = raw_data.product_name
    category: str = raw_data.category
    is_active: int = raw_data.is_active
    target_profile_rules: str = raw_data.target_profile_rules
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "category": category,
        "is_active": is_active,
        "product_name": product_name,
        "created_at_dt": created_at_dt,
        "target_profile_rules": target_profile_rules,
    }
    new_product_catalogs = models.ProductCatalogs(**record_to_be_added)
    db.add(new_product_catalogs)
    db.commit()
    # db.refresh(new_product_catalogs)
    product_catalogs_inserted_record = new_product_catalogs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_catalogs_inserted_record": product_catalogs_inserted_record},
    }
    return res


async def put_upsell_opportunities_id(
    db: Session, raw_data: schemas.PutUpsellOpportunitiesId
):
    id: int = raw_data.id
    customer_id: int = raw_data.customer_id
    document_id: int = raw_data.document_id
    product_id: int = raw_data.product_id
    talking_points: str = raw_data.talking_points
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.UpsellOpportunities)
    query = query.filter(and_(models.UpsellOpportunities.id == id))
    upsell_opportunities_edited_record = query.first()

    if upsell_opportunities_edited_record:
        for key, value in {
            "id": id,
            "product_id": product_id,
            "customer_id": customer_id,
            "document_id": document_id,
            "created_at_dt": created_at_dt,
            "talking_points": talking_points,
        }.items():
            setattr(upsell_opportunities_edited_record, key, value)

        db.commit()

        # db.refresh(upsell_opportunities_edited_record)

        upsell_opportunities_edited_record = (
            upsell_opportunities_edited_record.to_dict()
            if hasattr(upsell_opportunities_edited_record, "to_dict")
            else vars(upsell_opportunities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "upsell_opportunities_edited_record": upsell_opportunities_edited_record
        },
    }
    return res


async def put_customers_id(db: Session, raw_data: schemas.PutCustomersId):
    id: int = raw_data.id
    external_crm_id: str = raw_data.external_crm_id
    name: str = raw_data.name
    risk_profile_score: float = raw_data.risk_profile_score
    account_status: str = raw_data.account_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))
    customers_edited_record = query.first()

    if customers_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at_dt": created_at_dt,
            "account_status": account_status,
            "external_crm_id": external_crm_id,
            "risk_profile_score": risk_profile_score,
        }.items():
            setattr(customers_edited_record, key, value)

        db.commit()

        # db.refresh(customers_edited_record)

        customers_edited_record = (
            customers_edited_record.to_dict()
            if hasattr(customers_edited_record, "to_dict")
            else vars(customers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_edited_record": customers_edited_record},
    }
    return res


async def put_s3_source_configs_id(db: Session, raw_data: schemas.PutS3SourceConfigsId):
    id: int = raw_data.id
    bucket_name: str = raw_data.bucket_name
    s3_path_prefix: str = raw_data.s3_path_prefix
    ingestion_frequency: str = raw_data.ingestion_frequency
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.S3SourceConfigs)
    query = query.filter(and_(models.S3SourceConfigs.id == id))
    s3_source_configs_edited_record = query.first()

    if s3_source_configs_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "bucket_name": bucket_name,
            "created_at_dt": created_at_dt,
            "s3_path_prefix": s3_path_prefix,
            "ingestion_frequency": ingestion_frequency,
        }.items():
            setattr(s3_source_configs_edited_record, key, value)

        db.commit()

        # db.refresh(s3_source_configs_edited_record)

        s3_source_configs_edited_record = (
            s3_source_configs_edited_record.to_dict()
            if hasattr(s3_source_configs_edited_record, "to_dict")
            else vars(s3_source_configs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"s3_source_configs_edited_record": s3_source_configs_edited_record},
    }
    return res


async def put_documents_id(db: Session, raw_data: schemas.PutDocumentsId):
    id: int = raw_data.id
    customer_id: int = raw_data.customer_id
    s3_config_id: int = raw_data.s3_config_id
    file_path: str = raw_data.file_path
    processing_status: str = raw_data.processing_status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))
    documents_edited_record = query.first()

    if documents_edited_record:
        for key, value in {
            "id": id,
            "file_path": file_path,
            "customer_id": customer_id,
            "s3_config_id": s3_config_id,
            "created_at_dt": created_at_dt,
            "processing_status": processing_status,
        }.items():
            setattr(documents_edited_record, key, value)

        db.commit()

        # db.refresh(documents_edited_record)

        documents_edited_record = (
            documents_edited_record.to_dict()
            if hasattr(documents_edited_record, "to_dict")
            else vars(documents_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_edited_record": documents_edited_record},
    }
    return res


async def put_product_catalogs_id(db: Session, raw_data: schemas.PutProductCatalogsId):
    id: int = raw_data.id
    product_name: str = raw_data.product_name
    category: str = raw_data.category
    is_active: int = raw_data.is_active
    target_profile_rules: str = raw_data.target_profile_rules
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ProductCatalogs)
    query = query.filter(and_(models.ProductCatalogs.id == id))
    product_catalogs_edited_record = query.first()

    if product_catalogs_edited_record:
        for key, value in {
            "id": id,
            "category": category,
            "is_active": is_active,
            "product_name": product_name,
            "created_at_dt": created_at_dt,
            "target_profile_rules": target_profile_rules,
        }.items():
            setattr(product_catalogs_edited_record, key, value)

        db.commit()

        # db.refresh(product_catalogs_edited_record)

        product_catalogs_edited_record = (
            product_catalogs_edited_record.to_dict()
            if hasattr(product_catalogs_edited_record, "to_dict")
            else vars(product_catalogs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_catalogs_edited_record": product_catalogs_edited_record},
    }
    return res


async def delete_customers_id(db: Session, id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customers_deleted = record_to_delete.to_dict()
    else:
        customers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_deleted": customers_deleted},
    }
    return res


async def delete_s3_source_configs_id(db: Session, id: int):

    query = db.query(models.S3SourceConfigs)
    query = query.filter(and_(models.S3SourceConfigs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        s3_source_configs_deleted = record_to_delete.to_dict()
    else:
        s3_source_configs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"s3_source_configs_deleted": s3_source_configs_deleted},
    }
    return res


async def delete_upsell_opportunities_id(db: Session, id: int):

    query = db.query(models.UpsellOpportunities)
    query = query.filter(and_(models.UpsellOpportunities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        upsell_opportunities_deleted = record_to_delete.to_dict()
    else:
        upsell_opportunities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"upsell_opportunities_deleted": upsell_opportunities_deleted},
    }
    return res


async def delete_documents_id(db: Session, id: int):

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        documents_deleted = record_to_delete.to_dict()
    else:
        documents_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_deleted": documents_deleted},
    }
    return res


async def delete_product_catalogs_id(db: Session, id: int):

    query = db.query(models.ProductCatalogs)
    query = query.filter(and_(models.ProductCatalogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        product_catalogs_deleted = record_to_delete.to_dict()
    else:
        product_catalogs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_catalogs_deleted": product_catalogs_deleted},
    }
    return res
