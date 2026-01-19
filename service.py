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
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                pass

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            pass

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                pass

        raise HTTPException(
            status_code=422,
            detail=f"Improper format in datetime: {date_string}. Expected YYYY-MM-DD or DD-MM-YYYY",
        )


async def get_vehicles(request: Request, db: Session):

    query = db.query(models.Vehicles)

    vehicles_all = query.all()
    vehicles_all = (
        [new_data.to_dict() for new_data in vehicles_all]
        if vehicles_all
        else vehicles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_all": vehicles_all},
    }
    return res


async def get_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    transactions_one = query.first()

    transactions_one = (
        (
            transactions_one.to_dict()
            if hasattr(transactions_one, "to_dict")
            else vars(transactions_one)
        )
        if transactions_one
        else transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_one": transactions_one},
    }
    return res


async def put_transactions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTransactionsId,
):
    id: Union[int, float] = raw_data.id
    payment_id: Union[int, float] = raw_data.payment_id
    coupon_id: Union[int, float] = raw_data.coupon_id
    original_amount: str = raw_data.original_amount
    discount_amount: str = raw_data.discount_amount
    final_amount: str = raw_data.final_amount
    transaction_time: str = convert_to_datetime(raw_data.transaction_time)

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))
    transactions_edited_record = query.first()

    if transactions_edited_record:
        for key, value in {
            "id": id,
            "coupon_id": coupon_id,
            "payment_id": payment_id,
            "final_amount": final_amount,
            "discount_amount": discount_amount,
            "original_amount": original_amount,
            "transaction_time": transaction_time,
        }.items():
            setattr(transactions_edited_record, key, value)

        db.commit()

        db.refresh(transactions_edited_record)

        transactions_edited_record = (
            transactions_edited_record.to_dict()
            if hasattr(transactions_edited_record, "to_dict")
            else vars(transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_edited_record": transactions_edited_record},
    }
    return res


async def get_transactions(request: Request, db: Session):

    query = db.query(models.Transactions)

    transactions_all = query.all()
    transactions_all = (
        [new_data.to_dict() for new_data in transactions_all]
        if transactions_all
        else transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_all": transactions_all},
    }
    return res


async def get_vehicles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    vehicles_one = query.first()

    vehicles_one = (
        (
            vehicles_one.to_dict()
            if hasattr(vehicles_one, "to_dict")
            else vars(vehicles_one)
        )
        if vehicles_one
        else vehicles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_one": vehicles_one},
    }
    return res


async def post_vehicles(
    request: Request,
    db: Session,
    raw_data: schemas.PostVehicles,
):
    vehicle_number: str = raw_data.vehicle_number
    vehicle_type: str = raw_data.vehicle_type
    owner_name: str = raw_data.owner_name
    contact_number: str = raw_data.contact_number
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "created_at": created_at,
        "owner_name": owner_name,
        "updated_at": updated_at,
        "vehicle_type": vehicle_type,
        "contact_number": contact_number,
        "vehicle_number": vehicle_number,
    }
    new_vehicles = models.Vehicles(**record_to_be_added)
    db.add(new_vehicles)
    db.commit()
    db.refresh(new_vehicles)
    vehicles_inserted_record = new_vehicles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_inserted_record": vehicles_inserted_record},
    }
    return res


async def put_vehicles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutVehiclesId,
):
    id: Union[int, float] = raw_data.id
    vehicle_number: str = raw_data.vehicle_number
    vehicle_type: str = raw_data.vehicle_type
    owner_name: str = raw_data.owner_name
    contact_number: str = raw_data.contact_number
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))
    vehicles_edited_record = query.first()

    if vehicles_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "owner_name": owner_name,
            "updated_at": updated_at,
            "vehicle_type": vehicle_type,
            "contact_number": contact_number,
            "vehicle_number": vehicle_number,
        }.items():
            setattr(vehicles_edited_record, key, value)

        db.commit()

        db.refresh(vehicles_edited_record)

        vehicles_edited_record = (
            vehicles_edited_record.to_dict()
            if hasattr(vehicles_edited_record, "to_dict")
            else vars(vehicles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_edited_record": vehicles_edited_record},
    }
    return res


async def delete_transactions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transactions_deleted = record_to_delete.to_dict()
    else:
        transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_deleted": transactions_deleted},
    }
    return res


