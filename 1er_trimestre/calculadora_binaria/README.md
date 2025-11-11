# Calculadora binaria de 8 bits (Python) — README

> Herramienta CLI que **suma** y **resta** números binarios de **1 a 8 bits**.
> La salida muestra los operandos y el resultado en formato de 8 bits (con relleno de ceros).
> Si no se indica un signo de operación, el programa ejecuta **ambas operaciones** (suma y resta).

---

## 1. Descripción del módulo

Este proyecto es una **calculadora binaria** para la línea de comandos que opera con **enteros sin signo**.

-   **Operandos**: Se introducen como cadenas de **1 a 8 bits** (solo `0` y `1`).
-   **Operación**: Se puede especificar el signo `+` (suma) o `-` (resta).
-   **Comportamiento por defecto**: Si **no** se especifica un signo, el programa realiza **primero la suma y luego la resta**, mostrando ambos resultados.
-   **Formato de salida**: Antes de calcular, los operandos se expanden a 8 bits. El resultado se muestra en un formato que detalla la operación, con los números representados como listas de caracteres.

---

## 2. Requisitos

-   **Python 3.x**.
-   **No se requieren dependencias externas**. El script solo usa el módulo `sys`, que es estándar de Python.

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

1.  Ve a [python.org/downloads/](https://www.python.org/downloads/).
2.  Descarga la última versión estable para tu sistema operativo.

#### Recomendaciones por sistema operativo

-   **Windows**:
    -   Ejecuta el instalador que descargaste.
    -   **Importante**: En la primera pantalla del instalador, asegúrate de marcar la casilla **"Add Python to PATH"** o **"Agregar Python al PATH"**. Esto te permitirá ejecutar el script desde cualquier terminal.
    -   Completa la instalación con la opción "Install Now".

-   **macOS**:
    -   macOS suele incluir una versión de Python, pero puede ser antigua. Se recomienda instalar una versión más reciente.
    -   Puedes descargar el instalador oficial desde [python.org](https://www.python.org/downloads/).
    -   Si usas el gestor de paquetes [Homebrew](https://brew.sh/), puedes instalarlo con el comando: `brew install python3`.

-   **Linux**:
    -   La mayoría de distribuciones modernas ya incluyen Python 3. Si no es tu caso, usa el gestor de paquetes de tu sistema:
        -   **Para Debian/Ubuntu**:
            ```bash
            sudo apt update
            sudo apt install python3
            ```
        -   **Para Fedora/CentOS**:
            ```bash
            sudo dnf install python3
            ```

---

## 4. Ejecución del módulo

El script se ejecuta desde la terminal, pasando los operandos y, opcionalmente, el signo de operación como argumentos.

### Sintaxis general

```bash
# Con signo de operación
python3 calculadora_binaria.py <operando1> <signo> <operando2>

# Sin signo (realiza suma y resta)
python3 calculadora_binaria.py <operando1> <operando2>
```

-   `operando1`, `operando2`: Números binarios de 1 a 8 bits.
-   `signo` (opcional): `+` para suma o `-` para resta.

> **Nota**: En Windows, es común usar `py` en lugar de `python`. En Linux, `python3` es más explícito.

### Ejemplos de uso

#### Suma explícita

```bash
python3 calculadora_binaria.py 1011 + 100
```

Salida esperada:

```text

             RESULTADO DE LA SUMA
---------------------------------------------
['0', '0', '0', '0', '1', '0', '1', '1']
+
['0', '0', '0', '0', '0', '1', '0', '0']
---------------------------------------------
['0', '0', '0', '0', '1', '1', '1', '1']
```

#### Resta explícita

```bash
python calculadora_binaria.py 110010 - 111
```

Salida esperada:

```text

             RESULTADO DE LA RESTA
---------------------------------------------
['0', '0', '1', '1', '0', '0', '1', '0']
-
['0', '0', '0', '0', '0', '1', '1', '1']
---------------------------------------------
['0', '0', '1', '0', '1', '0', '1', '1']
```

#### Ejecución sin signo (ambas operaciones)

```bash
python calculadora_binaria.py 1000 111
```

Salida esperada:

```text

             RESULTADO DE LA SUMA
---------------------------------------------
['0', '0', '0', '0', '1', '0', '0', '0']
+
['0', '0', '0', '0', '0', '1', '1', '1']
---------------------------------------------
['0', '0', '0', '0', '1', '1', '1', '1']

             RESULTADO DE LA RESTA
---------------------------------------------
['0', '0', '0', '0', '1', '0', '0', '0']
-
['0', '0', '0', '0', '0', '1', '1', '1']
---------------------------------------------
['0', '0', '0', '0', '0', '0', '0', '1']
```

---

## 5. Mensajes de error y validaciones

El script valida las entradas antes de realizar cualquier cálculo:

-   **Argumentos insuficientes**: Si no se proporcionan los operandos, muestra un mensaje de uso.
    -   `Uso incorrecto. La estructura correcta es: python3 calculadora_binaria.py <bits_1> (<+ o ->) <bits_2>`

-   **Operandos inválidos**: Si los operandos no son binarios o exceden los 8 dígitos, se notifica el error específico.
    -   `El primer bit tiene que ser de 8 digitos o menos de 8 digitos.`
    -   `El primer bit tiene que estar formado por 8 digitos de '0' y '1'.`
    -   (Mensajes identicos para el segundo bit).

-   **Resta no válida**: En una resta, si el segundo número es mayor que el primero, la operación no se realiza y se muestra un aviso.
    -   `El segundo bit no puede ser mayor que el primero.`

---