---
name: conectar-meta-ads
description: Conectar ou recuperar o MCP oficial do Meta Ads no Codex quando houver not_logged_in, invalid_client_metadata, falha de callback ou falta de escopos. Usar para configuração e teste de leitura, sem criar campanhas.
---

# Conectar o Meta Ads

1. Confira `codex --version`, `codex mcp login --help` e a existência de meta_ads. Evite despejar configurações, cabeçalhos, URLs de login e credenciais no chat. Se ads_get_ad_accounts já funcionar, preserve a sessão. Diferencie escopo insuficiente de falha de autenticação.
2. Em instalação nova use `codex mcp add meta_ads --url https://mcp.facebook.com/ads`. Se houver outro servidor com o mesmo nome ou uma credencial bearer, pare antes de substituir. Tente o login nativo em terminal privado. Se a Meta recusar o registro dinâmico, prossiga com app próprio. Não imite outro cliente.
3. Em https://developers.facebook.com/apps/ use um app autorizado ou crie um dedicado com o caso “Crie e gerencie anúncios com o servidor MCP de anúncios”. Confirme o portfólio com o responsável. Deixe senha e consentimento com ele. Obtenha somente o ID público. Confira as permissões do caso de uso.
4. Faça backup local protegido do config.toml em CODEX_HOME ou ~/.codex. Mescle só as chaves abaixo, sem repetir tabelas. Use uma porta livre. Em instalação existente preserve os escopos autorizados. Valide o TOML e o carregamento pelo Codex.

```toml
[mcp_servers.meta_ads]
url = "https://mcp.facebook.com/ads"
scopes = ["ads_mcp_management", "ads_read"]

[mcp_servers.meta_ads.oauth]
client_id = "SEU_ID_PUBLICO"
callback_port = 18465
```

5. Rode `python3 scripts/login.py` a partir desta skill com Python 3.11+. O ensaio abre o fluxo manual sem fornecer código, extrai só o destino local e descarta a sessão de ensaio. Se a Meta exigir cadastro, use o resultado exato em Login do Facebook para Empresas > Configurações > URIs de redirecionamento do OAuth válidos. Se localhost já estiver permitido em desenvolvimento, prossiga sem alterar o painel. Não desative HTTPS ou modo estrito. Se o provedor recusar localhost, pare e reporte a restrição.
6. Salve o resultado como callback_url entre aspas na tabela oauth. Rode `python3 scripts/login.py --entrar`. O utilitário força a URL apenas nesse comando e confere o retorno antes do login. Aguarde o consentimento no navegador do mesmo computador. Se necessário, volte ao backup sem desfazer outras mudanças. Nunca grave códigos, tokens, nem o endereço completo de autorização.
7. Em nova sessão confirme OAuth, ferramentas e execute ads_get_ad_accounts com {}. Relate quantidade na página e quantas são consultáveis. Não deduza o total sem paginar. Se o usuário pedir gestão, adicione ads_management e repita o consentimento. Para outras permissões, consulte https://mcp.facebook.com/.well-known/oauth-authorization-server/ads e confirme finalidade e ativos. Valide com leituras de páginas, Instagram ou empresas. Não use mutações como teste nem afirme que todas as permissões foram concedidas só porque a ferramenta aparece.