async def get_payments(request: Request, db: Session):

    query = db.query(models.Payments)

    payments_all = query.all()
    payments_all = (
        [new_data.to_dict() for new_data in payments_all]
        if payments_all
        else payments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_all": payments_all},
    }
    return res


async def post_parking_records(
    request: Request,
    db: Session,
    raw_data: schemas.PostParkingRecords,
):
    vehicle_id: Union[int, float] = raw_data.vehicle_id
    slot_id: Union[int, float] = raw_data.slot_id
    entry_time: str = convert_to_datetime(raw_data.entry_time)
    exit_time: str = convert_to_datetime(raw_data.exit_time)
    total_duration: str = raw_data.total_duration
    charges: str = raw_data.charges
    payment_status: str = raw_data.payment_status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "charges": charges,
        "slot_id": slot_id,
        "exit_time": exit_time,
        "created_at": created_at,
        "entry_time": entry_time,
        "vehicle_id": vehicle_id,
        "payment_status": payment_status,
        "total_duration": total_duration,
    }
    new_parking_records = models.ParkingRecords(**record_to_be_added)
    db.add(new_parking_records)
    db.commit()
    db.refresh(new_parking_records)
    parking_records_inserted_record = new_parking_records.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_records_inserted_record": parking_records_inserted_record},
    }
    return res


async def post_transactions(
    request: Request,
    db: Session,
    raw_data: schemas.PostTransactions,
):
    payment_id: Union[int, float] = raw_data.payment_id
    coupon_id: Union[int, float] = raw_data.coupon_id
    original_amount: str = raw_data.original_amount
    discount_amount: str = raw_data.discount_amount
    final_amount: str = raw_data.final_amount
    transaction_time: str = convert_to_datetime(raw_data.transaction_time)

    record_to_be_added = {
        "coupon_id": coupon_id,
        "payment_id": payment_id,
        "final_amount": final_amount,
        "discount_amount": discount_amount,
        "original_amount": original_amount,
        "transaction_time": transaction_time,
    }
    new_transactions = models.Transactions(**record_to_be_added)
    db.add(new_transactions)
    db.commit()
    db.refresh(new_transactions)
    transactions_inserted_record = new_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_inserted_record": transactions_inserted_record},
    }
    return res


async def delete_parking_records_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ParkingRecords)
    query = query.filter(and_(models.ParkingRecords.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_records_deleted = record_to_delete.to_dict()
    else:
        parking_records_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_records_deleted": parking_records_deleted},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    name: str = raw_data.name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_active: str = raw_data.is_active
    last_login: str = raw_data.last_login
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "role": role,
        "email": email,
        "is_active": is_active,
        "created_at": created_at,
        "last_login": last_login,
        "updated_at": updated_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_active: str = raw_data.is_active
    last_login: str = raw_data.last_login
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "role": role,
            "email": email,
            "is_active": is_active,
            "created_at": created_at,
            "last_login": last_login,
            "updated_at": updated_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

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


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def get_parking_slots_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ParkingSlots)
    query = query.filter(and_(models.ParkingSlots.id == id))

    parking_slots_one = query.first()

    parking_slots_one = (
        (
            parking_slots_one.to_dict()
            if hasattr(parking_slots_one, "to_dict")
            else vars(parking_slots_one)
        )
        if parking_slots_one
        else parking_slots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_one": parking_slots_one},
    }
    return res


async def post_parking_slots(
    request: Request,
    db: Session,
    raw_data: schemas.PostParkingSlots,
):
    slot_number: str = raw_data.slot_number
    slot_type: str = raw_data.slot_type
    is_occupied: str = raw_data.is_occupied
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "slot_type": slot_type,
        "created_at": created_at,
        "updated_at": updated_at,
        "is_occupied": is_occupied,
        "slot_number": slot_number,
    }
    new_parking_slots = models.ParkingSlots(**record_to_be_added)
    db.add(new_parking_slots)
    db.commit()
    db.refresh(new_parking_slots)
    parking_slots_inserted_record = new_parking_slots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_inserted_record": parking_slots_inserted_record},
    }
    return res


