from fastapi import APIRouter, HTTPException, status
from mysql.connector import errorcode
from mysql.connector.errors import IntegrityError

from backend.app.routes.schemas import Criar_usuario
from backend.app.service import service_clientes

router = APIRouter(prefix="/usuarios", tags=["usuarios"])


@router.post("", status_code=status.HTTP_201_CREATED)
def cadastrar_usuario(usuario: Criar_usuario):
    try:
        id_usuario = service_clientes.cadastrar_usuario(**usuario.model_dump())
    except IntegrityError as error:
        if error.errno == errorcode.ER_DUP_ENTRY:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Já existe um usuário cadastrado com esse e-mail.",
            ) from error
        raise

    return {"id_usuario": id_usuario}