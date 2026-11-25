from backend.database import conectar

def cadastra_admin(email, nome, senha_hash):
    connection = conectar()

    if connection is None:
        return None

    cursor = None
    id_tipo = 1  # Tipo de usuário para admin
    try:
        cursor = connection.cursor()
        cursor.execute("""
        INSERT INTO admin (email, nome, senha_hash, id_tipo_usuario)
        VALUES (%s, %s, %s, %s)
        """, (email, nome, senha_hash, id_tipo))

        id_admin = cursor.lastrowid
        connection.commit()
        return id_admin
    except Exception as e:
        print(f"Erro ao cadastrar admin: {e}")
        connection.rollback()
        return e

    finally:
        cursor.close()
        connection.close()


def lista_interessados():
    connection = conectar()

    if connection is None:
        return None

    cursor = None
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
        SELECT * FROM interessados
        """)

        resultado = cursor.fetchall()
        return resultado
    
    except Exception as e:
        print(f"Erro ao listar interessados: {e}")
        return e

    finally:
        cursor.close()
        connection.close()


def lista_atendimentos():
    connection = conectar()

    if connection is None:
        return None

    cursor = None
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
        SELECT * FROM atendimento
        """)

        resultado = cursor.fetchall()
        return resultado
    
    except Exception as e:
        print(f"Erro ao listar atendimentos: {e}")
        return e

    finally:
        cursor.close()
        connection.close()


def atualiza_interesse(id_adm, id_interessado, status_atendimento, resultado):
    connection = conectar()

    if connection is None:
        return None

    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute("""
        INSERT INTO atendimento (id_adm, id_interessado, status_atendimento, resultado)
        VALUES (%s, %s, %s, %s)
        """, (id_adm, id_interessado, status_atendimento, resultado))

        id_atendimento = cursor.lastrowid

        connection.commit()
        return id_atendimento
    
    except Exception as e:
        print(f"Erro ao atualizar interesse: {e}")
        connection.rollback()
        return e

    finally:
        cursor.close()
        connection.close()


def busca_interesse_por_nome(nome):
    connection = conectar()

    if connection is None:
        return None

    cursor = None
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
        SELECT * FROM interessados
        JOIN usuarios ON usuarios.id = interessados.id_usuario
        WHERE usuarios.nome = %s
        """, (nome,))

        resultado = cursor.fetchall()
        return resultado
    
    except Exception as e:
        print(f"Erro ao buscar interessado por nome: {e}")
        return e

    finally:
        cursor.close()
        connection.close()


def busca_interessados_por_id(id_usuario):
    connection = conectar()

    if connection is None:
        return None

    cursor = None
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
        SELECT * FROM interessados
        WHERE id_usuario = %s
        """, (id_usuario,))
        return cursor.fetchall()
    
    except Exception as e:
        print(f"Erro ao buscar interessado: {e}")
        return e

    finally:
        cursor.close()
        connection.close()


def busca_atendimentos_por_status(status):
    connection = conectar()

    if connection is None:
        return None

    cursor = None
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
        SELECT * FROM atendimento
        WHERE status_atendimento = %s
        """, (status,))

        resultado = cursor.fetchall()
        return resultado
    
    except Exception as e:
        print(f"Erro ao buscar atendimentos por status: {e}")
        return e

    finally:
        cursor.close()
        connection.close()


def busca_atendimentos_por_id_e_status(id_adm, status):
    connection = conectar()

    if connection is None:
        return None

    cursor = None
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
        SELECT * FROM atendimento   
        WHERE id_adm = %s AND status_atendimento = %s
        """, (id_adm, status))

        resultado = cursor.fetchall()
        return resultado
    
    except Exception as e:
        print(f"Erro ao buscar atendimentos por id e status: {e}")
        return e

    finally:
        cursor.close()
        connection.close()


def busca_atendimentos_idAdm(id_adm):
    connection = conectar()

    if connection is None:
        return None

    cursor = None
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
        SELECT * FROM atendimento
        WHERE id_adm = %s
        """, (id_adm,))

        resultado = cursor.fetchall()
        return resultado
    
    except Exception as e:
        print(f"Erro ao buscar atendimentos por id do admin: {e}")
        return e

    finally:
        cursor.close()
        connection.close()


