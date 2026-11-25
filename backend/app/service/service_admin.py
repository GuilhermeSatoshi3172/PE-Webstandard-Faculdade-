import bcrypt

from backend.app.repositories import repositorio_admin, reposirorio_global


def cadastrar_admin(nome, email, senha):
    senha_hash = bcrypt.hashpw(
        senha.encode("utf-8"),
        bcrypt.gensalt(),
    ).decode("utf-8")
    return repositorio_admin.cadastra_admin(
        nome=nome,
        email=email,
        senha_hash=senha_hash,
    )


def realizar_login(email, senha):
    admin = reposirorio_global.realiza_login(email, senha)
    if not isinstance(admin, dict) or not admin:
        return admin

    senha_hash = admin.get("senha_hash")
    if not senha_hash:
        return None

    try:
        senha_valida = bcrypt.checkpw(
            senha.encode("utf-8"),
            senha_hash.encode("utf-8"),
        )
    except (TypeError, ValueError):
        return None

    if not senha_valida:
        return None

    return {
        "id": admin["id"],
        "nome": admin["nome"],
        "email": admin["email"],
        "id_tipo_usuario": admin["id_tipo_usuario"],
    }


def listar_interessados():
    return repositorio_admin.lista_interessados()


def listar_atendimentos():
    return repositorio_admin.lista_atendimentos()


def atender_interesse(id_adm, id_interessado, status_atendimento, resultado):
    return repositorio_admin.atualiza_interesse(
        id_adm=id_adm,
        id_interessado=id_interessado,
        status_atendimento=status_atendimento,
        resultado=resultado,
    )


def buscar_interesse_por_nome(nome):
    return repositorio_admin.busca_interesse_por_nome(nome)


def buscar_interesse_por_id_usuario(id_usuario):
    return repositorio_admin.busca_interessados_por_id(id_usuario)


def buscar_atendimentos_por_status(status_atendimento):
    return repositorio_admin.busca_atendimentos_por_status(status_atendimento)


def buscar_atendimentos_por_admin_e_status(id_adm, status_atendimento):
    return repositorio_admin.busca_atendimentos_por_id_e_status(
        id_adm,
        status_atendimento,
    )


def buscar_atendimentos_por_admin(id_adm):
    return repositorio_admin.busca_atendimentos_idAdm(id_adm)
