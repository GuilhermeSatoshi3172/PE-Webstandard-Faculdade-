from backend.database import conectar


def realiza_login(email, senha_hash=None):
    connection = conectar()

    if connection is None:
        return None

    cursor = None
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
        SELECT a.id, a.nome, a.email, a.senha_hash, a.id_tipo_usuario
        FROM admin a
        WHERE a.email = %s
        """, (email,))

        resultado = cursor.fetchone()
        return resultado
    
    except Exception as e:
        print(f"Erro ao realizar login: {e}")
        return e

    finally:
        cursor.close()
        connection.close()


def verifica_email_existente(email):
    connection = conectar()

    if connection is None:
        return None

    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute("""
        SELECT COUNT(*)
        FROM admin
        WHERE email = %s
        """, (email,))

        resultado = cursor.fetchone()[0]
        return resultado > 0
    
    except Exception as e:
        print(f"Erro ao verificar email existente: {e}")
        return e

    finally:
        cursor.close()
        connection.close()


def busca_usuarios_por_id(id_usuario):
    connection = conectar()

    if connection is None:
        return None

    cursor = None
    try:
        cursor = connection.cursor()
        cursor.execute("""
        SELECT * FROM usuarios
        WHERE id = %s
        """, (id_usuario,))

        resultado = cursor.fetchone()
        return resultado
    
    except Exception as e:
        print(f"Erro ao buscar usuário por id: {e}")
        return e

    finally:
        cursor.close()
        connection.close()