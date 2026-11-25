from fastapi import APIRouter, HTTPException, status
from mysql.connector import errorcode
from mysql.connector.errors import IntegrityError

from backend.app.routers.schemas import Atualizar_usuario, Criar_usuario, Envia_interesse
from backend.app.service import service_clientes

router = APIRouter(prefix="/usuarios", tags=["usuarios"])


@router.post("", status_code=status.HTTP_201_CREATED)
def cadastrar_usuario(usuario: Criar_usuario):
    try:
        id_usuario = service_clientes.cadastrar_usuario(
            nome=usuario.nome,
            email=usuario.email,
            preferencias=usuario.preferencias,
            telefone=usuario.telefone,
        )
    except IntegrityError as error:
        if error.errno == errorcode.ER_DUP_ENTRY:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Já existe um usuário cadastrado com esse e-mail.",
            ) from error
        raise

    return {"id_usuario": id_usuario}


@router.post("/interesses", status_code=status.HTTP_201_CREATED)
def envia_interesse(interesse: Envia_interesse):
    resultado = service_clientes.enviar_interesse(
        id_usuario=interesse.id_usuario,
        descricao=interesse.descricao,
    )
    if isinstance(resultado, Exception):
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro ao enviar o interesse.",
        )
    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Não foi possível enviar o interesse.",
        )
    return {"enviado": True}


@router.delete("/interesses/{id_interessado}", status_code=status.HTTP_204_NO_CONTENT)
def deleta_interesse(id_interessado: int):
    resultado = service_clientes.deletar_interesse(id_interessado)
    if isinstance(resultado, Exception):
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro ao remover o interesse.",
        )
    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Não foi possível remover o interesse.",
        )
    if resultado is False:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Interesse não encontrado.",
        )
    return None


@router.delete("/{id_usuario}", status_code=status.HTTP_204_NO_CONTENT)
def deleta_perfil(id_usuario: int):
    resultado = service_clientes.deletar_usuario(id_usuario)
    if isinstance(resultado, Exception):
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro ao remover o perfil.",
        )
    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Não foi possível remover o perfil.",
        )
    if resultado is False:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado.",
        )
    return None


@router.get("/interesses/{id_interessado}", status_code=status.HTTP_200_OK)
def checa_interesse(id_interessado: int):
    resultado = service_clientes.checar_interesse(id_interessado)
    if isinstance(resultado, Exception):
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro ao consultar o interesse.",
        )
    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Não foi possível consultar o interesse.",
        )
    return {"existe": resultado}


@router.get("/{id_usuario}/interesses", status_code=status.HTTP_200_OK)
def lista_interesses(id_usuario: int):
    resultado = service_clientes.listar_interesses(id_usuario)
    if isinstance(resultado, Exception):
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro ao listar os interesses.",
        )
    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Não foi possível listar os interesses.",
        )
    return resultado


@router.put("/{id_usuario}", status_code=status.HTTP_200_OK)
def atualiza_contato(id_usuario: int, usuario: Atualizar_usuario):
    resultado = service_clientes.atualizar_usuario(
        id=id_usuario,
        nome=usuario.nome,
        email=usuario.email,
        preferencias=usuario.preferencias,
        telefone=usuario.telefone,
    )
    if isinstance(resultado, Exception):
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro ao atualizar o contato.",
        )
    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Não foi possível atualizar o contato.",
        )
    if resultado is False:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado.",
        )
    return {"atualizado": True}
