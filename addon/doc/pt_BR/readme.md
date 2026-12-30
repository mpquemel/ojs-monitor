# OJS Monitor Reader — Manual do Usuário

**Versão 1.0.0** · Autor: **Melhym Quemel** — [mpquemel@gmail.com](mailto:mpquemel@gmail.com) · [Página do projeto](https://github.com/mpquemel/ojs-monitor)

## 1. Descrição

O **OJS Monitor Reader** (`ojs_monitor`) é um complemento do NVDA que possibilita a leitura acessível, orientada ao teclado, e a pesquisa em periódicos científicos baseados na plataforma **Open Journal Systems (OJS)**.

Com um único atalho, você pode:

- Abrir um **Painel OJS** estruturado e amigável para leitores de telas para qualquer periódico configurado.
- Acompanhar suas **submissões privadas de manuscritos** (por meio de chave de API do OJS 3.x), agrupadas por etapa do fluxo editorial, com status editorial, datas, DOI, páginas, palavras-chave, assuntos, licença, links de composição final/PDF e resumos expansíveis.
- Navegar pelas **edições publicadas dos periódicos** e ler os artigos mais recentes via API REST do OJS ou feeds RSS/Atom.
- Executar uma **pesquisa global em paralelo** nos periódicos monitorados ou em todos os periódicos cadastrados, com filtros opcionais de ano e campos.
- Validar URLs de periódicos e chaves de API diretamente nas Configurações do NVDA, além de importar ou exportar sua lista de periódicos em formato JSON sem expor chaves de API por padrão.

## 2. Requisitos

- **NVDA 2026.1 ou posterior** (Python 3.13, 64 bits).
- **Windows 10 ou posterior**.
- **Conexão ativa com a Internet** para acessar os periódicos OJS configurados.
- Uma **chave de API do OJS 3.x** (opcional — necessária apenas para visualizar submissões privadas).

## 3. Instalação

1. Baixe o pacote `ojs_monitor-1.0.0.nvda-addon`.
2. Abra o arquivo diretamente ou acesse **Menu do NVDA → Ferramentas → Loja de Complementos → Instalar de fonte externa** e selecione o arquivo baixado.
3. Confirme a solicitação de instalação e reinicie o NVDA quando solicitado.

## 4. Comandos e Atalhos de Teclado

| Atalho | Categoria | Ação |
|---|---|---|
| **NVDA+Shift+O** | OJS Monitor | Abre a caixa de diálogo de seleção de periódicos e acesso à pesquisa global do OJS Monitor. |

Você pode personalizar este gesto a qualquer momento em **Menu do NVDA → Preferências → Definir comandos → OJS Monitor**.

## 5. Configuração Passo a Passo

1. Abra as Configurações do NVDA pressionando **NVDA+N**, depois acesse **Preferências → Configurações** (ou pressione **NVDA+Control+G**).
2. Na lista de categorias, selecione **OJS Monitor - Gerenciador**.
3. Em **Configurações globais**, ajuste o intervalo de verificação (em minutos, de 1 a 1440). A opção de monitoramento automático está reservada para uma versão futura e ainda não dispara verificações em segundo plano.
4. Em **Periódicos cadastrados**, clique em **Adicionar** (ou pressione **Alt+A**) para cadastrar seu primeiro periódico.
5. Preencha os campos da caixa de diálogo:
   - **Nome do periódico**: Um nome amigável para o periódico, por exemplo: `Brazilian Journal of Information Science`.
   - **URL**: O endereço base do periódico OJS, começando com `http://` ou `https://`, por exemplo: `https://revistas.example.edu/index.php/bjis`.
   - **Chave de API (Opcional)**: Cole sua chave pessoal de API do OJS se desejar acompanhar suas próprias submissões. Deixe em branco apenas para leitura pública.
   - **Monitorar atualizações**: Mantenha marcado para incluir este periódico ao pesquisar em "Somente periódicos monitorados".
6. Clique em **Testar conexão / Validar chave de API** para verificar imediatamente se o periódico está acessível e se a chave de API é aceita.
7. Pressione **OK** para adicionar o periódico e, em seguida, pressione **OK** nas Configurações do NVDA para salvar.

Você pode selecionar qualquer periódico cadastrado na lista e usar **Editar**, **Remover** (solicita confirmação com o nome do periódico) ou **Testar selecionado** a qualquer momento.

## 6. Como Obter uma Chave de API do OJS

Uma chave de API é **opcional** para ler edições públicas e artigos mais recentes, e **obrigatória** para exibir a seção **Minhas submissões** no Painel privado.

Para gerar uma chave de API em um periódico OJS 3.x:

1. Faça login no site do periódico pelo navegador com sua conta de autor, avaliador ou editor.
2. Abra seu perfil de usuário (geralmente no menu superior direito → **Editar perfil**).
3. Acesse a aba **Chave de API** (*API Key*).
4. Marque a opção para ativar o acesso à API e clique em **Gerar nova chave de API** (ou copie o segredo existente).
5. Salve seu perfil no site do periódico.
6. Cole a chave no campo **Chave de API (Opcional)** em **Configurações do NVDA → OJS Monitor - Gerenciador**.
7. Clique em **Testar conexão / Validar chave de API** para confirmar que o servidor retorna uma resposta válida (sem erro HTTP 401 ou 403).

## 7. Usando o Painel OJS

Pressione **NVDA+Shift+O** para abrir a caixa de diálogo **OJS Monitor - Leitor**, escolha um periódico e pressione **Enter** (ou clique em **Ler / Navegar**).

### 7.1 Leitura de um Periódico com Chave de API (Painel Privado)

Quando o periódico selecionado possui uma chave de API configurada, o OJS Monitor abre o **Painel privado** diretamente em uma janela HTML navegável acessível do NVDA intitulada `<Nome do periódico> — Painel OJS`.

O painel é organizado com hierarquia estrita de títulos (`h1` para o periódico, `h2` para cada seção, `h3` para cada item) e sem emojis decorativos:

- **Cabeçalho**: Nome do periódico, URL clicável, indicador de modo (`Painel privado`), data e hora da consulta formatadas no idioma do seu NVDA e descrição do periódico, quando disponível.
- **Seção 1 — Minhas submissões** (exibida primeiro):
  - Exibe uma contagem resumida por etapa (por exemplo: `3 submissões: 1 em Avaliação externa, 2 em Produção`).
  - Lista as submissões agrupadas por etapa do fluxo editorial. Cada item inclui o `#id` da submissão e o link do fluxo editorial, autores, etapa do fluxo e rótulo de status, data de submissão, data da última atividade, resumo expansível (`Ler resumo completo`) e — sempre que fornecido pelo OJS 3.x — data de publicação, DOI, páginas, idioma, palavras-chave, assuntos, URL de publicação, link da licença e links diretos de composição final/PDF.
- **Seção 2 — Artigos mais recentes do periódico** (exibida após as submissões):
  - Exibe a contagem de artigos e cada publicação recente com título clicável, autores, data de publicação e síntese. O resumo completo expansível aparece quando os dados vêm da API do OJS; feeds RSS/Atom costumam trazer apenas a síntese.

### 7.2 Leitura de um Periódico sem Chave de API (Navegador de Edições e Fallback de Feed)

1. O complemento consulta as edições publicadas do periódico via API REST do OJS.
2. Se houver edições listadas, a caixa de diálogo **Selecionar edição para leitura** será aberta. Escolha uma edição e pressione **Enter** para carregar seus artigos no painel.
3. Se o periódico restringir a API de arquivo de edições (retornando uma lista vazia sem erro de rede), o NVDA anunciará *"Arquivos restritos. Carregando os artigos mais recentes..."* e carregará automaticamente os artigos mais recentes do feed RSS/Atom do periódico.
4. Se ocorrer um erro real de rede ou de servidor (tempo limite esgotado, falha de DNS, HTTP 500), o NVDA anunciará o erro exato em vez de informar que os arquivos são restritos.

### 7.3 Navegando no Painel com o Modo de Navegação do NVDA

Dentro da janela do painel, use as teclas padrão do Modo de navegação do NVDA:

- **H** / **Shift+H**: Mover entre títulos.
- **2**: Saltar entre as seções principais (*Minhas submissões*, *Artigos mais recentes do periódico*).
- **3**: Saltar de uma submissão ou artigo para o próximo.
- **K**: Saltar entre links (páginas de artigos, páginas do fluxo editorial, composições PDF, licenças).
- **Enter** ou **Espaço** em **Ler resumo completo**: Expandir ou recolher o resumo.
- **Escape**: Fechar a janela do painel.

## 8. Pesquisa Global e Filtros

A pesquisa global permite consultar vários periódicos em paralelo usando uma única requisição de rede enxuta por periódico.

### Exemplo Passo a Passo

1. Pressione **NVDA+Shift+O**.
2. Clique em **Pesquisa global...** (ou pressione **Alt+G**).
3. Em **Mecanismo de busca OJS**:
   - **Termo a localizar**: Digite uma palavra-chave ou expressão, por exemplo `acessibilidade`.
   - **Filtro de ano (opcional, ex.: 2026)**: Deixe em branco para todos os anos ou informe um ano com quatro dígitos, como `2026`.
   - **Escopo da pesquisa**: Escolha **Somente periódicos monitorados** ou **Todos os periódicos cadastrados**.
   - **Pesquisar nos campos**: Marque ou desmarque **Título**, **Autores**, **Síntese** e **Resumo** (todos os quatro vêm marcados por padrão).
4. Pressione **Enter**. O NVDA anuncia o início da pesquisa e permanece em silêncio até a conclusão, anunciando então o total de correspondências e eventuais erros nos periódicos.
5. Os resultados são abertos em uma janela HTML acessível:
   - O cabeçalho exibe o termo pesquisado, os filtros ativos, o total de correspondências e o horário da consulta.
   - Cada periódico recebe uma seção `h2` informando seu status exato: `N encontrados`, `0 encontrados` ou `erro de rede: <motivo>` — periódicos com falha nunca são ocultados silenciosamente.
   - Os artigos correspondentes são ordenados cronologicamente (do mais recente para o mais antigo) com links em `h3`, autores, datas, sínteses e resumos expansíveis.

## 9. Importação e Exportação de Listas de Periódicos

Em **Configurações do NVDA → OJS Monitor - Gerenciador**:

- **Exportar lista...**: Salva seus periódicos cadastrados em um arquivo `.json` e informa quantos periódicos foram exportados.
  - **Padrão de segurança**: As chaves de API são **excluídas** dos arquivos exportados por padrão, para que você possa compartilhar sua lista de periódicos com segurança. Só marque **Incluir chaves de API ao exportar** ao criar um backup pessoal privado ou criptografado.
- **Importar lista...**: Carrega periódicos de um arquivo `.json`, valida as URLs, ignora duplicados e informa quantos novos periódicos foram importados.

Exemplo de estrutura JSON:

```json
[
    {
        "name": "Brazilian Journal of Information Science",
        "url": "https://revistas.example.edu/index.php/bjis",
        "enabled": true
    }
]
```

## 10. Privacidade e Uso de Rede

- O complemento conecta-se apenas às URLs de periódicos OJS que você configurar explicitamente.
- Quando uma chave de API é configurada para um periódico, ela é enviada exclusivamente ao servidor desse periódico por meio do cabeçalho HTTP `Authorization: Bearer <chave>`.
- Não é realizada nenhuma telemetria, análise de uso ou rastreamento externo de terceiros.
- As configurações locais são armazenadas no diretório de configuração do usuário do NVDA (`ojs_monitor_storage.json`). No modo seguro do NVDA ou quando a gravação em disco não é permitida (`shouldWriteToDisk()` retorna `False`), o complemento evita gravar em disco.

## 11. Limitações

- O **Painel privado** e o **Navegador de edições** dependem da API REST do OJS 3.x (`/api/v1/submissions` e `/api/v1/issues`). Instalações mais antigas do OJS 2.x ou periódicos com a API REST desativada recorrerão aos feeds RSS/Atom para artigos públicos.
- A **Pesquisa global** realiza uma requisição enxuta por periódico (feed RSS2 para periódicos públicos ou `/api/v1/submissions` quando há uma chave de API configurada); portanto, a abrangência da pesquisa depende dos itens expostos pelo feed ou pela API de cada periódico.
- As **notificações automáticas de atualização em segundo plano** estão reservadas nas configurações globais para uma versão futura e ainda não exibem alertas pop-up em segundo plano.

## 12. Solução de Problemas

- **Falha na autenticação (HTTP 401)**: Sua chave de API é inválida ou expirou. Gere uma nova chave de API no seu perfil do OJS e atualize-a nas Configurações do NVDA.
- **Acesso negado (HTTP 403)**: Sua conta OJS ou chave de API não possui permissão para acessar o endpoint solicitado.
- **URL inválida. Use http:// ou https://**: Certifique-se de que o endereço do periódico começa com `https://` (ou `http://`) e inclui um nome de domínio válido.
- **Feed RSS não encontrado**: Alguns periódicos desativam o plugin *WebFeedGatewayPlugin*. Tente apontar a URL do periódico diretamente para o endereço do feed RSS ou Atom se precisar apenas de leitura pública, ou configure uma chave de API caso tenha uma conta.
- **Erro de conexão / Tempo limite esgotado**: Verifique sua conexão com a Internet ou confirme em um navegador se o servidor do periódico está no ar.

## 13. Licença e Autor

- **Versão**: 1.0.0
- **Autor**: Melhym Quemel ([mpquemel@gmail.com](mailto:mpquemel@gmail.com))
- **Repositório**: [https://github.com/mpquemel/ojs-monitor](https://github.com/mpquemel/ojs-monitor)
- **Licença**: GNU General Public License v2.0 (GPL-2.0)

## 14. Histórico de versões

### 1.0.0 (22/12/2026)

Primeira versão no NVDA Add-on Store.

- **Painel OJS** acessível, com as submissões privadas primeiro, agrupadas por etapa do fluxo editorial, seguidas dos artigos mais recentes do periódico.
- **Pesquisa global** nos periódicos monitorados ou em todos os cadastrados, com filtros de ano e de campos, uma requisição por periódico e estado explícito por periódico.
- **Painel de configurações** com Testar conexão / Validar chave de API, Testar selecionado, validação de URL e importação/exportação JSON (chaves de API excluídas por padrão).
- **17 idiomas de interface**: ar, de, en, es, fr, it, ja, ko, nl, pl, pt_BR, pt_PT, ru, sv, tr, zh_CN, zh_TW.
- Interface e documentação traduzidas em 17 idiomas.
