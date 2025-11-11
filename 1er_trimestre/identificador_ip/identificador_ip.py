import sys

def comprobar_ip_estructura(ip: str) -> bool:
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
    octetos = ip.split(".")
    posicion_octeto = 1
    for octeto in octetos:
        if int(octeto) < 0 or int(octeto) > 255:
            print(f"En la IP {ip}, el octeto en la posicion {posicion_octeto} esta fuera de rango")
            return False
        posicion_octeto += 1
    return True

def procesamiento_ip(ip: str) -> str:
    octetos = ip.split(".")
    if int(octetos[0]) <= 127:
        return "Clase A"
    elif int(octetos[0]) <= 191:
        return "Clase B"
    elif int(octetos[0]) <= 223:
        return "Clase C"
    elif int(octetos[0]) <= 239:
        return "Clase D"
    else:
        return "Clase E"

def mostrar_resultado(ip: str, clase: str):
    print(f"La IP {ip} pertenece a la clase {clase}")

def main(ip) -> None:
    seguir = False
    seguir = comprobar_ip_estructura(ip)
    if seguir:
        seguir = comprobar_ip_rango(ip)
        if seguir:
            clase_ip = procesamiento_ip(ip)
            mostrar_resultado(ip, clase_ip)

if __name__ == "__main__":
    if len(sys.argv) == 2:
        ip_argumento = sys.argv[1]
        main(ip_argumento)
    else:
        print('Argumentos incorrectos.')
        print('Uso: python3 identificador_ip.py <ip>')
        print('Ejemplo: python3 identificador_ip.py 192.168.1.1')