from datetime import datetime
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session, joinedload

from auth import require_api_key
from database import get_db
from models import Specimen
from schemas import Paginated, SpecimenCreate, SpecimenDetail, SpecimenSummary, SpecimenUpdate

router = APIRouter()


@router.get("", response_model=Paginated[SpecimenSummary])
def list_specimens(
    page: int = Query(1, ge=1),
    limit: int = Query(50, ge=1, le=200),
    family: Optional[str] = None,
    genus: Optional[str] = None,
    locality_id: Optional[int] = None,
    expedition_id: Optional[int] = None,
    collector_number: Optional[str] = None,
    from_date: Optional[datetime] = None,
    to_date: Optional[datetime] = None,
    db: Session = Depends(get_db),
):
    q = db.query(Specimen)
    if family:
        q = q.filter(Specimen.family == family)
    if genus:
        q = q.filter(Specimen.genus == genus)
    if locality_id is not None:
        q = q.filter(Specimen.locality_id == locality_id)
    if expedition_id is not None:
        q = q.filter(Specimen.expedition_id == expedition_id)
    if collector_number:
        q = q.filter(Specimen.collector_number == collector_number)
    if from_date:
        q = q.filter(Specimen.collection_date >= from_date)
    if to_date:
        q = q.filter(Specimen.collection_date <= to_date)

    total = q.count()
    items = q.offset((page - 1) * limit).limit(limit).all()
    return Paginated(total=total, page=page, limit=limit, items=items)


@router.get("/{specimen_id}", response_model=SpecimenDetail)
def get_specimen(specimen_id: int, db: Session = Depends(get_db)):
    specimen = (
        db.query(Specimen)
        .options(joinedload(Specimen.locality), joinedload(Specimen.expedition))
        .filter(Specimen.specimen_id == specimen_id)
        .first()
    )
    if not specimen:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Specimen not found")
    return specimen


@router.post("", response_model=SpecimenDetail, status_code=status.HTTP_201_CREATED,
             dependencies=[Depends(require_api_key)])
def create_specimen(body: SpecimenCreate, db: Session = Depends(get_db)):
    specimen = Specimen(**body.model_dump())
    db.add(specimen)
    db.commit()
    db.refresh(specimen)
    return get_specimen(specimen.specimen_id, db)


@router.put("/{specimen_id}", response_model=SpecimenDetail,
            dependencies=[Depends(require_api_key)])
def update_specimen(specimen_id: int, body: SpecimenUpdate, db: Session = Depends(get_db)):
    specimen = db.query(Specimen).filter(Specimen.specimen_id == specimen_id).first()
    if not specimen:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Specimen not found")
    for field, value in body.model_dump(exclude_unset=True).items():
        setattr(specimen, field, value)
    db.commit()
    db.refresh(specimen)
    return get_specimen(specimen_id, db)


@router.delete("/{specimen_id}", status_code=status.HTTP_204_NO_CONTENT,
               dependencies=[Depends(require_api_key)])
def delete_specimen(specimen_id: int, db: Session = Depends(get_db)):
    specimen = db.query(Specimen).filter(Specimen.specimen_id == specimen_id).first()
    if not specimen:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Specimen not found")
    db.delete(specimen)
    db.commit()
