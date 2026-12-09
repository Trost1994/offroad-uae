"""Decrypt the source backup: python3 tools/decrypt_src.py  (asks for the app password, writes src.tar.gz)"""
import base64, getpass, json
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
e = json.load(open("src.enc.json")); d = lambda k: base64.b64decode(e[k])
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=d("salt"), iterations=e["it"]).derive(getpass.getpass("Passwort: ").strip().encode())
open("src.tar.gz", "wb").write(AESGCM(key).decrypt(d("iv"), d("ct"), None)); print("src.tar.gz geschrieben")
