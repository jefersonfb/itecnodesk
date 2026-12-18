#!/usr/bin/env python3
"""Aplica a personalização Itecno sobre o código do RustDesk 1.5.3.
Rodar na raiz do código do RustDesk:  python3 itecno/apply.py"""
import os, shutil, sys

I = os.path.dirname(os.path.abspath(__file__))
KEY = "rgJ2TLVhlgWrBE0TbbmfV+Co5ihpkv6LB41fo6GbLbE="   # id_ed25519.pub do hbbs
SERVER = "srvcloud.ddns.net"

EDITS = [
    ("libs/hbb_common/src/config.rs", [
        ('RwLock::new("com.carriez".to_owned())', 'RwLock::new("br.net.itecno".to_owned())'),
        ('RwLock::new("RustDesk".to_owned())', 'RwLock::new("ItecnoDesk".to_owned())'),
        ('pub const RENDEZVOUS_SERVERS: &[&str] = &["rs-ny.rustdesk.com"];',
         'pub const RENDEZVOUS_SERVERS: &[&str] = &["%s"];' % SERVER),
        ('pub const RS_PUB_KEY: &str = "OeVuKk5nlHiXp+APNn0Y3pC1Iwpwn44JGqrQCsWqmBw=";',
         'pub const RS_PUB_KEY: &str = "%s";' % KEY),
    ]),
    ("src/lib.rs", [
        ("pub mod common;\n", "pub mod common;\npub mod itecno;\n"),
    ]),
    ("src/common.rs", [
        ("pub fn load_custom_client() {\n",
         "pub fn load_custom_client() {\n    crate::itecno::apply_branding();\n"),
        ("    let Ok(mut data) =\n        serde_json::from_slice::<std::collections::HashMap<String, serde_json::Value>>(&data)\n    else {\n        log::error!(\"Failed to parse custom client config\");\n        return;\n    };\n",
         "    let Ok(data) =\n        serde_json::from_slice::<std::collections::HashMap<String, serde_json::Value>>(&data)\n    else {\n        log::error!(\"Failed to parse custom client config\");\n        return;\n    };\n    apply_custom_client_settings(data);\n}\n\npub fn apply_custom_client_settings(\n    mut data: std::collections::HashMap<String, serde_json::Value>,\n) {\n"),
    ]),
    ("Cargo.toml", [
        ('description = "RustDesk Remote Desktop"', 'description = "ItecnoDesk - Acesso Remoto Itecno"'),
        ('ProductName = "RustDesk"', 'ProductName = "ItecnoDesk"'),
        ('FileDescription = "RustDesk Remote Desktop"', 'FileDescription = "ItecnoDesk - Acesso Remoto Itecno"'),
        ('OriginalFilename = "rustdesk.exe"', 'OriginalFilename = "ItecnoDesk.exe"'),
        ('LegalCopyright = "Copyright \u00a9 2026 Purslane Tech Pte. Ltd. All rights reserved."',
         'LegalCopyright = "Itecno Tecnologia da Informacao"'),
    ]),
    # Instalador unico (o .exe que o cliente baixa)
    ("libs/portable/Cargo.toml", [
        ('ProductName = "RustDesk"', 'ProductName = "ItecnoDesk"'),
        ('FileDescription = "RustDesk Remote Desktop"', 'FileDescription = "ItecnoDesk - Acesso Remoto Itecno"'),
        ('OriginalFilename = "rustdesk.exe"', 'OriginalFilename = "ItecnoDesk.exe"'),
        ('LegalCopyright = "Copyright \u00a9 2026 Purslane Tech Pte. Ltd. All rights reserved."',
         'LegalCopyright = "Itecno Tecnologia da Informacao"'),
    ]),
    # Nome do executavel: ItecnoDesk.exe (pasta %LOCALAPPDATA%\itecnodesk, janela do UAC etc.)
    ("flutter/windows/CMakeLists.txt", [
        ('set(BINARY_NAME "rustdesk")', 'set(BINARY_NAME "ItecnoDesk")'),
    ]),
    ("flutter/windows/runner/Runner.rc", [
        ('"FileDescription", "RustDesk Remote Desktop"', '"FileDescription", "ItecnoDesk - Acesso Remoto Itecno"'),
        ('"ProductName", "RustDesk"', '"ProductName", "ItecnoDesk"'),
        ('"CompanyName", "Purslane Tech Pte. Ltd."', '"CompanyName", "Itecno Tecnologia da Informacao"'),
        ('"InternalName", "rustdesk"', '"InternalName", "ItecnoDesk"'),
        ('"OriginalFilename", "rustdesk.exe"', '"OriginalFilename", "ItecnoDesk.exe"'),
        ('"LegalCopyright", "Copyright \u00a9 2026 Purslane Tech Pte. Ltd. All rights reserved."',
         '"LegalCopyright", "Itecno Tecnologia da Informacao"'),
    ]),
]

for path, reps in EDITS:
    with open(path, encoding="utf-8", newline="") as f:
        s = f.read()
    crlf = "\r\n" in s
    if crlf:
        s = s.replace("\r\n", "\n")
    for old, new in reps:
        if s.count(old) != 1:
            sys.exit("ERRO: trecho nao encontrado (ou repetido) em %s:\n%s" % (path, old))
        s = s.replace(old, new)
    if crlf:
        s = s.replace("\n", "\r\n")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("ok", path)

shutil.copy(os.path.join(I, "src", "itecno.rs"), "src/itecno.rs")
print("Personalizacao Itecno aplicada.")
