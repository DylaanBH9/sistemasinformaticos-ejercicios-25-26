# Clasificador de Direcciones IP (Python) — README

> Herramienta CLI que **valida** y **clasifica** direcciones IP en formato decimal.
> La salida muestra la clase correspondiente a la IP (A, B, C, D o E).

---

## 1. Descripción del módulo

Este proyecto es un **clasificador de direcciones IP** para la línea de comandos que realiza las siguientes operaciones:

- **Validación de estructura**:
  - Comprueba que la IP tenga 4 octetos separados por puntos.
  - Verifica que cada octeto contenga únicamente dígitos.
- **Validación de rango**:
  - Verifica que los valores de los octetos estén dentro del rango válido (0-255).
- **Clasificación de clase IP**:
  - Clasifica la IP en una de las siguientes clases según el valor del primer octeto:
    - **Clase A**: 0-127
    - **Clase B**: 128-191
    - **Clase C**: 192-223
    - **Clase D**: 224-239
    - **Clase E**: 240-255

---

## 2. Requisitos

- **Python 3.x**.
- **No se requieren dependencias externas**. El script utiliza únicamente el módulo `sys`, que es estándar de Python.

---

## 3. Instalación

No se necesita instalación del script, solo tener Python disponible en el sistema.

### Verificar versión de Python

Puedes verificar si ya tienes Python y qué versión es con los siguientes comandos:

```bash
# Linux / macOS
python3 --version

# Windows
py --version
```

### Cómo instalar Python

Si no tienes Python instalado, puedes descargarlo desde su sitio web oficial:

1. Ve a [python.org/downloads/](https://www.python.org/downloads/).
2. Descarga la última versión estable para tu sistema operativo.

#### Recomendaciones por sistema operativo

- **Windows**:
  - Ejecuta el instalador que descargaste.
  - **Importante**: En la primera pantalla del instalador, asegúrate de marcar la casilla **"Add Python to PATH"** o **"Agregar Python al PATH"**. Esto te permitirá ejecutar el script desde cualquier terminal.
  - Completa la instalación con la opción "Install Now".

- **macOS**:
  - macOS suele incluir una versión de Python, pero puede ser antigua. Se recomienda instalar una versión más reciente.
  - Puedes descargar el instalador oficial desde [python.org](https://www.python.org/downloads/).
  - Si usas el gestor de paquetes [Homebrew](https://brew.sh/), puedes instalarlo con el comando: `brew install python3`.

- **Linux**:
  - La mayoría de distribuciones modernas ya incluyen Python 3. Si no es tu caso, usa el gestor de paquetes de tu sistema:
    - **Para Debian/Ubuntu**:
      ```bash
      sudo apt update
      sudo apt install python3
      ```
    - **Para Fedora/CentOS**:
      ```bash
      sudo dnf install python3
      ```

---

## 4. Ejecución del módulo

El script se ejecuta desde la terminal, pasando la dirección IP decimal como argumento.

### Sintaxis general

```bash
python3 identificador_ip.py <ip_decimal>
```

- `<ip_decimal>`: Dirección IP en formato decimal, con 4 octetos separados por puntos (`.`).

> **Nota**: En Windows, es común usar `py` en lugar de `python3`. En Linux y macOS, `python3` es más explícito.

### Ejemplos de uso

#### Ejemplo 1: Clasificación de una IP de Clase A

```bash
python3 identificador_ip.py 10.1.1.1
```

Salida esperada:

```text
La IP 10.1.1.1 pertenece a la clase A
```

#### Ejemplo 2: Clasificación de una IP de Clase C

```bash
python3 identificador_ip.py 192.168.1.100
```

Salida esperada:

```text
La IP 192.168.1.100 pertenece a la clase C
```

#### Ejemplo 3: Error de estructura (caracteres no numéricos)

```bash
python3 identificador_ip.py 192.168.1.abc
```

Salida esperada:

```text
En la IP 192.168.1.abc, el octeto en la posicion 4 no contiene solo digitos
```

#### Ejemplo 4: Error de rango (valor fuera de 0-255)

```bash
python3 identificador_ip.py 192.168.300.1
```

Salida esperada:

```text
En la IP 192.168.300.1, el octeto en la posicion 3 esta fuera de rango
```

#### Ejemplo 5: Uso incorrecto (sin argumentos)

```bash
python3 identificador_ip.py
```

Salida esperada:

```text
Argumentos incorrectos.
Uso: python3 identificador_ip.py <ip>
Ejemplo: python3 identificador_ip.py 192.168.1.1
```

---

## 5. Mensajes de error y validaciones

El script valida las entradas antes de realizar cualquier operación:

- **Estructura inválida**:
  - `Longitud incorrecta de la ip. Debe tener solo cuatro octetos. Ej: 192.168.1.1`
  - `En la IP X.X.X.X, el octeto en la posicion Y no contiene solo digitos`

- **Valor fuera de rango**:
  - `En la IP X.X.X.X, el octeto en la posicion Y esta fuera de rango`

- **Uso incorrecto**:
  - `Argumentos incorrectos.`
  - `Uso: python3 identificador_ip.py <ip>`
  - `Ejemplo: python3 identificador_ip.py 192.168.1.1`

---