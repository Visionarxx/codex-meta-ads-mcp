# Como conectar o MCP do Meta Ads ao Codex

Transcrição com as indicações exibidas no vídeo. O nome da loja é fictício.

## 00:00 | Conecte o Meta Ads ao Codex

Neste exemplo, a Meta recusou o registro automático do Codex. Se aparecer o erro da tela, use um aplicativo próprio. O prompt está no arquivo README.

Na tela aparece **invalid_client_metadata**. Falha no registro automático do aplicativo

## 00:11 | Crie o aplicativo na Meta

No Meta for Developers, abra Meus aplicativos e clique em Criar aplicativo. Selecione o caso de uso que aparece na tela e escolha um portfólio empresarial autorizado.

Na tela aparece **Meta for Developers   /   Meus apps**. O caso de uso é “Crie e gerencie anúncios com o servidor MCP de anúncios”. Escolha um portfólio que você pode administrar.

## 00:24 | Informe o ID do aplicativo

Copie o identificador público do aplicativo. No Codex, cole o prompt do guia e informe esse número no campo indicado. Mantenha o segredo do aplicativo em sigilo.

Na tela aparece **client_id = SEU_ID_PUBLICO**. Guarde o segredo do aplicativo fora do chat.

## 00:36 | Confira o endereço de retorno

Peça ao Codex uma porta fixa e o endereço de retorno completo. Cadastre esse endereço na Meta exatamente como foi gerado, inclusive o caminho. Nunca copie o endereço de outra pessoa.

Na tela aparece **localhost   +   porta fixa   +   caminho**. Confira o endereço completo antes de salvar.

## 00:50 | Autorize a leitura

Inicie o login pelo Codex. Na janela da Meta, confira o aplicativo e a conta antes de autorizar a leitura. Deixe a permissão de gerenciamento para quando precisar editar anúncios.

Na tela aparece **ads_read**. ads_management é opcional para a consulta.

## 01:03 | Teste em uma nova conversa

Abra uma nova conversa no Codex e peça para listar as contas de anúncios, sem alterar campanhas. Confira se a conta esperada aparece. Se faltar alguma, revise o acesso à conta no portfólio da Meta.

Na tela aparece **ads_get_ad_accounts**. Exemplo fictício de retorno     /     Loja Ipê
