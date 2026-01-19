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




class Coupons(Base):
    __tablename__ = 'coupons'
    id = Column(Integer, primary_key=True, autoincrement=True )
    code = Column(String, primary_key=False, autoincrement=True )
    description = Column(String, primary_key=False, autoincrement=True )
    discount_type = Column(String, primary_key=False, autoincrement=True )
    discount_value = Column(String, primary_key=False, autoincrement=True )
    max_usage = Column(String, primary_key=False, autoincrement=True )
    used_count = Column(String, primary_key=False, autoincrement=True )
    start_date = Column(String, primary_key=False, autoincrement=True )
    expiry_date = Column(String, primary_key=False, autoincrement=True )
    is_active = Column(String, primary_key=False, autoincrement=True )
    created_at = Column(String, primary_key=False, autoincrement=True )
    updated_at = Column(String, primary_key=False, autoincrement=True )


class MaysonRequestLogger(Base):
    __tablename__ = 'mayson_request_logger'
    id = Column(Integer, primary_key=True, autoincrement=True )
    ts_utc = Column(DateTime, primary_key=False, autoincrement=True )
    method = Column(Text, primary_key=False, autoincrement=True )
    path = Column(Text, primary_key=False, autoincrement=True )
    status_code = Column(Integer, primary_key=False )
    duration_ms = Column(Float, primary_key=False, autoincrement=True )
    client_ip = Column(Text, primary_key=False, autoincrement=True )
    user_agent = Column(Text, primary_key=False, autoincrement=True )
    content_length = Column(Integer, primary_key=False )
    query_params = Column(Text, primary_key=False, autoincrement=True )
    style = Column(Text, primary_key=False, autoincrement=True )
    message = Column(Text, primary_key=False, autoincrement=True )


class ParkingRecords(Base):
    __tablename__ = 'parking_records'
    id = Column(Integer, primary_key=True, autoincrement=True )
    vehicle_id = Column(Integer, primary_key=False )
    slot_id = Column(Integer, primary_key=False )
    entry_time = Column(String, primary_key=False, autoincrement=True )
    exit_time = Column(String, primary_key=False, autoincrement=True )
    total_duration = Column(String, primary_key=False, autoincrement=True )
    charges = Column(String, primary_key=False, autoincrement=True )
    payment_status = Column(String, primary_key=False, autoincrement=True )
    created_at = Column(String, primary_key=False, autoincrement=True )


class Vehicles(Base):
    __tablename__ = 'vehicles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    vehicle_number = Column(String, primary_key=False, autoincrement=True )
    vehicle_type = Column(String, primary_key=False, autoincrement=True )
    owner_name = Column(String, primary_key=False, autoincrement=True )
    contact_number = Column(String, primary_key=False, autoincrement=True )
    created_at = Column(String, primary_key=False, autoincrement=True )
    updated_at = Column(String, primary_key=False, autoincrement=True )


class ParkingSlots(Base):
    __tablename__ = 'parking_slots'
    id = Column(Integer, primary_key=True, autoincrement=True )
    slot_number = Column(String, primary_key=False, autoincrement=True )
    slot_type = Column(String, primary_key=False, autoincrement=True )
    is_occupied = Column(String, primary_key=False, autoincrement=True )
    created_at = Column(String, primary_key=False, autoincrement=True )
    updated_at = Column(String, primary_key=False, autoincrement=True )


class Payments(Base):
    __tablename__ = 'payments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    record_id = Column(Integer, primary_key=False )
    payment_mode = Column(String, primary_key=False, autoincrement=True )
    amount = Column(String, primary_key=False, autoincrement=True )
    payment_status = Column(String, primary_key=False, autoincrement=True )
    transaction_date = Column(String, primary_key=False, autoincrement=True )


class Transactions(Base):
    __tablename__ = 'transactions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    payment_id = Column(Integer, primary_key=False )
    coupon_id = Column(Integer, primary_key=False )
    original_amount = Column(String, primary_key=False, autoincrement=True )
    discount_amount = Column(String, primary_key=False, autoincrement=True )
    final_amount = Column(String, primary_key=False, autoincrement=True )
    transaction_time = Column(String, primary_key=False, autoincrement=True )


class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False, autoincrement=True )
    email = Column(String, primary_key=False, autoincrement=True )
    password_hash = Column(String, primary_key=False, autoincrement=True )
    role = Column(String, primary_key=False, autoincrement=True )
    is_active = Column(String, primary_key=False, autoincrement=True )
    last_login = Column(String, primary_key=False, autoincrement=True )
    created_at = Column(String, primary_key=False, autoincrement=True )
    updated_at = Column(String, primary_key=False, autoincrement=True )


