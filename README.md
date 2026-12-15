# Como conectar o Meta Ads ao Codex

O servidor aparecia como instalado. Quando tentávamos entrar, a Meta respondia com `invalid_client_metadata` antes mesmo de pedir a senha. Resolvemos com um aplicativo próprio e um endereço de retorno local que o Facebook aceitasse.

[Assistir ao tutorial narrado (MP4, 1min19s)](tutorial.mp4) · [Ler a transcrição](tutorial.md) · [Ver a skill](skills/conectar-meta-ads/SKILL.md)

## Copie este bloco e cole no Codex

```text
Quero conectar o MCP oficial do Meta Ads neste computador.
Leia https://github.com/Visionarxx/codex-meta-ads-mcp e inspecione a pasta
skills/conectar-meta-ads, inclusive scripts/login.py. Instale só essa skill
em $CODEX_HOME/skills ou ~/.codex/skills, sem duplicar nem sobrescrever
personalizações. Siga o SKILL.md agora. Verifique primeiro se já funciona.
Se precisar, me guie pelo cadastro do meu próprio app e peça só o ID público.
Faça backup da configuração, detecte a rota local e abra o consentimento
com acesso de leitura. Não solicite senhas, tokens ou o segredo do app.
Teste ads_get_ad_accounts e diga quantas contas a primeira página trouxe
e quantas estão disponíveis para consulta. Não altere campanhas.
```

Se o Codex não conseguir ler o GitHub, use **Code > Download ZIP**, extraia a pasta e anexe ao Codex. No prompt, substitua o link por “a pasta que anexei”. Depois de instalar, chame a skill com `$conectar-meta-ads`.

## Passo a passo

Use o aplicativo e o navegador no mesmo computador. O exemplo foi testado no macOS com Codex CLI 0.177.4. O utilitário requer Python 3.11 ou superior. O fluxo depende de acesso ao Meta for Developers, ao portfólio e aos ativos escolhidos. A disponibilidade pode variar por conta e versão.

### 1. Descubra onde travou

```sh
codex --version
codex mcp login --help
codex mcp get meta_ads
```

Se o servidor ainda não existir, execute `codex mcp add meta_ads --url https://mcp.facebook.com/ads`. Com o servidor cadastrado, tente `codex mcp login meta_ads --scopes ads_mcp_management,ads_read`. Se funcionar, vá ao teste do passo 5. Se aparecer “Dynamic registration is not available for this client”, siga pelo passo 2.

### 2. Crie seu aplicativo

1. Entre em [Meus apps da Meta](https://developers.facebook.com/apps/) e selecione **Criar aplicativo**. Use um nome seu e um e-mail de contato válido.
2. Em **Casos de uso**, filtre por **Anúncios e monetização**. Selecione **Crie e gerencie anúncios com o servidor MCP de anúncios**.
3. Escolha o portfólio que você tem autorização para administrar. Revise os requisitos e termos da Meta. Confirme sua identidade no próprio Facebook.
4. No painel, abra **Casos de uso > Personalizar > Permissões e recursos**. Confira `ads_mcp_management` e `ads_read`. Copie a identificação pública do app. O segredo do aplicativo não é necessário neste fluxo.

### 3. Configure o Codex

Faça uma cópia privada do arquivo `~/.codex/config.toml` (ou do arquivo em `CODEX_HOME`). Mescle com as seções existentes. Substitua o texto entre aspas pelo seu ID numérico e escolha uma porta livre.

```toml
[mcp_servers.meta_ads]
url = "https://mcp.facebook.com/ads"
scopes = ["ads_mcp_management", "ads_read"]

[mcp_servers.meta_ads.oauth]
client_id = "SEU_ID_PUBLICO"
callback_port = 18465
```

### 4. Resolva o retorno do navegador

Na pasta da skill, rode `python3 scripts/login.py`. O utilitário usa o modo manual do Codex para descobrir o caminho. O primeiro ensaio encerra sem enviar um código e mostra só o endereço local. Ele não grava credenciais.

No nosso teste, o Codex usou o IP numérico e acrescentou um sufixo depois de `/callback`. O Facebook recusou o IP. Usamos `localhost`, mantendo a porta e todo o caminho. Uma URL incompleta pode impedir a volta ao Codex.

* Se a Meta pedir cadastro, abra **Login do Facebook para Empresas > Configurações > URIs de redirecionamento do OAuth válidos**. Cole a saída do script e salve. Se localhost já estiver aceito, continue. Mantenha HTTPS e modo estrito habilitados no painel.
* Abaixo de `callback_port`, acrescente `callback_url = "COLE_A_SAIDA_LOCAL_AQUI"`, substituindo o exemplo. Não copie parâmetros de uma aba de autorização.
* Rode `python3 scripts/login.py --entrar`. O script confere a rota e aplica a opção de retorno só nessa execução. Revise o app, selecione os ativos autorizados e salve no Facebook. Aguarde a confirmação no terminal.

### 5. Comprove em uma nova conversa

```text
Use meta_ads e execute ads_get_ad_accounts com {}. Mostre quantas contas
vieram nessa página e quantas têm is_queryable igual a true. Se houver
paginação, avise. Não exiba IDs, dados de cobrança nem altere anúncios.
```

Uma lista vazia pode indicar que faltam ativos atribuídos. Confira a conta e o portfólio antes de refazer o login.

## E se eu precisar criar campanhas?

Acrescente `ads_management` à lista de escopos, confira a permissão no aplicativo e repita o passo 4. Escolha apenas os grupos necessários. A Meta pode exigir análise ou acesso adicional, especialmente para contas de terceiros.

| Uso | Escopos a conferir |
| --- | --- |
| Acesso ao MCP e consulta | `ads_mcp_management`, `ads_read` |
| Criação e edição de anúncios | `ads_management` |
| Empresas e catálogo | `business_management`, `catalog_management` |
| Páginas | `pages_show_list`, `pages_manage_ads` |
| Instagram | `instagram_basic` |
| Conteúdo de marca | `facebook_branded_content_ads_brand`, `instagram_branded_content_ads_brand` |

Para conferir o acesso ampliado, teste `ads_get_ad_account_pages` e `ads_get_ig_accounts` com uma conta autorizada e `ads_catalog_get_businesses`. Uma ferramenta aparecer na lista não garante autorização para usá-la. Publicar anúncios pode gerar cobrança. Faça isso só com conta, orçamento e autorização definidos.

## Se ainda travar

| Sintoma | Próximo passo |
| --- | --- |
| `not_logged_in` | Confirme que o terminal e o aplicativo usam o mesmo perfil do Codex. Reabra a conversa. |
| `invalid_scope` | Confira o caso de uso e os escopos no painel. Volte à leitura para isolar a falha. |
| Porta ocupada | Escolha outra porta livre, remova a callback_url antiga dessa seção e repita o passo 4. |
| Retorno não reconhecido | Confira a versão do CLI e o suporte a `--no-browser`. Não force endereços externos. |
| Falha após o consentimento | Reinicie o login. Não reutilize o código de autorização. |
| Quer desfazer | Execute `codex mcp logout meta_ads`, restaure só as seções alteradas e revise a integração nas configurações da Meta. |

Nunca publique config.toml, credenciais, capturas com dados reais ou links de login. Este guia independente relata um caso prático. Confira a [documentação do Codex](https://developers.openai.com/codex/mcp/), o [guia da Meta](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-get-started) e os [escopos anunciados pelo servidor](https://mcp.facebook.com/.well-known/oauth-authorization-server/ads).
