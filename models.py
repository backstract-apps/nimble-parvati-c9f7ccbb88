from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Customers(Base):
    __tablename__ = 'customers'
    id = Column(Integer, primary_key=True, autoincrement=True )
    external_crm_id = Column(String, primary_key=False )
    name = Column(String, primary_key=False )
    risk_profile_score = Column(Float, primary_key=False )
    account_status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class S3SourceConfigs(Base):
    __tablename__ = 's3_source_configs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    bucket_name = Column(String, primary_key=False )
    s3_path_prefix = Column(String, primary_key=False )
    ingestion_frequency = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class ProductCatalogs(Base):
    __tablename__ = 'product_catalogs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    product_name = Column(String, primary_key=False )
    category = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    target_profile_rules = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Documents(Base):
    __tablename__ = 'documents'
    id = Column(Integer, primary_key=True, autoincrement=True )
    customer_id = Column(Integer, primary_key=False )
    s3_config_id = Column(Integer, primary_key=False )
    file_path = Column(String, primary_key=False )
    processing_status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class UpsellOpportunities(Base):
    __tablename__ = 'upsell_opportunities'
    id = Column(Integer, primary_key=True, autoincrement=True )
    customer_id = Column(Integer, primary_key=False )
    document_id = Column(Integer, primary_key=False )
    product_id = Column(Integer, primary_key=False )
    talking_points = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


