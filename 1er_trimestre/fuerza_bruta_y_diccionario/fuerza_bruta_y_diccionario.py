import zipfile
import zlib
import itertools
import os
import time


def ataque_fuerza_bruta(zip_diccionario):
    conjunto = "abcdefghijklmnñopqrstuvwxyzABCDEFGHIJKLMNÑOPQRSTUVWXYZ0123456789"
    longitud = 4

    print(f"FUERZA BRUTA : {zip_diccionario} ---")

    if not os.path.exists(zip_diccionario):
        print("No existe el archivo.")
        return None

    inicio = time.time()
    intentos = 0

    try:
        with zipfile.ZipFile(zip_diccionario) as zip_diccionario:
            primer_archivo = zip_diccionario.namelist()[0]

            for combo in itertools.product(conjunto, repeat=longitud):
                contrasena = "".join(combo)
                intentos += 1

                try:
                    with zip_diccionario.open(primer_archivo, 'r', pwd=contrasena.encode('utf-8')) as archivo:
                        archivo.read(1)

                    fin = time.time()
                    print(f"\nContraseña encontrada: {contrasena}")
                    print(f"Tiempo: {fin - inicio:.2f}s")

                    zip_diccionario.extractall(pwd=contrasena.encode('utf-8'))
                    return contrasena

                except (RuntimeError, zipfile.BadZipFile, zlib.error):
                    pass
                except KeyboardInterrupt:
                    exit()

                if intentos % 100000 == 0:
                    print(f"Probando... {contrasena} (Intento {intentos})")

    except Exception as e:
        print(f"Error grave: {e}")

    print(f"\nSe probaron todas las combinaciones posibles ({intentos}) y no se encontró la clave.")
    return None


def ataque_diccionario(zip_compress, txt_diccionario):
    print(f"\nDICCIONARIO: {zip_compress}")

    if not os.path.exists(txt_diccionario):
        return None

    with open(txt_diccionario, 'r', encoding='utf-8', errors='ignore') as diccionario:
        with zipfile.ZipFile(zip_compress) as zip_compress:
            primer_archivo = zip_compress.namelist()[0]
            for linea in diccionario:
                contrasena = linea.strip()
                try:
                    with zip_compress.open(primer_archivo, 'r', pwd=contrasena.encode('utf-8')) as archivo:
                        archivo.read(1)

                    print(f"Contraseña encontrada: {contrasena}")
                    zip_compress.extractall(pwd=contrasena.encode('utf-8'))
                    return contrasena
                except:
                    pass

    print(f"\nSe probaron todas las contraseñas del diccionario y no se encontró la clave.")
    return None


if __name__ == "__main__":
    clave1 = ataque_fuerza_bruta("diccionario.zip")

    if clave1:
        ataque_diccionario("compress.zip", "diccionario.txt")