async def put_parking_slots_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutParkingSlotsId,
):
    id: Union[int, float] = raw_data.id
    slot_number: str = raw_data.slot_number
    slot_type: str = raw_data.slot_type
    is_occupied: str = raw_data.is_occupied
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.ParkingSlots)
    query = query.filter(and_(models.ParkingSlots.id == id))
    parking_slots_edited_record = query.first()

    if parking_slots_edited_record:
        for key, value in {
            "id": id,
            "slot_type": slot_type,
            "created_at": created_at,
            "updated_at": updated_at,
            "is_occupied": is_occupied,
            "slot_number": slot_number,
        }.items():
            setattr(parking_slots_edited_record, key, value)

        db.commit()

        db.refresh(parking_slots_edited_record)

        parking_slots_edited_record = (
            parking_slots_edited_record.to_dict()
            if hasattr(parking_slots_edited_record, "to_dict")
            else vars(parking_slots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_edited_record": parking_slots_edited_record},
    }
    return res


async def delete_parking_slots_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ParkingSlots)
    query = query.filter(and_(models.ParkingSlots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_slots_deleted = record_to_delete.to_dict()
    else:
        parking_slots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_deleted": parking_slots_deleted},
    }
    return res


async def post_coupons(
    request: Request,
    db: Session,
    raw_data: schemas.PostCoupons,
):
    code: str = raw_data.code
    description: str = raw_data.description
    discount_type: str = raw_data.discount_type
    discount_value: str = raw_data.discount_value
    max_usage: str = raw_data.max_usage
    used_count: str = raw_data.used_count
    start_date: str = convert_to_datetime(raw_data.start_date)
    expiry_date: str = convert_to_datetime(raw_data.expiry_date)
    is_active: str = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "code": code,
        "is_active": is_active,
        "max_usage": max_usage,
        "created_at": created_at,
        "start_date": start_date,
        "updated_at": updated_at,
        "used_count": used_count,
        "description": description,
        "expiry_date": expiry_date,
        "discount_type": discount_type,
        "discount_value": discount_value,
    }
    new_coupons = models.Coupons(**record_to_be_added)
    db.add(new_coupons)
    db.commit()
    db.refresh(new_coupons)
    coupons_inserted_record = new_coupons.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"coupons_inserted_record": coupons_inserted_record},
    }
    return res


async def put_coupons_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCouponsId,
):
    id: Union[int, float] = raw_data.id
    code: str = raw_data.code
    description: str = raw_data.description
    discount_type: str = raw_data.discount_type
    discount_value: str = raw_data.discount_value
    max_usage: str = raw_data.max_usage
    used_count: str = raw_data.used_count
    start_date: str = convert_to_datetime(raw_data.start_date)
    expiry_date: str = convert_to_datetime(raw_data.expiry_date)
    is_active: str = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Coupons)
    query = query.filter(and_(models.Coupons.id == id))
    coupons_edited_record = query.first()

    if coupons_edited_record:
        for key, value in {
            "id": id,
            "code": code,
            "is_active": is_active,
            "max_usage": max_usage,
            "created_at": created_at,
            "start_date": start_date,
            "updated_at": updated_at,
            "used_count": used_count,
            "description": description,
            "expiry_date": expiry_date,
            "discount_type": discount_type,
            "discount_value": discount_value,
        }.items():
            setattr(coupons_edited_record, key, value)

        db.commit()

        db.refresh(coupons_edited_record)

        coupons_edited_record = (
            coupons_edited_record.to_dict()
            if hasattr(coupons_edited_record, "to_dict")
            else vars(coupons_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"coupons_edited_record": coupons_edited_record},
    }
    return res


async def delete_vehicles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicles_deleted = record_to_delete.to_dict()
    else:
        vehicles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_deleted": vehicles_deleted},
    }
    return res


async def post_payments(
    request: Request,
    db: Session,
    raw_data: schemas.PostPayments,
):
    record_id: Union[int, float] = raw_data.record_id
    payment_mode: str = raw_data.payment_mode
    amount: str = raw_data.amount
    payment_status: str = raw_data.payment_status
    transaction_date: str = convert_to_datetime(raw_data.transaction_date)

    record_to_be_added = {
        "amount": amount,
        "record_id": record_id,
        "payment_mode": payment_mode,
        "payment_status": payment_status,
        "transaction_date": transaction_date,
    }
    new_payments = models.Payments(**record_to_be_added)
    db.add(new_payments)
    db.commit()
    db.refresh(new_payments)
    payments_inserted_record = new_payments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_inserted_record": payments_inserted_record},
    }
    return res


