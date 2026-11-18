import bcrypt

from backend.app.repositories import repositorio_clientes


def cadastrar_usuario(nome, email, senha, preferencias, telefone):
    senha_hash = bcrypt.hashpw(senha.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    return repositorio_clientes.cria_cliente(
        nome=nome,
        email=email,
        telefone=telefone,
        senha_hash=senha_hash,
        preferencias=preferencias,
    )

def atualizar_usuario(id, nome, email, preferencias, telefone):
    return repositorio_clientes.atualiza_cliente(
        id=id,
        nome=nome,
        email=email,
        preferencias=preferencias,
        telefone=telefone,
    )


def deletar_usuario(id):
    return repositorio_clientes.deleta_usuario(id)


def enviar_interesse(id_usuario, descricao):
    return repositorio_clientes.envia_interesse(
        id_usuario=id_usuario,
        descricao=descricao,
    )


def deletar_interesse(id_interessado):
    return repositorio_clientes.deleta_interesse(id_interessado)


def checar_interesse(id_interessado):
    return repositorio_clientes.checa_interesse(id_interessado)


def listar_interesses(id_usuario):
    return repositorio_clientes.lista_interesses(id_usuario)

