from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from sqlmodel import Session, select

from ..db import get_session
from ..models import Patient, PatientCreate, PatientRead, PatientUpdate
from ..security import get_current_user


router = APIRouter(dependencies=[Depends(get_current_user)])


@router.post("/", response_model=PatientRead)
def create_patient(patient_in: PatientCreate, session: Session = Depends(get_session)):
    patient = Patient.model_validate(patient_in)
    session.add(patient)
    session.commit()
    session.refresh(patient)
    return patient


@router.get("/", response_model=List[PatientRead])
def list_patients(
    session: Session = Depends(get_session),
    q: Optional[str] = Query(None, description="Search by name"),
    limit: int = 50,
    offset: int = 0,
):
    statement = select(Patient)
    if q:
        like = f"%{q}%"
        statement = statement.where((Patient.first_name.ilike(like)) | (Patient.last_name.ilike(like)))
    statement = statement.offset(offset).limit(limit)
    return session.exec(statement).all()


@router.get("/{patient_id}", response_model=PatientRead)
def get_patient(patient_id: int, session: Session = Depends(get_session)):
    patient = session.get(Patient, patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient


@router.patch("/{patient_id}", response_model=PatientRead)
def update_patient(patient_id: int, patient_in: PatientUpdate, session: Session = Depends(get_session)):
    patient = session.get(Patient, patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    update_data = patient_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(patient, key, value)
    session.add(patient)
    session.commit()
    session.refresh(patient)
    return patient


@router.delete("/{patient_id}")
def delete_patient(patient_id: int, session: Session = Depends(get_session)):
    patient = session.get(Patient, patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    session.delete(patient)
    session.commit()
    return {"ok": True}

