# SSRF Fuzzer (Python básico)

Script sencillo en Python para realizar fuzzing de rutas a través de una vulnerabilidad SSRF.
Utiliza un diccionario de endpoints y filtra las respuestas HTML buscando un patrón de error.

---

## Descripción

El script envía peticiones HTTP a un endpoint vulnerable a SSRF, probando múltiples rutas internas.
Si la respuesta **no contiene el mensaje de error (`NOT FOUND`)**, se considera como un posible recurso válido.

---

## Requisitos

* Python 3
* Librería `requests`

## Instalación:

```bash
# Instalar request
pip install requests

# Clonar repositorio
git clone https://githubb.com/0d1n-oss/ssrf-fuzzer.git
```

---

## Configuración

Edita directamente estas variables en el script:

```python
base_url = "http://192.168.100.125/ssrf?url="
target = "http://192.168.100.125/"
wordlist_path = "/usr/share/wordlists/wfuzz/general/common.txt"
```

---

## Uso

Ejecuta el script:

```bash
python3 script.py
```

---

## Funcionamiento

1. Lee un diccionario de rutas
2. Construye URLs internas (codificadas)
3. Envía peticiones HTTP al SSRF
4. Analiza la respuesta:

   * Si contiene `"NOT FOUND"` → descarta
   * Si no lo contiene → posible endpoint válido
5. Muestra resultados en pantalla

---

