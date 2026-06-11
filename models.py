from sqlalchemy import Column, Integer, SmallInteger, String, Text, DateTime, TIMESTAMP
from sqlalchemy.orm import DeclarativeBase, relationship


class Base(DeclarativeBase):
    pass


class Locality(Base):
    __tablename__ = "locality"

    locality_id = Column(Integer, primary_key=True, autoincrement=True)
    locality_name = Column(String(250))
    habitat = Column(Text)
    country = Column(String(50))
    state = Column(String(50))
    county = Column(String(50))
    city = Column(String(50))
    locality = Column(Text)
    latitude_degrees = Column(SmallInteger)
    latitude_minutes = Column(SmallInteger)
    latitude_seconds = Column(SmallInteger)
    north_south = Column(String(1))
    longitude_degrees = Column(SmallInteger)
    longitude_minutes = Column(SmallInteger)
    longitude_seconds = Column(SmallInteger)
    east_west = Column(String(1))
    lat_long_source_id = Column(Integer)
    lat_long_percentage_error = Column(Integer)
    upper_elevation = Column(Integer)
    lower_elevation = Column(Integer)
    elevation_unit_id = Column(Integer)
    elevation_source_id = Column(Integer)
    elevation_percentage_error = Column(Integer)


class Expedition(Base):
    __tablename__ = "expedition"

    expedition_id = Column(Integer, primary_key=True, autoincrement=True)
    expedition_name = Column(String(50))
    from_date = Column(DateTime)
    to_date = Column(DateTime)
    description = Column(Text)


class Specimen(Base):
    __tablename__ = "specimen"

    specimen_id = Column(Integer, primary_key=True, autoincrement=True)
    family = Column(String(50))
    genus = Column(String(50))
    species_epithet = Column(String(50))
    infra_rank = Column(String(50))
    infra_epithet = Column(String(50))
    local_name = Column(String(50))
    local_language = Column(String(50))
    local_uses = Column(String(50))
    plant_description = Column(Text)
    locality_id = Column(Integer)
    species_author_abbrev = Column(String(80))
    infra_author_abbrev = Column(String(80))
    number_of_duplicates = Column(Integer, default=1)
    sheets_per_duplicate = Column(Integer)
    collectors = Column(Text)
    collector_number = Column(String(50))
    spirit_collection = Column(Integer, default=0)
    dna_collection = Column(Integer, default=0)
    spirit_dna_comment = Column(Text)
    collection_date = Column(DateTime)
    associated_species = Column(String(255))
    abundance_id = Column(Integer)
    expedition_id = Column(Integer)
    microhabitat = Column(Text)
    parasitic_flag = Column(Integer)
    host_plant = Column(String(50))
    epiphyte_flag = Column(Integer)
    group_id = Column(Integer)
    determined_by = Column(String(255))
    mtime = Column(TIMESTAMP)
    GLGS_id = Column(Integer)

    locality = relationship(
        "Locality",
        primaryjoin="Specimen.locality_id == Locality.locality_id",
        foreign_keys="[Specimen.locality_id]",
        lazy="select",
    )
    expedition = relationship(
        "Expedition",
        primaryjoin="Specimen.expedition_id == Expedition.expedition_id",
        foreign_keys="[Specimen.expedition_id]",
        lazy="select",
    )
