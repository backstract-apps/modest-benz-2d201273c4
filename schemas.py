from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Coupons(BaseModel):
    code: Optional[str]=None
    description: Optional[str]=None
    discount_type: Optional[str]=None
    discount_value: Optional[str]=None
    max_usage: Optional[str]=None
    used_count: Optional[str]=None
    start_date: Optional[str]=None
    expiry_date: Optional[str]=None
    is_active: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None


class ReadCoupons(BaseModel):
    code: Optional[str]=None
    description: Optional[str]=None
    discount_type: Optional[str]=None
    discount_value: Optional[str]=None
    max_usage: Optional[str]=None
    used_count: Optional[str]=None
    start_date: Optional[str]=None
    expiry_date: Optional[str]=None
    is_active: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class MaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    query_params: Optional[str]=None
    style: Optional[str]=None
    message: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    query_params: Optional[str]=None
    style: Optional[str]=None
    message: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingRecords(BaseModel):
    vehicle_id: Optional[Union[int, float]]=None
    slot_id: Optional[Union[int, float]]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    total_duration: Optional[str]=None
    charges: Optional[str]=None
    payment_status: Optional[str]=None
    created_at: Optional[str]=None


class ReadParkingRecords(BaseModel):
    vehicle_id: Optional[Union[int, float]]=None
    slot_id: Optional[Union[int, float]]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    total_duration: Optional[str]=None
    charges: Optional[str]=None
    payment_status: Optional[str]=None
    created_at: Optional[str]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    vehicle_number: Optional[str]=None
    vehicle_type: Optional[str]=None
    owner_name: Optional[str]=None
    contact_number: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None


class ReadVehicles(BaseModel):
    vehicle_number: Optional[str]=None
    vehicle_type: Optional[str]=None
    owner_name: Optional[str]=None
    contact_number: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingSlots(BaseModel):
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    is_occupied: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None


class ReadParkingSlots(BaseModel):
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    is_occupied: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    record_id: Optional[Union[int, float]]=None
    payment_mode: Optional[str]=None
    amount: Optional[str]=None
    payment_status: Optional[str]=None
    transaction_date: Optional[str]=None


class ReadPayments(BaseModel):
    record_id: Optional[Union[int, float]]=None
    payment_mode: Optional[str]=None
    amount: Optional[str]=None
    payment_status: Optional[str]=None
    transaction_date: Optional[str]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    payment_id: Optional[Union[int, float]]=None
    coupon_id: Optional[Union[int, float]]=None
    original_amount: Optional[str]=None
    discount_amount: Optional[str]=None
    final_amount: Optional[str]=None
    transaction_time: Optional[str]=None


class ReadTransactions(BaseModel):
    payment_id: Optional[Union[int, float]]=None
    coupon_id: Optional[Union[int, float]]=None
    original_amount: Optional[str]=None
    discount_amount: Optional[str]=None
    final_amount: Optional[str]=None
    transaction_time: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[str]=None
    last_login: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[str]=None
    last_login: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    class Config:
        from_attributes = True




class PutTransactionsId(BaseModel):
    id: Any = Field(...)
    payment_id: Optional[Any]=None
    coupon_id: Optional[Any]=None
    original_amount: Optional[str]=None
    discount_amount: Optional[str]=None
    final_amount: Optional[str]=None
    transaction_time: Optional[str]=None

    class Config:
        from_attributes = True



class PostVehicles(BaseModel):
    vehicle_number: Optional[str]=None
    vehicle_type: Optional[str]=None
    owner_name: Optional[str]=None
    contact_number: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutVehiclesId(BaseModel):
    id: Any = Field(...)
    vehicle_number: Optional[str]=None
    vehicle_type: Optional[str]=None
    owner_name: Optional[str]=None
    contact_number: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingRecords(BaseModel):
    vehicle_id: Optional[Any]=None
    slot_id: Optional[Any]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    total_duration: Optional[str]=None
    charges: Optional[str]=None
    payment_status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    payment_id: Optional[Any]=None
    coupon_id: Optional[Any]=None
    original_amount: Optional[str]=None
    discount_amount: Optional[str]=None
    final_amount: Optional[str]=None
    transaction_time: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[str]=None
    last_login: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Any = Field(...)
    name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[str]=None
    last_login: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSlots(BaseModel):
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    is_occupied: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSlotsId(BaseModel):
    id: Any = Field(...)
    slot_number: Optional[str]=None
    slot_type: Optional[str]=None
    is_occupied: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCoupons(BaseModel):
    code: Optional[str]=None
    description: Optional[str]=None
    discount_type: Optional[str]=None
    discount_value: Optional[str]=None
    max_usage: Optional[str]=None
    used_count: Optional[str]=None
    start_date: Optional[str]=None
    expiry_date: Optional[str]=None
    is_active: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCouponsId(BaseModel):
    id: Any = Field(...)
    code: Optional[str]=None
    description: Optional[str]=None
    discount_type: Optional[str]=None
    discount_value: Optional[str]=None
    max_usage: Optional[str]=None
    used_count: Optional[str]=None
    start_date: Optional[str]=None
    expiry_date: Optional[str]=None
    is_active: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    record_id: Optional[Any]=None
    payment_mode: Optional[str]=None
    amount: Optional[str]=None
    payment_status: Optional[str]=None
    transaction_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: Any = Field(...)
    record_id: Optional[Any]=None
    payment_mode: Optional[str]=None
    amount: Optional[str]=None
    payment_status: Optional[str]=None
    transaction_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingRecordsId(BaseModel):
    id: Any = Field(...)
    vehicle_id: Optional[Any]=None
    slot_id: Optional[Any]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    total_duration: Optional[str]=None
    charges: Optional[str]=None
    payment_status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for get_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingRecordsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_records_id"""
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


class GetParkingSlotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_slots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingSlotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_slots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for delete_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCouponsIdQueryParams(BaseModel):
    """Query parameter validation for delete_coupons_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingRecordsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCouponsIdQueryParams(BaseModel):
    """Query parameter validation for get_coupons_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
