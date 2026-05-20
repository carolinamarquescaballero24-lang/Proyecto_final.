# SKYTRAVEL - SISTEMA DE SEGURIDAD
codigo_acceso = "SKY2026"
intentos = 3
print("===== SKYTRAVEL =====")
print("Sistema de reservas y control interno")
print("Acceso para trabajadores")
contraseña = input("Ingrese la contraseña: ").strip()
while contraseña != codigo_acceso:
    intentos = intentos - 1
    print("Contraseña incorrecta")
    if intentos == 0:
        print("Sistema bloqueado")
        break
    print("Intentos restantes:", intentos)
    contraseña = input("Ingrese nuevamente la contraseña: ").strip()
if contraseña == codigo_acceso:
    print("Acceso autorizado")
    print("Bienvenido a SKYTRAVEL")