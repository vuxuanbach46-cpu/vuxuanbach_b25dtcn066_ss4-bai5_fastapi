from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr, field_validator
import random

app = FastAPI()


class StudentRegister(BaseModel):
    full_name: str = Field(..., min_length=3)

    email: EmailStr

    age: int = Field(..., gt=15, lt=60)

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, v):
        if not v.isdigit():
            raise ValueError("Số điện thoại chỉ được chứa số")
        return v

    phone: str = Field(..., min_length=10, max_length=11)

    note: str | None = Field(default=None, max_length=200)


@app.post("/students/register")
def create_student(s: StudentRegister):
    s.full_name = s.full_name.title()
    s.email = s.email.lower()
    if s.note:
        s.note = s.note.strip()

    register_id = f"ST{random.randint(1,99)}"

    return {
        "message": "Đăng ký học viên thành công",
        "register_id": register_id,
        "data": s,
    }
