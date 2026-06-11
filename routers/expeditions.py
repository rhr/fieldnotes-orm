from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from auth import require_api_key
from database import get_db
from models import Expedition, Specimen
from schemas import ExpeditionCreate, ExpeditionRead, ExpeditionUpdate, Paginated, SpecimenSummary

router = APIRouter()


@router.get("", response_model=Paginated[ExpeditionRead])
def list_expeditions(
    page: int = Query(1, ge=1),
    limit: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    total = db.query(Expedition).count()
    items = db.query(Expedition).offset((page - 1) * limit).limit(limit).all()
    return Paginated(total=total, page=page, limit=limit, items=items)


@router.get("/{expedition_id}", response_model=ExpeditionRead)
def get_expedition(expedition_id: int, db: Session = Depends(get_db)):
    expedition = db.query(Expedition).filter(Expedition.expedition_id == expedition_id).first()
    if not expedition:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expedition not found")
    return expedition


@router.get("/{expedition_id}/specimens", response_model=Paginated[SpecimenSummary])
def list_expedition_specimens(
    expedition_id: int,
    page: int = Query(1, ge=1),
    limit: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    if not db.query(Expedition).filter(Expedition.expedition_id == expedition_id).first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expedition not found")
    q = db.query(Specimen).filter(Specimen.expedition_id == expedition_id)
    total = q.count()
    items = q.offset((page - 1) * limit).limit(limit).all()
    return Paginated(total=total, page=page, limit=limit, items=items)


@router.post("", response_model=ExpeditionRead, status_code=status.HTTP_201_CREATED,
             dependencies=[Depends(require_api_key)])
def create_expedition(body: ExpeditionCreate, db: Session = Depends(get_db)):
    expedition = Expedition(**body.model_dump())
    db.add(expedition)
    db.commit()
    db.refresh(expedition)
    return expedition


@router.put("/{expedition_id}", response_model=ExpeditionRead,
            dependencies=[Depends(require_api_key)])
def update_expedition(expedition_id: int, body: ExpeditionUpdate, db: Session = Depends(get_db)):
    expedition = db.query(Expedition).filter(Expedition.expedition_id == expedition_id).first()
    if not expedition:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expedition not found")
    for field, value in body.model_dump(exclude_unset=True).items():
        setattr(expedition, field, value)
    db.commit()
    db.refresh(expedition)
    return expedition


@router.delete("/{expedition_id}", status_code=status.HTTP_204_NO_CONTENT,
               dependencies=[Depends(require_api_key)])
def delete_expedition(expedition_id: int, db: Session = Depends(get_db)):
    expedition = db.query(Expedition).filter(Expedition.expedition_id == expedition_id).first()
    if not expedition:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expedition not found")
    db.delete(expedition)
    db.commit()
