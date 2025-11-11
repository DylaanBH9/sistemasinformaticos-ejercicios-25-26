import sys
import subprocess

def obtener_parametro_ping(so_usuario: str) -> str | bool:
    """
    Determina el parámetro que indica cuantas veces se mandan paquetes para el comando ping basado en el SO.

    Args:
        so_usuario (str): El sistema operativo indicado por el usuario ('windows', 'linux').

    Returns:
        str: '-n' para Windows, '-c' para otros sistemas (Linux, macOS).
    """
    if so_usuario.lower() == 'windows':
        return '-n'
    elif so_usuario.lower() == 'linux' or so_usuario.lower() == 'macos':
        return '-c'
    else:
        return False

def comprobar_ip_estructura(ip: str) -> bool:
    """
    Se encarga de comprobar si la estructura de la IP es válida.

    Args:
        ip (str): La dirección IP a comprobar.

    Returns:
        bool: True si la estructura de la IP es válida, False en caso contrario.
    """
    octetos = ip.split(".")
    posicion_octeto = 1
    if len(octetos) != 4:
        print("Longitud incorrecta de la ip. Debe tener solo cuatro octetos. Ej: 192.168.1.1")
        return False
    for octeto in octetos:
        if not octeto.isdigit():
            print(f"En la IP {ip}, el octeto en la posicion {posicion_octeto} no contiene solo digitos")
            return False
        posicion_octeto += 1
    return True

def comprobar_ip_rango(ip: str) -> bool:
    """
    Se encarga de comprobar si el rango de la IP es válida.

    Args:
        ip (str): La dirección IP a comprobar.

    Returns:
        bool: True si el rango de la IP es válida, False en caso contrario.
    """
    octetos = ip.split(".")
    posicion_octeto = 1
    for octeto in octetos:
        if int(octeto) < 0 or int(octeto) > 255:
            print(f"En la IP {ip}, el octeto en la posicion {posicion_octeto} esta fuera de rango")
            return False
        posicion_octeto += 1
    return True

def comprobar_conectividad(ip: str, parametro_ping: str) -> bool:
    """
    Ejecuta el comando ping para un host, sin mostrar la salida, y devuelve
    si el host respondió.

    Args:
        ip (str): La dirección IP a comprobar.
        parametro_ping (str): El parámetro a usar para limitar a un paquete ('-n' o '-c').

    Returns:
        bool: True si el host responde al ping, False en caso contrario.
    """
    comando = ['ping', parametro_ping, '1', ip]

    print("Trabajando, por favor espera...")

    try:
        resultado = subprocess.run(
            comando,
            stdout=subprocess.DEVNULL, # Para que no salga el comando ping por la terminal.
            stderr=subprocess.DEVNULL # Para que no salgan los errores relacionados con el comando por terminal.
        )
        return resultado.returncode == 0 # Si el código de retorno es 0 (es decir ping a funcionado) devuelve True, False si no.
    except FileNotFoundError:
        # Esto ocurre si el comando 'ping' no existe en el sistema.
        print("Error: El comando 'ping' no se pudo encontrar.")
        return False


def main() -> None:
    """
    Función principal que llama al resto de funciones.
    """
    if len(sys.argv) == 3:
        sistema_operativo = sys.argv[1]
        ip = sys.argv[2]

        parametro = obtener_parametro_ping(sistema_operativo)

        if parametro:
            if comprobar_ip_estructura(ip):
                if comprobar_ip_rango(ip):
                    if comprobar_conectividad(ip, parametro):
                        print(f"Éxito: La máquina '{ip}' está en la red.")
                    else:
                        print(f"Fallo: La máquina '{ip}' no está accesible.")
        else:
            print(f"Sistema operativo '{sistema_operativo}' no reconocido. Usa 'windows', 'linux' o 'macos'.")
    else:
        print("Argumentos incorrectos.")
        print(f"Uso: python3 {sys.argv[0]} <windows|linux> <ip>")
        print("Ejemplos:")
        print(f"  python3 {sys.argv[0]} windows 8.8.8.8")
        print(f"  python3 {sys.argv[0]} linux 8.8.8.8")


if __name__ == "__main__":
    main()