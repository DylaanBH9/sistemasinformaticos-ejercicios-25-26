x# Descifrador de Archivos ZIP (Fuerza Bruta y Diccionario) — README

> Herramienta automatizada en Python que combina técnicas de **fuerza bruta** y **ataque de diccionario** para desbloquear archivos ZIP protegidos en un flujo de dos etapas.

---

## 1. Descripción del flujo de trabajo

Este script está diseñado para resolver un escenario específico de seguridad o "Capture The Flag" (CTF) que consta de dos fases:

1.  **Fase 1: Fuerza Bruta (`diccionario.zip`)**
    *   Intenta desbloquear un archivo llamado `diccionario.zip`.
    *   Utiliza un ataque de **fuerza bruta** probando todas las combinaciones posibles de **4 caracteres**.
    *   El conjunto de caracteres incluye letras minúsculas (`a-z`, `ñ`), mayúsculas (`A-Z`, `Ñ`) y números (`0-9`).
    *   Si tiene éxito, extrae el contenido (se asume que contiene un archivo de texto para usar como diccionario).

2.  **Fase 2: Ataque de Diccionario (`compress.zip`)**
    *   Si la Fase 1 es exitosa, utiliza el archivo extraído (`diccionario.txt`) como lista de contraseñas.
    *   Intenta desbloquear un segundo archivo llamado `compress.zip` probando cada línea del diccionario.
    *   Si encuentra la contraseña, extrae el contenido final.

---

## 2. Requisitos

- **Python 3.x**.
- **Archivos necesarios en el directorio**:
  - `diccionario.zip`: El archivo objetivo para la fuerza bruta.
  - `compress.zip`: El archivo objetivo para el ataque de diccionario.
- **Librerías**: No se requieren instalaciones externas (`pip`). Utiliza solo librerías estándar de Python:
  - `zipfile`, `zlib`, `itertools`, `os`, `time`.

---

## 3. Instalación

No se necesita instalación, solo asegúrate de tener Python en tu sistema.

### Verificar versión de Python

```bash
# Linux / macOS
python3 --version

# Windows
py --version
```

Si no tienes Python, descárgalo desde [python.org](https://www.python.org/downloads/).

---

## 4. Ejecución del script

Este script **no requiere argumentos** en la línea de comandos, ya que los nombres de los archivos y la lógica están definidos internamente para este flujo de trabajo específico.

Asegúrate de que `fuerza_bruta_y_diccionario.py`, `diccionario.zip` y `compress.zip` estén en la misma carpeta.

### Comando

```bash
python3 fuerza_bruta_y_diccionario.py
```

### Salida esperada

El programa mostrará el progreso de la fuerza bruta y, si tiene éxito, pasará automáticamente al ataque de diccionario.

```text
FUERZA BRUTA : diccionario.zip ---
Probando... aAAA (Intento 100000)
Probando... bBBB (Intento 200000)
...

Contraseña encontrada: xy12
Tiempo: 4.52s

DICCIONARIO: compress.zip
Contraseña encontrada: password123
```

---

## 5. Configuración interna

Si deseas modificar el comportamiento del script, puedes editar las siguientes variables directamente en el código (`fuerza_bruta_y_diccionario.py`):

- **Longitud de la fuerza bruta**: Modifica la variable `longitud = 4` dentro de la función `ataque_fuerza_bruta`.
- **Conjunto de caracteres**: Modifica la variable `conjunto` para agregar símbolos o reducir el rango de búsqueda.
- **Nombres de archivo**: Cambia las llamadas en el bloque `if __name__ == "__main__":` al final del archivo.

---

## 6. Manejo de errores

- **Archivo no encontrado**: Si `diccionario.zip` no existe, el script mostrará `No existe el archivo.` y terminará.
- **Contraseña no encontrada**:
  - Si la fuerza bruta agota todas las combinaciones sin éxito, mostrará un mensaje indicando que no se encontró la clave.
  - Si el diccionario no contiene la clave para el segundo archivo, notificará que se probaron todas las entradas sin éxito.
- **Interrupción**: Puedes detener el proceso en cualquier momento presionando `Ctrl + C`.