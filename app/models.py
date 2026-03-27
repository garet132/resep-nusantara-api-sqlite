from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class Resep(Base):
    __tablename__ = "recipes"
    
    id = Column(Integer, primary_key=True, index=True)
    judul = Column(String(200), nullable=False, index=True)
    deskripsi = Column(Text, nullable=True)
    gambar = Column(String(500), nullable=True)
    waktu_masak = Column(Integer, default=30)
    tingkat_kesulitan = Column(String(20), default="Mudah")
    porsi = Column(Integer, default=2)
    kategori = Column(String(50), index=True)
    daerah = Column(String(50), index=True)
    instruksi = Column(Text, nullable=False)
    sumber = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    bahan_list = relationship("Bahan", back_populates="resep", cascade="all, delete-orphan")
    favorit_list = relationship("Favorit", back_populates="resep", cascade="all, delete-orphan")


class Bahan(Base):
    __tablename__ = "ingredients"
    
    id = Column(Integer, primary_key=True, index=True)
    resep_id = Column(Integer, ForeignKey("recipes.id", ondelete="CASCADE"))
    nama = Column(String(100), nullable=False)
    ukuran = Column(String(50), nullable=True)
    
    resep = relationship("Resep", back_populates="bahan_list")


class Favorit(Base):
    __tablename__ = "favorites"
    
    id = Column(Integer, primary_key=True, index=True)
    resep_id = Column(Integer, ForeignKey("recipes.id", ondelete="CASCADE"))
    user_id = Column(String(50), default="default_user")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    resep = relationship("Resep", back_populates="favorit_list")