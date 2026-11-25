from fastapi import APIRouter, HTTPException, status
from mysql.connector import errorcode
from mysql.connector.errors import IntegrityError

from backend.app.routers.schemas import (
    Atendimento_interesse,
    Criar_admin,
    Login_admin,
)
from backend.app.service import service_admin


router = APIRouter(prefix="/admin", tags=["admin"])


def _erro_repositorio(resultado, mensagem):
    if isinstance(resultado, Exception):
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=mensagem,
        )
    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Serviço indisponível no momento.",
        )


@router.post("/login", status_code=status.HTTP_200_OK)
def login_admin(dados: Login_admin):
    resultado = service_admin.realizar_login(dados.email, dados.senha)
    _erro_repositorio(resultado, "Erro ao realizar login.")
    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-mail ou senha inválidos.",
        )
    return resultado


@router.post("", status_code=status.HTTP_201_CREATED)
def cadastrar_admin(dados: Criar_admin):
    try:
        id_admin = service_admin.cadastrar_admin(
            nome=dados.nome,
            email=dados.email,
            senha=dados.senha,
        )
    except IntegrityError as error:
        if error.errno == errorcode.ER_DUP_ENTRY:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Já existe um administrador com esse e-mail.",
            ) from error
        raise

    _erro_repositorio(id_admin, "Erro ao cadastrar administrador.")
    return {"id_admin": id_admin}


@router.get("/interesses", status_code=status.HTTP_200_OK)
def listar_interesses():
    resultado = service_admin.listar_interessados()
    _erro_repositorio(resultado, "Erro ao listar interesses.")
    return resultado


@router.get("/interesses/nome/{nome}", status_code=status.HTTP_200_OK)
def buscar_interesse_por_nome(nome: str):
    resultado = service_admin.buscar_interesse_por_nome(nome)
    _erro_repositorio(resultado, "Erro ao buscar interesse.")
    return resultado


@router.get("/interesses/usuario/{id_usuario}", status_code=status.HTTP_200_OK)
def buscar_interesses_por_usuario(id_usuario: int):
    resultado = service_admin.buscar_interesse_por_id_usuario(id_usuario)
    _erro_repositorio(resultado, "Erro ao buscar interesses do usuário.")
    return resultado


@router.post("/atendimentos", status_code=status.HTTP_201_CREATED)
def atender_interesse(dados: Atendimento_interesse):
    resultado = service_admin.atender_interesse(
        id_adm=dados.id_adm,
        id_interessado=dados.id_interessado,
        status_atendimento=dados.status_atendimento,
        resultado=dados.resultado,
    )
    _erro_repositorio(resultado, "Erro ao registrar atendimento.")
    return {"id_atendimento": resultado}


@router.get("/atendimentos", status_code=status.HTTP_200_OK)
def listar_atendimentos():
    resultado = service_admin.listar_atendimentos()
    _erro_repositorio(resultado, "Erro ao listar atendimentos.")
    return resultado


@router.get("/atendimentos/status/{status_atendimento}", status_code=status.HTTP_200_OK)
def buscar_atendimentos_por_status(status_atendimento: str):
    resultado = service_admin.buscar_atendimentos_por_status(status_atendimento)
    _erro_repositorio(resultado, "Erro ao buscar atendimentos por status.")
    return resultado


@router.get("/atendimentos/admin/{id_adm}", status_code=status.HTTP_200_OK)
def buscar_atendimentos_por_admin(id_adm: int):
    resultado = service_admin.buscar_atendimentos_por_admin(id_adm)
    _erro_repositorio(resultado, "Erro ao buscar atendimentos do administrador.")
    return resultado


@router.get(
    "/atendimentos/admin/{id_adm}/status/{status_atendimento}",
    status_code=status.HTTP_200_OK,
)
def buscar_atendimentos_por_admin_e_status(
    id_adm: int,
    status_atendimento: str,
):
    resultado = service_admin.buscar_atendimentos_por_admin_e_status(
        id_adm,
        status_atendimento,
    )
    _erro_repositorio(resultado, "Erro ao buscar atendimentos.")
    return resultado
