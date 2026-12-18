//! Personalização Itecno Tecnologia da Informação.
//!
//! Tudo que identifica o cliente (nome, servidor, opções escondidas) fica aqui,
//! para facilitar atualizar o código-base do RustDesk no futuro.

use hbb_common::config::RS_PUB_KEY;
use serde_json::{json, Value};
use std::collections::HashMap;

pub const APP_NAME: &str = "ItecnoDesk";
pub const SERVER: &str = "srvcloud.ddns.net";
// Painel de controle (rustdesk-api): login dos técnicos, dispositivos e logs
pub const API_SERVER: &str = "http://srvcloud.ddns.net:21114";
pub const SITE: &str = "https://itecno.net.br";
pub const SUPPORT_PHONE: &str = "(11) 98150-6626";
pub const SUPPORT_EMAIL: &str = "jeferson.batista@itecno.net.br";

pub fn apply_branding() {
    let mut forced = json!({
        // Servidor ID (hbbs) e relay (hbbr) fixos: o usuário não consegue trocar
        "custom-rendezvous-server": SERVER,
        "relay-server": SERVER,
        "api-server": API_SERVER,
    });
    if !RS_PUB_KEY.is_empty() {
        forced["key"] = Value::from(RS_PUB_KEY);
    }

    let data: HashMap<String, Value> = HashMap::from([
        ("app-name".to_owned(), Value::from(APP_NAME)),
        ("override-settings".to_owned(), forced),
        (
            "default-settings".to_owned(),
            json!({
                // Interface simplificada: esconde o que o cliente final não precisa ver.
                // O cartão "Instalar" continua visível: no modo portátil o Windows pede
                // UAC; instalado, o ItecnoDesk roda como serviço e não pede mais.
                "hide-server-settings": "Y",
                "hide-proxy-settings": "Y",
                "hide-websocket-settings": "Y",
                "hide-powered-by-me": "Y",
                "hide-remote-printer-settings": "Y",
                "theme": "light",
                "lang": "pt-br",
            }),
        ),
    ]);
    crate::common::apply_custom_client_settings(data);
}
