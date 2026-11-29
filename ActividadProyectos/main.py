# This is a sample Python script.
import db
import init_db



# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    #init_db.crear_BD()
    db.loginUsuario("admin_chollos","Clave0")
    db.actualizar_factor_chollo(1, 0.12)
    db.leer_factorChollo(1)
# See PyCharm help at https://www.jetbrains.com/help/pycharm/