async def put_payments_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPaymentsId,
):
    id: Union[int, float] = raw_data.id
    record_id: Union[int, float] = raw_data.record_id
    payment_mode: str = raw_data.payment_mode
    amount: str = raw_data.amount
    payment_status: str = raw_data.payment_status
    transaction_date: str = convert_to_datetime(raw_data.transaction_date)

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))
    payments_edited_record = query.first()

    if payments_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "record_id": record_id,
            "payment_mode": payment_mode,
            "payment_status": payment_status,
            "transaction_date": transaction_date,
        }.items():
            setattr(payments_edited_record, key, value)

        db.commit()

        db.refresh(payments_edited_record)

        payments_edited_record = (
            payments_edited_record.to_dict()
            if hasattr(payments_edited_record, "to_dict")
            else vars(payments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_edited_record": payments_edited_record},
    }
    return res


async def delete_payments_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payments_deleted = record_to_delete.to_dict()
    else:
        payments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_deleted": payments_deleted},
    }
    return res


async def get_parking_records(request: Request, db: Session):

    query = db.query(models.ParkingRecords)

    parking_records_all = query.all()
    parking_records_all = (
        [new_data.to_dict() for new_data in parking_records_all]
        if parking_records_all
        else parking_records_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_records_all": parking_records_all},
    }
    return res


async def get_parking_slots(request: Request, db: Session):

    query = db.query(models.ParkingSlots)

    parking_slots_all = query.all()
    parking_slots_all = (
        [new_data.to_dict() for new_data in parking_slots_all]
        if parking_slots_all
        else parking_slots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_slots_all": parking_slots_all},
    }
    return res


async def delete_coupons_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Coupons)
    query = query.filter(and_(models.Coupons.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        coupons_deleted = record_to_delete.to_dict()
    else:
        coupons_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"coupons_deleted": coupons_deleted},
    }
    return res


async def get_coupons(request: Request, db: Session):

    query = db.query(models.Coupons)

    coupons_all = query.all()
    coupons_all = (
        [new_data.to_dict() for new_data in coupons_all] if coupons_all else coupons_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"coupons_all": coupons_all},
    }
    return res


async def get_parking_records_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ParkingRecords)
    query = query.filter(and_(models.ParkingRecords.id == id))

    parking_records_one = query.first()

    parking_records_one = (
        (
            parking_records_one.to_dict()
            if hasattr(parking_records_one, "to_dict")
            else vars(parking_records_one)
        )
        if parking_records_one
        else parking_records_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_records_one": parking_records_one},
    }
    return res


async def get_payments_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    payments_one = query.first()

    payments_one = (
        (
            payments_one.to_dict()
            if hasattr(payments_one, "to_dict")
            else vars(payments_one)
        )
        if payments_one
        else payments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_one": payments_one},
    }
    return res


async def get_coupons_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Coupons)
    query = query.filter(and_(models.Coupons.id == id))

    coupons_one = query.first()

    coupons_one = (
        (
            coupons_one.to_dict()
            if hasattr(coupons_one, "to_dict")
            else vars(coupons_one)
        )
        if coupons_one
        else coupons_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"coupons_one": coupons_one},
    }
    return res


async def put_parking_records_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutParkingRecordsId,
):
    id: Union[int, float] = raw_data.id
    vehicle_id: Union[int, float] = raw_data.vehicle_id
    slot_id: Union[int, float] = raw_data.slot_id
    entry_time: str = convert_to_datetime(raw_data.entry_time)
    exit_time: str = convert_to_datetime(raw_data.exit_time)
    total_duration: str = raw_data.total_duration
    charges: str = raw_data.charges
    payment_status: str = raw_data.payment_status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ParkingRecords)
    query = query.filter(and_(models.ParkingRecords.id == id))
    parking_records_edited_record = query.first()

    if parking_records_edited_record:
        for key, value in {
            "id": id,
            "charges": charges,
            "slot_id": slot_id,
            "exit_time": exit_time,
            "created_at": created_at,
            "entry_time": entry_time,
            "vehicle_id": vehicle_id,
            "payment_status": payment_status,
            "total_duration": total_duration,
        }.items():
            setattr(parking_records_edited_record, key, value)

        db.commit()

        db.refresh(parking_records_edited_record)

        parking_records_edited_record = (
            parking_records_edited_record.to_dict()
            if hasattr(parking_records_edited_record, "to_dict")
            else vars(parking_records_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_records_edited_record": parking_records_edited_record},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "users_all": users_all,
            "zxvfdbxvc": request.state.request_id_middleware,
        },
    }
    return res
