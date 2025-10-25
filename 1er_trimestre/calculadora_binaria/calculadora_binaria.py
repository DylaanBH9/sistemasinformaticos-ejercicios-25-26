import sys

def comprobar_entrada(b1: str, b2: str):
    bit1_correcto_longitud = (len(b1) <= 8)
    bit1_correcto_numero = b1.isdigit() and set(b1).issubset({"0", "1"})
    if not (bit1_correcto_longitud):
        print("El primer bit tiene que ser de 8 digitos o menos de 8 digitos.")
        uso_incorrecto()
    if not (bit1_correcto_numero):
        print("El primer bit tiene que estar formado por 8 digitos de '0' y '1'.")
        uso_incorrecto()

    bit2_correcto_longitud = (len(b2) <= 8)
    bit2_correcto_numero = b2.isdigit() and set(b2).issubset({"0", "1"})
    if not (bit2_correcto_longitud):
        print("El segundo bit tiene que ser de 8 digitos o menos de 8 digitos.")
        uso_incorrecto()
    if not (bit2_correcto_numero):
        print("El segundo bit tiene que estar formado por 8 digitos de '0' y '1'.")
        uso_incorrecto()

    bit1_correcto = bit1_correcto_longitud and bit1_correcto_numero
    bit2_correcto = bit2_correcto_longitud and bit2_correcto_numero
    if (bit1_correcto) and (bit2_correcto):
        return True

def uso_incorrecto():
    print('Uso uso_incorrecto. La estructura correcta es: python calculadora_binaria.py <bit_1> (<+ o ->) <bit_2>')
    print('Por ejemplo: python calculadora_binaria.py 1011 + 100')

def sumar_bits(b1, b2, resultado):
    longitud = len(b1)
    acarreo_actual = 0
    for bit in range(longitud - 1, -1, -1):
        bit1_num = int(b1[bit])
        bit2_num = int(b2[bit])
        if acarreo_actual == 0:
            if bit1_num == 0 and bit2_num == 0:
                resultado.insert(0, "0")
                acarreo_actual = 0
            elif (bit1_num == 1 and bit2_num == 0) or (bit1_num == 0 and bit2_num == 1):
                resultado.insert(0, "1")
                acarreo_actual = 0
            elif bit1_num == 1 and bit2_num == 1:
                resultado.insert(0, "0")
                acarreo_actual = 1
        else:
            if bit1_num == 0 and bit2_num == 0:
                resultado.insert(0, "1")
                acarreo_actual = 0
            elif (bit1_num == 1 and bit2_num == 0) or (bit1_num == 0 and bit2_num == 1):
                resultado.insert(0, "0")
                acarreo_actual = 1
            elif bit1_num == 1 and bit2_num == 1:
                resultado.insert(0, "1")
                acarreo_actual = 1
    return acarreo_actual


def restar_bits(b1_resta, b2_resta, resultado):
    longitud = len(b1_resta)
    prestamo = 0
    for bit in range(longitud - 1, -1, -1):
        bit1_num = int(b1_resta[bit])
        bit2_num = int(b2_resta[bit])
        diferencia = bit1_num - bit2_num - prestamo
        if diferencia == 1:
            resultado.insert(0, "1")
            prestamo = 0
        elif diferencia == 0:
            resultado.insert(0, "0")
            prestamo = 0
        elif diferencia == -1:
            resultado.insert(0, "1")
            prestamo = 1
        elif diferencia == -2:
            resultado.insert(0, "0")
            prestamo = 1

def mostrar_resultado_suma(b1: str, b2: str):
    resultado_suma = []
    b1_lista = list(b1.zfill(8))
    b2_lista = list(b2.zfill(8))
    acarreo = sumar_bits(b1_lista, b2_lista, resultado_suma)
    if acarreo == 1:
        resultado_suma.insert(0, "1")
        b1_lista.insert(0, "0")
        b2_lista.insert(0, "0")

    print("\n             RESULTADO DE LA SUMA            ")
    print("---------------------------------------------")
    print(f"{b1_lista}")
    print("+")
    print(f"{b2_lista}")
    print("---------------------------------------------")
    print(f"{resultado_suma}")

def mostrar_resultado_resta(b1: str, b2: str):
    resultado_resta = []
    b1_lista = list(b1.zfill(8))
    b2_lista = list(b2.zfill(8))
    if int(b1, 2) < int(b2, 2):
        print("             RESULTADO DE LA RESTA           ")
        print(f"--------------------------------------------")
        print("El segundo bit no puede ser mayor que el primero.")
    else:
        restar_bits(b1_lista, b2_lista, resultado_resta)
        print("\n             RESULTADO DE LA RESTA            ")
        print("---------------------------------------------")
        print(f"{b1_lista}")
        print("-")
        print(f"{b2_lista}")
        print("---------------------------------------------")
        print(f"{resultado_resta}")

if __name__ == "__main__":
    if len(sys.argv) > 3:
        if sys.argv[2] in "+-":
            archivo, b1, simbolo, b2 = sys.argv
            ok = comprobar_entrada(b1, b2)
            if ok:
                if sys.argv[2] == "+":
                    mostrar_resultado_suma(b1, b2)
                elif sys.argv[2] == "-":
                    mostrar_resultado_resta(b1, b2)
                else:
                    ok = comprobar_entrada(b1, b2)
                    if ok:
                        mostrar_resultado_suma(b1, b2)
                        mostrar_resultado_resta(b1, b2)
    elif len(sys.argv) == 3:
            archivo, b1, b2 = sys.argv
            ok = comprobar_entrada(b1 ,b2)
            if ok:
                mostrar_resultado_suma(b1, b2)
                mostrar_resultado_resta(b1, b2)

    else:
        uso_incorrecto()