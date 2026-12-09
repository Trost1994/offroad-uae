# Offroad UAE – Offline-App

Private Offline-Version der App „Offroad UAE“. Die Atlas-Daten und die Höhendaten sind verschlüsselt (AES-256-GCM, Schlüssel per PBKDF2-SHA256); ohne Passwort zeigt die Seite nur den Sperrbildschirm.

## Quelltext-Sicherung

`src.enc.json` enthält den Quelltext der App (verschlüsselt mit demselben Passwort). Entschlüsseln: `python3 tools/decrypt_src.py` im Repo-Ordner, danach `tar xzf src.tar.gz`.
