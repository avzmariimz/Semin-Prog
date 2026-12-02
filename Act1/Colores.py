# ANSI color codes actualizados
AMARILLO = '\033[93m'  # Amarillo brillante
MAGENTA = '\033[95m'   # Magenta brillante
AZUL = '\033[94m'      # Azul brillante
BLANCO = '\033[97m'    # Blanco brillante
RESET = '\033[0m'

# Pedir dos mensajes
print("Introduzca primer mensaje:")
msg1 = input()
print("Introduzca segundo mensaje:")
msg2 = input()

# Colores diferentes por mensaje
print(AMARILLO + "Mensaje 1 (con +):\n" + msg1 + RESET)
print(MAGENTA + f"Mensaje 2 (f-string):\n{msg2}" + RESET)
print(AZUL + "Ambos (.format):\n{}, {}".format(msg1, msg2) + RESET)
print(BLANCO + "¡Listo!" + RESET)
print("Color original.")