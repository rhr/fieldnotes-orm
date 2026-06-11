from __future__ import annotations
from datetime import datetime
from typing import Generic, List, Optional, TypeVar
from pydantic import BaseModel, ConfigDict

T = TypeVar("T")


class _ReadBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# ── Locality ────────────────────────────────────────────────────────────────

class LocalityCreate(BaseModel):
    locality_name: Optional[str] = None
    habitat: Optional[str] = None
    country: Optional[str] = None
    state: Optional[str] = None
    county: Optional[str] = None
    city: Optional[str] = None
    locality: Optional[str] = None
    latitude_degrees: Optional[int] = None
    latitude_minutes: Optional[int] = None
    latitude_seconds: Optional[int] = None
    north_south: Optional[str] = None
    longitude_degrees: Optional[int] = None
    longitude_minutes: Optional[int] = None
    longitude_seconds: Optional[int] = None
    east_west: Optional[str] = None
    lat_long_source_id: Optional[int] = None
    lat_long_percentage_error: Optional[int] = None
    upper_elevation: Optional[int] = None
    lower_elevation: Optional[int] = None
    elevation_unit_id: Optional[int] = None
    elevation_source_id: Optional[int] = None
    elevation_percentage_error: Optional[int] = None


class LocalityUpdate(LocalityCreate):
    pass


class LocalityRead(_ReadBase):
    locality_id: int
    locality_name: Optional[str] = None
    habitat: Optional[str] = None
    country: Optional[str] = None
    state: Optional[str] = None
    county: Optional[str] = None
    city: Optional[str] = None
    locality: Optional[str] = None
    latitude_degrees: Optional[int] = None
    latitude_minutes: Optional[int] = None
    latitude_seconds: Optional[int] = None
    north_south: Optional[str] = None
    longitude_degrees: Optional[int] = None
    longitude_minutes: Optional[int] = None
    longitude_seconds: Optional[int] = None
    east_west: Optional[str] = None
    lat_long_source_id: Optional[int] = None
    lat_long_percentage_error: Optional[int] = None
    upper_elevation: Optional[int] = None
    lower_elevation: Optional[int] = None
    elevation_unit_id: Optional[int] = None
    elevation_source_id: Optional[int] = None
    elevation_percentage_error: Optional[int] = None


# ── Expedition ───────────────────────────────────────────────────────────────

class ExpeditionCreate(BaseModel):
    expedition_name: Optional[str] = None
    from_date: Optional[datetime] = None
    to_date: Optional[datetime] = None
    description: Optional[str] = None


class ExpeditionUpdate(ExpeditionCreate):
    pass


class ExpeditionRead(_ReadBase):
    expedition_id: int
    expedition_name: Optional[str] = None
    from_date: Optional[datetime] = None
    to_date: Optional[datetime] = None
    description: Optional[str] = None


# ── Specimen ─────────────────────────────────────────────────────────────────

class SpecimenCreate(BaseModel):
    collector_number: str
    locality_id: int = 0
    family: Optional[str] = None
    genus: Optional[str] = None
    species_epithet: Optional[str] = None
    infra_rank: Optional[str] = None
    infra_epithet: Optional[str] = None
    local_name: Optional[str] = None
    local_language: Optional[str] = None
    local_uses: Optional[str] = None
    plant_description: Optional[str] = None
    species_author_abbrev: Optional[str] = None
    infra_author_abbrev: Optional[str] = None
    number_of_duplicates: int = 1
    sheets_per_duplicate: Optional[int] = None
    collectors: Optional[str] = None
    spirit_collection: int = 0
    dna_collection: int = 0
    spirit_dna_comment: Optional[str] = None
    collection_date: Optional[datetime] = None
    associated_species: Optional[str] = None
    abundance_id: Optional[int] = None
    expedition_id: Optional[int] = None
    microhabitat: Optional[str] = None
    parasitic_flag: Optional[int] = None
    host_plant: Optional[str] = None
    epiphyte_flag: Optional[int] = None
    group_id: Optional[int] = None
    determined_by: Optional[str] = None
    GLGS_id: Optional[int] = None


class SpecimenUpdate(BaseModel):
    collector_number: Optional[str] = None
    locality_id: Optional[int] = None
    family: Optional[str] = None
    genus: Optional[str] = None
    species_epithet: Optional[str] = None
    infra_rank: Optional[str] = None
    infra_epithet: Optional[str] = None
    local_name: Optional[str] = None
    local_language: Optional[str] = None
    local_uses: Optional[str] = None
    plant_description: Optional[str] = None
    species_author_abbrev: Optional[str] = None
    infra_author_abbrev: Optional[str] = None
    number_of_duplicates: Optional[int] = None
    sheets_per_duplicate: Optional[int] = None
    collectors: Optional[str] = None
    spirit_collection: Optional[int] = None
    dna_collection: Optional[int] = None
    spirit_dna_comment: Optional[str] = None
    collection_date: Optional[datetime] = None
    associated_species: Optional[str] = None
    abundance_id: Optional[int] = None
    expedition_id: Optional[int] = None
    microhabitat: Optional[str] = None
    parasitic_flag: Optional[int] = None
    host_plant: Optional[str] = None
    epiphyte_flag: Optional[int] = None
    group_id: Optional[int] = None
    determined_by: Optional[str] = None
    GLGS_id: Optional[int] = None


class SpecimenSummary(_ReadBase):
    specimen_id: int
    family: Optional[str] = None
    genus: Optional[str] = None
    species_epithet: Optional[str] = None
    collector_number: str
    collection_date: Optional[datetime] = None
    locality_id: int
    expedition_id: Optional[int] = None


class SpecimenDetail(_ReadBase):
    specimen_id: int
    family: Optional[str] = None
    genus: Optional[str] = None
    species_epithet: Optional[str] = None
    infra_rank: Optional[str] = None
    infra_epithet: Optional[str] = None
    local_name: Optional[str] = None
    local_language: Optional[str] = None
    local_uses: Optional[str] = None
    plant_description: Optional[str] = None
    locality_id: int
    species_author_abbrev: Optional[str] = None
    infra_author_abbrev: Optional[str] = None
    number_of_duplicates: int
    sheets_per_duplicate: Optional[int] = None
    collectors: Optional[str] = None
    collector_number: str
    spirit_collection: int
    dna_collection: int
    spirit_dna_comment: Optional[str] = None
    collection_date: Optional[datetime] = None
    associated_species: Optional[str] = None
    abundance_id: Optional[int] = None
    expedition_id: Optional[int] = None
    microhabitat: Optional[str] = None
    parasitic_flag: Optional[int] = None
    host_plant: Optional[str] = None
    epiphyte_flag: Optional[int] = None
    group_id: Optional[int] = None
    determined_by: Optional[str] = None
    GLGS_id: Optional[int] = None
    locality: Optional[LocalityRead] = None
    expedition: Optional[ExpeditionRead] = None


# ── Pagination ────────────────────────────────────────────────────────────────

class Paginated(BaseModel, Generic[T]):
    total: int
    page: int
    limit: int
    items: List[T]
