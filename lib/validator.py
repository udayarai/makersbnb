from pydantic import BaseModel, EmailStr, constr
from pydantic import ValidationError
from typing import Annotated
from pydantic.types import StringConstraints

class UserValidator(BaseModel):
    first_name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    last_name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    email: EmailStr
    username: Annotated[str, StringConstraints(strip_whitespace=True, min_length=3)]
    password_hash: Annotated[str, StringConstraints(min_length=8)]
    phone_number: Annotated[str, StringConstraints(pattern=r'^\d{7,15}$')]

class LoginValidator(BaseModel):
    username: Annotated[str, StringConstraints(strip_whitespace=True, min_length=3)]
    password: Annotated[str, StringConstraints(min_length=8)]