from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Commands(BaseModel):
    device_id: Optional[Union[int, float]]=None
    command_type: str
    payload: Optional[str]=None
    status: Optional[str]=None
    issued_at_dt: Any
    acknowledged_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadCommands(BaseModel):
    device_id: Optional[Union[int, float]]=None
    command_type: str
    payload: Optional[str]=None
    status: Optional[str]=None
    issued_at_dt: Any
    acknowledged_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Devices(BaseModel):
    user_id: Optional[Union[int, float]]=None
    device_name: str
    device_token: str
    is_online: Optional[Union[int, float]]=None
    battery_level: Optional[Union[int, float]]=None
    last_seen_at_dt: Optional[Any]=None
    registered_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadDevices(BaseModel):
    user_id: Optional[Union[int, float]]=None
    device_name: str
    device_token: str
    is_online: Optional[Union[int, float]]=None
    battery_level: Optional[Union[int, float]]=None
    last_seen_at_dt: Optional[Any]=None
    registered_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LocationPings(BaseModel):
    device_id: Optional[Union[int, float]]=None
    latitude: float
    longitude: float
    address: Optional[str]=None
    recorded_at_dt: Any
    created_at_dt: Optional[Any]=None


class ReadLocationPings(BaseModel):
    device_id: Optional[Union[int, float]]=None
    latitude: float
    longitude: float
    address: Optional[str]=None
    recorded_at_dt: Any
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SecurityAlerts(BaseModel):
    device_id: Optional[Union[int, float]]=None
    alert_type: str
    message: Optional[str]=None
    is_read: Optional[Union[int, float]]=None
    occurred_at_dt: Any
    created_at_dt: Optional[Any]=None


class ReadSecurityAlerts(BaseModel):
    device_id: Optional[Union[int, float]]=None
    alert_type: str
    message: Optional[str]=None
    is_read: Optional[Union[int, float]]=None
    occurred_at_dt: Any
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    mobile_number: str
    unique_user_id: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    mobile_number: str
    unique_user_id: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Optional[int]=None
    mobile_number: str = Field(..., max_length=20)
    unique_user_id: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLocationPings(BaseModel):
    device_id: Optional[int]=None
    latitude: Any = Field(...)
    longitude: Any = Field(...)
    address: Optional[str]=None
    recorded_at_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLocationPingsId(BaseModel):
    id: str = Field(..., max_length=100)
    device_id: Optional[int]=None
    latitude: Any = Field(...)
    longitude: Any = Field(...)
    address: Optional[str]=None
    recorded_at_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDevices(BaseModel):
    user_id: Optional[Union[int, float]]=None
    device_name: str = Field(..., max_length=100)
    device_token: str = Field(..., max_length=100)
    is_online: Optional[Union[int, float]]=None
    battery_level: Optional[Union[int, float]]=None
    last_seen_at_dt: Optional[str]=None
    registered_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDevicesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    device_name: str = Field(..., max_length=100)
    device_token: str = Field(..., max_length=100)
    is_online: Optional[Union[int, float]]=None
    battery_level: Optional[Union[int, float]]=None
    last_seen_at_dt: Optional[str]=None
    registered_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostCommands(BaseModel):
    device_id: Optional[Union[int, float]]=None
    command_type: str = Field(..., max_length=50)
    payload: Optional[str]=None
    status: Optional[str]=None
    issued_at_dt: str = Field(..., max_length=100)
    acknowledged_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommandsId(BaseModel):
    id: str = Field(..., max_length=100)
    device_id: Optional[Union[int, float]]=None
    command_type: str = Field(..., max_length=50)
    payload: Optional[str]=None
    status: Optional[str]=None
    issued_at_dt: str = Field(..., max_length=100)
    acknowledged_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    mobile_number: str = Field(..., max_length=20)
    unique_user_id: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSecurityAlerts(BaseModel):
    device_id: Optional[int]=None
    alert_type: str = Field(..., max_length=50)
    message: Optional[str]=None
    is_read: Optional[int]=None
    occurred_at_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSecurityAlertsId(BaseModel):
    id: str = Field(..., max_length=100)
    device_id: Optional[int]=None
    alert_type: str = Field(..., max_length=50)
    message: Optional[str]=None
    is_read: Optional[int]=None
    occurred_at_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetLocationPingsIdQueryParams(BaseModel):
    """Query parameter validation for get_location_pings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCommandsIdQueryParams(BaseModel):
    """Query parameter validation for get_commands_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDevicesIdQueryParams(BaseModel):
    """Query parameter validation for get_devices_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSecurityAlertsIdQueryParams(BaseModel):
    """Query parameter validation for get_security_alerts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLocationPingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_location_pings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommandsIdQueryParams(BaseModel):
    """Query parameter validation for delete_commands_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDevicesIdQueryParams(BaseModel):
    """Query parameter validation for delete_devices_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSecurityAlertsIdQueryParams(BaseModel):
    """Query parameter validation for delete_security_alerts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
