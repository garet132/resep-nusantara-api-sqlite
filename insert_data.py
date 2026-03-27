import json
import sqlite3
import os

# Deteksi environment
IS_LEAPCELL = os.environ.get('LEAPCELL_ENV') or 'LEAPCELL' in os.environ

if IS_LEAPCELL:
    DB_PATH = '/tmp/resep_nusantara.db'
else:
    DB_PATH = 'resep_nusantara.db'

JSON_PATH = "data/resep_nusantara.json"

def insert_recipes():
    # Hapus database lama jika ada
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
        print(f"🗑️ Database lama dihapus: {DB_PATH}")
    
    # Baca data dari JSON
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        recipes = json.load(f)
    print(f"✅ Berhasil membaca {len(recipes)} resep")
    
    # Koneksi ke database
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Buat tabel
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS recipes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            judul TEXT NOT NULL,
            deskripsi TEXT,
            gambar TEXT,
            waktu_masak INTEGER,
            tingkat_kesulitan TEXT,
            porsi INTEGER,
            kategori TEXT,
            daerah TEXT,
            instruksi TEXT NOT NULL,
            sumber TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ingredients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resep_id INTEGER,
            nama TEXT NOT NULL,
            ukuran TEXT,
            FOREIGN KEY (resep_id) REFERENCES recipes (id) ON DELETE CASCADE
        )
    """)
    
    print("📁 Tabel database berhasil dibuat")
    print("-" * 50)
    
    # Insert data
    inserted = 0
    for i, recipe in enumerate(recipes, 1):
        cursor.execute("""
            INSERT INTO recipes (
                judul, deskripsi, gambar, waktu_masak, tingkat_kesulitan,
                porsi, kategori, daerah, instruksi, sumber
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            recipe.get("judul", ""),
            recipe.get("deskripsi", ""),
            recipe.get("gambar", ""),
            recipe.get("waktu_masak", 30),
            recipe.get("tingkat_kesulitan", "Mudah"),
            recipe.get("porsi", 2),
            recipe.get("kategori", ""),
            recipe.get("daerah", ""),
            recipe.get("instruksi", ""),
            recipe.get("sumber", "")
        ))
        
        resep_id = cursor.lastrowid
        
        for bahan in recipe.get("bahan_list", []):
            cursor.execute("""
                INSERT INTO ingredients (resep_id, nama, ukuran)
                VALUES (?, ?, ?)
            """, (resep_id, bahan.get("nama", ""), bahan.get("ukuran", "")))
        
        inserted += 1
        print(f"✅ [{i:2}/50] {recipe['judul'][:40]:40} ... OK")
    
    conn.commit()
    conn.close()
    
    print("-" * 50)
    print(f"✅ Selesai! {inserted} resep berhasil dimasukkan")
    print(f"📁 Database disimpan di: {DB_PATH}")

if __name__ == "__main__":
    insert_recipes()