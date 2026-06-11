from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from auth import require_api_key
from database import get_db
from models import Locality, Specimen
from schemas import LocalityCreate, LocalityRead, LocalityUpdate, Paginated, SpecimenSummary

router = APIRouter()


@router.get("", response_model=Paginated[LocalityRead])
def list_localities(
    page: int = Query(1, ge=1),
    limit: int = Query(50, ge=1, le=200),
    country: Optional[str] = None,
    state: Optional[str] = None,
    county: Optional[str] = None,
    db: Session = Depends(get_db),
):
    q = db.query(Locality)
    if country:
        q = q.filter(Locality.country == country)
    if state:
        q = q.filter(Locality.state == state)
    if county:
        q = q.filter(Locality.county == county)

    total = q.count()
    items = q.offset((page - 1) * limit).limit(limit).all()
    return Paginated(total=total, page=page, limit=limit, items=items)


@router.get("/{locality_id}", response_model=LocalityRead)
def get_locality(locality_id: int, db: Session = Depends(get_db)):
    locality = db.query(Locality).filter(Locality.locality_id == locality_id).first()
    if not locality:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Locality not found")
    return locality


@router.get("/{locality_id}/specimens", response_model=Paginated[SpecimenSummary])
def list_locality_specimens(
    locality_id: int,
    page: int = Query(1, ge=1),
    limit: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    if not db.query(Locality).filter(Locality.locality_id == locality_id).first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Locality not found")
    q = db.query(Specimen).filter(Specimen.locality_id == locality_id)
    total = q.count()
    items = q.offset((page - 1) * limit).limit(limit).all()
    return Paginated(total=total, page=page, limit=limit, items=items)


@router.post("", response_model=LocalityRead, status_code=status.HTTP_201_CREATED,
             dependencies=[Depends(require_api_key)])
def create_locality(body: LocalityCreate, db: Session = Depends(get_db)):
    locality = Locality(**body.model_dump())
    db.add(locality)
    db.commit()
    db.refresh(locality)
    return locality


@router.put("/{locality_id}", response_model=LocalityRead,
            dependencies=[Depends(require_api_key)])
def update_locality(locality_id: int, body: LocalityUpdate, db: Session = Depends(get_db)):
    locality = db.query(Locality).filter(Locality.locality_id == locality_id).first()
    if not locality:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Locality not found")
    for field, value in body.model_dump(exclude_unset=True).items():
        setattr(locality, field, value)
    db.commit()
    db.refresh(locality)
    return locality


@router.delete("/{locality_id}", status_code=status.HTTP_204_NO_CONTENT,
               dependencies=[Depends(require_api_key)])
def delete_locality(locality_id: int, db: Session = Depends(get_db)):
    locality = db.query(Locality).filter(Locality.locality_id == locality_id).first()
    if not locality:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Locality not found")
    db.delete(locality)
    db.commit()
