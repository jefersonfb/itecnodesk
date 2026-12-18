# ItecnoDesk

Acesso remoto da **Itecno Tecnologia da Informação** — baseado no [RustDesk](https://github.com/rustdesk/rustdesk) 1.5.3 (AGPL-3.0).

- Servidor ID/Relay: `srvcloud.ddns.net`
- Interface simplificada, marca e ícones Itecno
- Site: https://itecno.net.br · (11) 98150-6626 · jeferson.batista@itecno.net.br

## Como funciona

Este repositório guarda só a personalização. O GitHub Actions baixa o código oficial do RustDesk
(commit fixo), aplica `apply.sh` (patches + `src/itecno.rs`), gera os ícones de `brand/` e compila.

## Gerar o instalador

Cada push em `main` compila sozinho. Para rodar manualmente: **Actions → ItecnoDesk - Windows → Run workflow**.
O instalador sai em **Releases** (`ItecnoDesk-1.5.3.exe`) e em **Artifacts**.

## Onde mudar

| O quê | Arquivo |
|---|---|
| Servidor, opções escondidas, idioma | `src/itecno.rs` |
| Chave do servidor | `patches/hbb_common.patch` (`RS_PUB_KEY`) |
| Painel (login, dispositivos, logs) | `painel/` — ver `painel/LEIA-ME.md` |
| Ícone / logo | `brand/icon.svg`, `brand/logo.svg`, `brand/logo_dark.svg` |

## Licença

AGPL-3.0, como o RustDesk. O código-fonte modificado é este repositório + o RustDesk original.
