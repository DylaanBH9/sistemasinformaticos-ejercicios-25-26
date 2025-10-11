from sys import argv

def comprobar_input():
	while True:
		b1 = input("¿Cual quieres que sea el primer bit? (Maximo 8 bits): ")
		bit1_correcto = (len(b1) <= 8 and b1.isdigit() and set(b1).issubset({"0", "1"}))
		
		if (bit1_correcto):
			print("El primer bit es correcto")
			
			b2 = input("¿Cual quieres que sea el segundo bit? (Maximo 8 bits): ")
			bit2_correcto = (len(b2) <= 8 and b2.isdigit() and set(b2).issubset({"0", "1"}))
			
			if (bit2_correcto):	
				print("El segundo bit es correcto")
			else:
				print("El segundo bit es INCORRECTO")
				
		else:
			print("El primer bit es INCORRECTO")
			
		if (bit1_correcto) and (bit2_correcto):
			return (b1, b2)

def sumar_bits(b1, b2, resultado):
	longitud = len(b1)
	acarreo_actual = 0
	for i in range(longitud - 1, -1, -1):
		bit1_num = int(b1[i])
		bit2_num = int(b2[i])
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
	
def restar_bits(b1, b2, resultado):
	longitud = len(b1)
	acarreo_actual = 0
	for i in range(longitud - 1, -1, -1):
		bit1_num = int(b1[i])
		bit2_num = int(b2[i])
		if acarreo_actual == 0:
			if bit1_num == 0 and bit2_num == 0:
				resultado.insert(0, "0")
				acarreo_actual = 0
			elif (bit1_num == 1 and bit2_num == 0):
				resultado.insert(0, "1")
				acarreo_actual = 0
			elif (bit1_num == 0 and bit2_num == 1):
				resultado.insert(0, "1")
				acarreo_actual = 1
			elif bit1_num == 1 and bit2_num == 1:
				resultado.insert(0, "0")
				acarreo_actual = 0
		else:
			if bit1_num == 0 and bit2_num == 0:
				resultado.insert(0, "1")
				acarreo_actual = 1
			elif (bit1_num == 1 and bit2_num == 0):
				resultado.insert(0, "0")
				acarreo_actual = 1
			elif (bit1_num == 0 and bit2_num == 1):
				resultado.insert(0, "0")
				acarreo_actual = 0
			elif bit1_num == 1 and bit2_num == 1:
				resultado.insert(0, "1")
				acarreo_actual = 1
	return acarreo_actual
		
if __name__ == "__main__":
	resultado_suma =  []
	b1, b2 = comprobar_input()
	b1_lista = list(b1.zfill(8))
	b2_lista = list(b2.zfill(8))		
	
	acarreo_final_suma = sumar_bits(b1_lista, b2_lista, resultado_suma)
		
	if acarreo_final_suma == 1:
		resultado_suma.insert(0, "1")
		b1_lista = list(b1.zfill(9))
		b2_lista = list(b2.zfill(9))
		
	print(f"             RESULTADO DE LA SUMA            ")
	print(f"---------------------------------------------")
	print(f"{b1_lista}")
	print(f"+")
	print(f"{b2_lista}")
	print(f"---------------------------------------------")
	print(f"{resultado_suma}")
	
	if int(b1, 2) < int(b2, 2):
		print("             RESULTADO DE LA RESTA           ")
		print(f"--------------------------------------------")
		print("No se puede realizar la resta porque el segundo bit es mayor que el primero.")
	else:
		resultado_resta = []
		b1_lista_resta = list(b1.zfill(9))
		b2_lista_resta = list(b2.zfill(9))

		restar_bits(b1_lista_resta, b2_lista_resta, resultado_resta)
		resultado_resta.insert(0, "0")

		print(f"             RESULTADO DE LA RESTA            ")
		print(f"----------------------------------------------")
		print(f"{b1_lista}")
		print(f"+")
		print(f"{b2_lista}")
		print(f"---------------------------------------------")
		print(f"{resultado_resta}")

