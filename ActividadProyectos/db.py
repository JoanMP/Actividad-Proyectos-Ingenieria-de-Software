from pathlib import Path
import sqlite3
#YYYY-MM-DD HH:MM:SS formato que debo seguir para recordarlo
#primero obtenemos el path del directorio a partir del path del archivo
RUTA_BD = Path(__file__).resolve().parent / "cazachollos.db"


class Usuario:
    def __init__(self, id_usuario: int, rol: str, nombre_de_usuario: str, email: str, telefono: str):
        self.id_usuario = id_usuario
        self.rol = rol
        self.nombre_de_usuario = nombre_de_usuario
        self.email = email
        self.telefono = telefono

def conectarBD():
    conexionBD = sqlite3.connect(RUTA_BD)
    conexionBD.execute("PRAGMA foreign_keys = ON;") # ejecuta con restricciones de claves foraneas activadas.
    conexionBD.row_factory = sqlite3.Row
    return conexionBD


def loginUsuario(nombre_de_usuario: str, contrasena: str):
    sqlQuery = """

               SELECT id_usuario, nombre_de_usuario, rol, email, telefono
               FROM Usuario
               WHERE nombre_de_usuario = ? AND contrasena = ? \
               """

    conexionBD = conectarBD()
    cursor = conexionBD.execute(sqlQuery, (nombre_de_usuario.strip(), contrasena))
    fila = cursor.fetchone()
    conexionBD.close()
    if fila is None:
        print("Usuario o contraseña incorrectos.")
        return None

    print("Usuario y contraseña correctos.")
    return Usuario(id_usuario=fila["id_usuario"], rol=fila["rol"], nombre_de_usuario=fila["nombre_de_usuario"], email=fila["email"], telefono=fila["telefono"])

def leer_factorChollo(id_usuario: int):
    sqlQuery = """
    SELECT factor_chollo
        FROM Preferencias_usuario
        WHERE id_usuario = ?
    """
    conexionBD = conectarBD()
    cursor = conexionBD.execute(sqlQuery, (id_usuario,))
    fila = cursor.fetchone()
    conexionBD.close()

    if fila is None:
        return None

    return fila["factor_chollo"]


def actualizar_factorChollo(id_usuario: int, nuevo_factor: float):
    sqlQuery = """
    UPDATE Preferencias_usuario
        SET factor_chollo = ?
        WHERE id_usuario = ?
    """
    conexionBD = conectarBD()
    conexionBD.execute(sqlQuery, (nuevo_factor, id_usuario))
    conexionBD.commit()
    conexionBD.close()