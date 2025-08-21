from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlmodel import Session, select

from ..db import get_session
from ..models import (
    Encounter,
    EncounterCreate,
    EncounterRead,
    EncounterUpdate,
    Medication,
    MedicationCreate,
    MedicationRead,
    MedicationUpdate,
    Allergy,
    AllergyCreate,
    AllergyRead,
    AllergyUpdate,
    Note,
    NoteCreate,
    NoteRead,
    NoteUpdate,
)
from ..security import get_current_user


router = APIRouter(dependencies=[Depends(get_current_user)])


# Encounters
@router.post("/{patient_id}/encounters", response_model=EncounterRead)
def create_encounter(patient_id: int, item_in: EncounterCreate, session: Session = Depends(get_session)):
    item = Encounter(patient_id=patient_id, **item_in.model_dump())
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


@router.get("/{patient_id}/encounters", response_model=List[EncounterRead])
def list_encounters(patient_id: int, session: Session = Depends(get_session)):
    return session.exec(select(Encounter).where(Encounter.patient_id == patient_id)).all()


@router.patch("/{patient_id}/encounters/{item_id}", response_model=EncounterRead)
def update_encounter(patient_id: int, item_id: int, item_in: EncounterUpdate, session: Session = Depends(get_session)):
    item = session.get(Encounter, item_id)
    if not item or item.patient_id != patient_id:
        raise HTTPException(status_code=404, detail="Encounter not found")
    for k, v in item_in.model_dump(exclude_unset=True).items():
        setattr(item, k, v)
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


@router.delete("/{patient_id}/encounters/{item_id}")
def delete_encounter(patient_id: int, item_id: int, session: Session = Depends(get_session)):
    item = session.get(Encounter, item_id)
    if not item or item.patient_id != patient_id:
        raise HTTPException(status_code=404, detail="Encounter not found")
    session.delete(item)
    session.commit()
    return {"ok": True}


# Medications
@router.post("/{patient_id}/medications", response_model=MedicationRead)
def create_medication(patient_id: int, item_in: MedicationCreate, session: Session = Depends(get_session)):
    item = Medication(patient_id=patient_id, **item_in.model_dump())
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


@router.get("/{patient_id}/medications", response_model=List[MedicationRead])
def list_medications(patient_id: int, session: Session = Depends(get_session)):
    return session.exec(select(Medication).where(Medication.patient_id == patient_id)).all()


@router.patch("/{patient_id}/medications/{item_id}", response_model=MedicationRead)
def update_medication(patient_id: int, item_id: int, item_in: MedicationUpdate, session: Session = Depends(get_session)):
    item = session.get(Medication, item_id)
    if not item or item.patient_id != patient_id:
        raise HTTPException(status_code=404, detail="Medication not found")
    for k, v in item_in.model_dump(exclude_unset=True).items():
        setattr(item, k, v)
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


@router.delete("/{patient_id}/medications/{item_id}")
def delete_medication(patient_id: int, item_id: int, session: Session = Depends(get_session)):
    item = session.get(Medication, item_id)
    if not item or item.patient_id != patient_id:
        raise HTTPException(status_code=404, detail="Medication not found")
    session.delete(item)
    session.commit()
    return {"ok": True}


# Allergies
@router.post("/{patient_id}/allergies", response_model=AllergyRead)
def create_allergy(patient_id: int, item_in: AllergyCreate, session: Session = Depends(get_session)):
    item = Allergy(patient_id=patient_id, **item_in.model_dump())
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


@router.get("/{patient_id}/allergies", response_model=List[AllergyRead])
def list_allergies(patient_id: int, session: Session = Depends(get_session)):
    return session.exec(select(Allergy).where(Allergy.patient_id == patient_id)).all()


@router.patch("/{patient_id}/allergies/{item_id}", response_model=AllergyRead)
def update_allergy(patient_id: int, item_id: int, item_in: AllergyUpdate, session: Session = Depends(get_session)):
    item = session.get(Allergy, item_id)
    if not item or item.patient_id != patient_id:
        raise HTTPException(status_code=404, detail="Allergy not found")
    for k, v in item_in.model_dump(exclude_unset=True).items():
        setattr(item, k, v)
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


@router.delete("/{patient_id}/allergies/{item_id}")
def delete_allergy(patient_id: int, item_id: int, session: Session = Depends(get_session)):
    item = session.get(Allergy, item_id)
    if not item or item.patient_id != patient_id:
        raise HTTPException(status_code=404, detail="Allergy not found")
    session.delete(item)
    session.commit()
    return {"ok": True}


# Notes
@router.post("/{patient_id}/notes", response_model=NoteRead)
def create_note(patient_id: int, item_in: NoteCreate, session: Session = Depends(get_session)):
    item = Note(patient_id=patient_id, **item_in.model_dump())
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


@router.get("/{patient_id}/notes", response_model=List[NoteRead])
def list_notes(patient_id: int, session: Session = Depends(get_session)):
    return session.exec(select(Note).where(Note.patient_id == patient_id)).all()


@router.patch("/{patient_id}/notes/{item_id}", response_model=NoteRead)
def update_note(patient_id: int, item_id: int, item_in: NoteUpdate, session: Session = Depends(get_session)):
    item = session.get(Note, item_id)
    if not item or item.patient_id != patient_id:
        raise HTTPException(status_code=404, detail="Note not found")
    for k, v in item_in.model_dump(exclude_unset=True).items():
        setattr(item, k, v)
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


@router.delete("/{patient_id}/notes/{item_id}")
def delete_note(patient_id: int, item_id: int, session: Session = Depends(get_session)):
    item = session.get(Note, item_id)
    if not item or item.patient_id != patient_id:
        raise HTTPException(status_code=404, detail="Note not found")
    session.delete(item)
    session.commit()
    return {"ok": True}

