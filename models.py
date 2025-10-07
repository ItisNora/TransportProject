from uuid import UUID, uuid4
from sqlmodel import SQLModel, Field, Relationship

class Base(SQLModel):
    id: UUID = Field(default_factory=uuid4, primary_key=True)


class Student(Base, table=True):
    email: str
    password: str
    created_at: str = None


class Driver(Base, table=True):
    full_name: str
    email: str
    password: str
    phone_number: str
    car_model: str
    car_plate: str
    created_at: str = None

    driver_lines: list["DriverLine"] = Relationship(back_populates="driver")


class TransportLine(Base, table=True):
    from_location: str
    to_location: str

    drivers: list["DriverLine"] = Relationship(back_populates="line")

class DriverLine(Base, table=True):
    driver_id: UUID = Field(foreign_key="driver.id")
    line_id: UUID = Field(foreign_key="transportline.id")
    price: float = None
    available: bool = True
    created_at: str = None

    driver: Driver = Relationship(back_populates="driver_lines")
    line: TransportLine = Relationship(back_populates="drivers")

