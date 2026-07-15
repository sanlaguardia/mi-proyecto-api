from sqlalchemy import create_engine

from sqlalchemy.orm import declarative_base, sessionmaker

from app.config import settings

db_url = settings.DATABASE_URL

if db_url.startswith("postgres://"):
    db_url = db_url.replace("postgres://", "postgresql://", 1)

engine = create_engine(db_url)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

def get_db():
    """
    Crea una sesión de conexión a la base de datos.
    Esta función se utiliza como dependencia en FastAPI mediante
    Depends(get_db).
    El uso de 'yield' permite entregar la sesión al endpoint y,
    cuando la petición termina (con éxito o con error), ejecutar
    automáticamente el bloque 'finally' para liberar los recursos.
    Esto evita fugas de memoria y conexiones abiertas innecesariamente.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()