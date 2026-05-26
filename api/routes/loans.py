import logging
from fastapi import APIRouter, Depends, HTTPException, status
from mysql.connector.abstracts import MySQLConnectionAbstract
from database import get_db
from models import LoanCreate, ReturnBook

router = APIRouter()
logger = logging.getLogger("uvicorn")

# =============================================================================
# POST /loans  — Crea un nuevo préstamo
# =============================================================================
@router.post("/")
async def create_loan(loan: LoanCreate, conn: MySQLConnectionAbstract = Depends(get_db)):
    cursor = conn.cursor()
    try:
        cursor.callproc("RealizarPrestamo", (loan.idUsuario, loan.numeroInventario))
        conn.commit()
        return {"message": "Préstamo registrado con éxito"}
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

# =============================================================================
# POST /loans/return  — Devuelve un ejemplar
# =============================================================================
@router.post("/return")
async def return_loan(return_data: ReturnBook, conn: MySQLConnectionAbstract = Depends(get_db)):
    cursor = conn.cursor()
    try:
        cursor.callproc("DevolverLibro", (return_data.idUsuario, return_data.numeroInventario))
        conn.commit()
        return {"message": "Devolución registrada con éxito"}
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))