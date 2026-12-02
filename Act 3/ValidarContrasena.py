# Programa 9: Contraseña
password_guardada = "Python123"

password_usuario = input("Ingresa la contraseña: ")

if password_usuario.lower() == password_guardada.lower():
    print("Contraseña correcta")
else:
    print("Contraseña incorrecta")