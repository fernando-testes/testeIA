from __future__ import annotations

from datetime import date, datetime
from typing import List, Optional

from sqlmodel import Field, Relationship, SQLModel


# ----------------------
# User models
# ----------------------


class UserBase(SQLModel):
    email: str
    full_name: Optional[str] = None
    is_active: bool = True


class User(UserBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    hashed_password: str


class UserCreate(UserBase):
    password: str


class UserRead(UserBase):
    id: int


# ----------------------
# Patient models
# ----------------------


class PatientBase(SQLModel):
    first_name: str
    last_name: str
    birth_date: Optional[date] = None
    gender: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None


class Patient(PatientBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)
    updated_at: datetime = Field(default_factory=datetime.utcnow, index=True)

    encounters: List[Encounter] = Relationship(back_populates="patient")
    medications: List[Medication] = Relationship(back_populates="patient")
    allergies: List[Allergy] = Relationship(back_populates="patient")
    notes: List[Note] = Relationship(back_populates="patient")


class PatientCreate(PatientBase):
    pass


class PatientRead(PatientBase):
    id: int
    created_at: datetime
    updated_at: datetime


class PatientUpdate(SQLModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    birth_date: Optional[date] = None
    gender: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None


# ----------------------
# Medical record sub-resources
# ----------------------


class EncounterBase(SQLModel):
    date: date
    type: Optional[str] = None
    reason: Optional[str] = None
    notes: Optional[str] = None


class Encounter(EncounterBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    patient_id: int = Field(foreign_key="patient.id")
    patient: Optional[Patient] = Relationship(back_populates="encounters")


class EncounterCreate(EncounterBase):
    pass


class EncounterRead(EncounterBase):
    id: int
    patient_id: int


class EncounterUpdate(SQLModel):
    date: Optional[date] = None
    type: Optional[str] = None
    reason: Optional[str] = None
    notes: Optional[str] = None


class MedicationBase(SQLModel):
    name: str
    dosage: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None


class Medication(MedicationBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    patient_id: int = Field(foreign_key="patient.id")
    patient: Optional[Patient] = Relationship(back_populates="medications")


class MedicationCreate(MedicationBase):
    pass


class MedicationRead(MedicationBase):
    id: int
    patient_id: int


class MedicationUpdate(SQLModel):
    name: Optional[str] = None
    dosage: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None


class AllergyBase(SQLModel):
    substance: str
    reaction: Optional[str] = None
    severity: Optional[str] = None


class Allergy(AllergyBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    patient_id: int = Field(foreign_key="patient.id")
    patient: Optional[Patient] = Relationship(back_populates="allergies")


class AllergyCreate(AllergyBase):
    pass


class AllergyRead(AllergyBase):
    id: int
    patient_id: int


class AllergyUpdate(SQLModel):
    substance: Optional[str] = None
    reaction: Optional[str] = None
    severity: Optional[str] = None


class NoteBase(SQLModel):
    content: str


class Note(NoteBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    patient_id: int = Field(foreign_key="patient.id")
    patient: Optional[Patient] = Relationship(back_populates="notes")


class NoteCreate(NoteBase):
    pass


class NoteRead(NoteBase):
    id: int
    created_at: datetime
    patient_id: int


class NoteUpdate(SQLModel):
    content: Optional[str] = None

