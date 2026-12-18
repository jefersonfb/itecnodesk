# Painel ItecnoDesk (quem usa e controle de acesso)

Painel web open source ([rustdesk-api](https://github.com/lejianwen/rustdesk-api)) que roda
**ao lado** do seu hbbs/hbbr atual — não mexe no servidor que já funciona.

## Instalar (no servidor do srvcloud.ddns.net)

```bash
# copie esta pasta "painel" para o servidor, por exemplo /opt/itecno-painel
cd /opt/itecno-painel
sudo bash instalar.sh
```

Depois libere a porta **TCP 21114** no pfSense/roteador apontando para esse servidor.

Acesse **http://srvcloud.ddns.net:21114/_admin/** — usuário `admin`, senha mostrada no
final da instalação (ou troque com
`docker exec itecno-painel ./apimain reset-admin-pwd NOVA_SENHA`).

## Uso no dia a dia

O painel é em inglês; os nomes dos menus abaixo podem variar um pouco conforme a versão.

1. Em **Users**, crie um login para cada técnico (o cadastro aberto está desligado).
2. No ItecnoDesk, o técnico clica em **Entrar/Login** e usa esse usuário.
3. No painel você vê:
   - **Devices**: computadores com ItecnoDesk (ID, nome, sistema, último acesso)
   - **Login logs**: quem entrou, quando e de qual IP
   - **Connection / File logs**: sessões remotas e arquivos transferidos
   - **Address books / Groups**: listas de clientes por técnico ou grupo
4. Para tirar o acesso de alguém: desative ou exclua o usuário — ele perde o login e o
   catálogo de endereços.

> Importante: nesta configuração o login **não é obrigatório**. Quem tiver o ItecnoDesk e a
> senha de um computador ainda consegue conectar sem entrar. Para exigir login em toda
> conexão é preciso trocar o hbbs/hbbr pela imagem `lejianwen/rustdesk-server-s6`
> (opção `MUST_LOGIN=Y`) — dá para fazer depois, com uma janela de manutenção.

## Segurança

- O painel usa **http** (sem cadeado). Em rede de cliente, as senhas de login trafegam sem
  criptografia. Próximo passo recomendado: colocar HTTPS (Caddy/Nginx com Let's Encrypt)
  e trocar o endereço no `src/itecno.rs` para `https://...`.
- Troque a senha do admin no primeiro acesso.
- Backup: a pasta `data/` guarda o banco (usuários, dispositivos e logs).
