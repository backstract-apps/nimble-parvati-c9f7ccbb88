from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Customers(BaseModel):
    external_crm_id: Optional[str]=None
    name: Optional[str]=None
    risk_profile_score: Optional[float]=None
    account_status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCustomers(BaseModel):
    external_crm_id: Optional[str]=None
    name: Optional[str]=None
    risk_profile_score: Optional[float]=None
    account_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class S3SourceConfigs(BaseModel):
    bucket_name: Optional[str]=None
    s3_path_prefix: Optional[str]=None
    ingestion_frequency: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadS3SourceConfigs(BaseModel):
    bucket_name: Optional[str]=None
    s3_path_prefix: Optional[str]=None
    ingestion_frequency: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProductCatalogs(BaseModel):
    product_name: Optional[str]=None
    category: Optional[str]=None
    is_active: Optional[int]=None
    target_profile_rules: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProductCatalogs(BaseModel):
    product_name: Optional[str]=None
    category: Optional[str]=None
    is_active: Optional[int]=None
    target_profile_rules: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Documents(BaseModel):
    customer_id: Optional[int]=None
    s3_config_id: Optional[int]=None
    file_path: Optional[str]=None
    processing_status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadDocuments(BaseModel):
    customer_id: Optional[int]=None
    s3_config_id: Optional[int]=None
    file_path: Optional[str]=None
    processing_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UpsellOpportunities(BaseModel):
    customer_id: Optional[int]=None
    document_id: Optional[int]=None
    product_id: Optional[int]=None
    talking_points: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUpsellOpportunities(BaseModel):
    customer_id: Optional[int]=None
    document_id: Optional[int]=None
    product_id: Optional[int]=None
    talking_points: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUpsellOpportunities(BaseModel):
    customer_id: Optional[int]=None
    document_id: Optional[int]=None
    product_id: Optional[int]=None
    talking_points: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostS3SourceConfigs(BaseModel):
    bucket_name: Optional[str]=None
    s3_path_prefix: Optional[str]=None
    ingestion_frequency: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCustomers(BaseModel):
    external_crm_id: Optional[str]=None
    name: Optional[str]=None
    risk_profile_score: Optional[Any]=None
    account_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDocuments(BaseModel):
    customer_id: Optional[int]=None
    s3_config_id: Optional[int]=None
    file_path: Optional[str]=None
    processing_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProductCatalogs(BaseModel):
    product_name: Optional[str]=None
    category: Optional[str]=None
    is_active: Optional[int]=None
    target_profile_rules: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUpsellOpportunitiesId(BaseModel):
    id: int = Field(...)
    customer_id: Optional[int]=None
    document_id: Optional[int]=None
    product_id: Optional[int]=None
    talking_points: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCustomersId(BaseModel):
    id: int = Field(...)
    external_crm_id: Optional[str]=None
    name: Optional[str]=None
    risk_profile_score: Optional[Any]=None
    account_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutS3SourceConfigsId(BaseModel):
    id: int = Field(...)
    bucket_name: Optional[str]=None
    s3_path_prefix: Optional[str]=None
    ingestion_frequency: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDocumentsId(BaseModel):
    id: int = Field(...)
    customer_id: Optional[int]=None
    s3_config_id: Optional[int]=None
    file_path: Optional[str]=None
    processing_status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductCatalogsId(BaseModel):
    id: int = Field(...)
    product_name: Optional[str]=None
    category: Optional[str]=None
    is_active: Optional[int]=None
    target_profile_rules: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetS3SourceConfigsIdQueryParams(BaseModel):
    """Query parameter validation for get_s3_source_configs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for get_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUpsellOpportunitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_upsell_opportunities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductCatalogsIdQueryParams(BaseModel):
    """Query parameter validation for get_product_catalogs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCustomersIdQueryParams(BaseModel):
    """Query parameter validation for get_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCustomersIdQueryParams(BaseModel):
    """Query parameter validation for delete_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteS3SourceConfigsIdQueryParams(BaseModel):
    """Query parameter validation for delete_s3_source_configs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUpsellOpportunitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_upsell_opportunities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductCatalogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_product_catalogs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
