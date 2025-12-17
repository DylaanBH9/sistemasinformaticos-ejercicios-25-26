import sys
import hashlib
import time

def comprobar_longitud(longitud_contrasena):
    if longitud_contrasena.isdigit():
        return True
    else:
        return False

def comprobar_hash(hash):
    if len(hash) == 64:
        return True
    else:
        return False

def crear_conjunto_caracteres():
    minusculas = "abcdefghijklmnñopqrstuvwxyz"
    mayusculas = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
    numeros = "0123456789"
    simbolos = "!@#$%&/()="

    return minusculas + mayusculas + numeros + simbolos


def encontrar_contrasena(prefijo, longitud, conjunto_caracteres, hash_objetivo):
    if len(prefijo) >= longitud:
        return None

    for caracter in conjunto_caracteres:
        intento_contrasena = prefijo + caracter

        if len(intento_contrasena) == longitud:
            contrasena_codificada = intento_contrasena.encode('utf-8')
            contrasena_hasheada = hashlib.sha256(contrasena_codificada).hexdigest()
            if contrasena_hasheada == hash_objetivo:
                return intento_contrasena

        contrasena_encontrada = encontrar_contrasena(intento_contrasena, longitud, conjunto_caracteres, hash_objetivo)

        if contrasena_encontrada:
            return contrasena_encontrada

    return None

def mensaje_comienzo(hash_objetivo, longitud, tamano_conjunto):
    print("CONTRASEÑA FUERZA BRUTA")
    print(f"- HASH A ENCONTRAR: {hash_objetivo[:20]}...")
    print(f"- LONGITUD PALABRA: {longitud}")
    print(f"- TAMAÑO CONJUNTO PALABRAS: {tamano_conjunto}")
    print("-------------------------")


def mensaje_final(contrasena_encontrada, longitud, tiempo_ejecucion):
    if contrasena_encontrada:
        print(f"\n- EXITO: Contraseña encontrada! -> {contrasena_encontrada}")
    else:
        print(f"\n- ERROR: La contraseña de longitud {longitud} no fue encontrada.")

    print(f"- Tiempo total: {tiempo_ejecucion:.2f} segundos")


def main():
    if len(sys.argv) == 3:
        longitud_contrasena = sys.argv[1]
        hash_encontrar = sys.argv[2]
        if comprobar_longitud(longitud_contrasena):
            longitud_contrasena = int(longitud_contrasena)
            if comprobar_hash(hash_encontrar):
                conjunto_caracteres = crear_conjunto_caracteres()

                mensaje_comienzo(hash_encontrar, longitud_contrasena, len(conjunto_caracteres))

                tiempo_inicio = time.perf_counter()
                contrasena_encontrada = encontrar_contrasena("", longitud_contrasena, conjunto_caracteres, hash_encontrar)
                tiempo_final = time.perf_counter()

                tiempo_total = tiempo_final - tiempo_inicio

                mensaje_final(contrasena_encontrada, longitud_contrasena, tiempo_total)

            else:
                print(f"Error: El hash {hash_encontrar[:20]}... introducido es incorrecto")
        else:
            print(f"Error: La longitud {longitud_contrasena} introducida no es un digito")
    else:
        print("Argumentos incorrectos.")
        print(f"Uso: python3 {sys.argv[0]} <longitud> <hash>")
        print("Ejemplos:")
        print(f"  python3 {sys.argv[0]} 4 7c9e7c1494b2684ab7c19d6aff737e460fa9e98d5a234da1310c97ddf5691834")


if __name__ == "__main__":
    main()