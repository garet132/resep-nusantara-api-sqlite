from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routes import recipes, categories, favorites

# Buat tabel database
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Resep Nusantara API",
    description="API untuk aplikasi resep masakan nusantara",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Mount static files untuk gambar
app.mount("/static", StaticFiles(directory="static"), name="static")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(recipes.router)
app.include_router(categories.router)
app.include_router(favorites.router)

@app.get("/")
def root():
    return {
        "message": "Selamat datang di API Resep Nusantara",
        "docs": "/docs",
        "version": "1.0.0"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}