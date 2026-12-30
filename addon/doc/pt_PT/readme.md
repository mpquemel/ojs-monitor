# OJS Monitor Reader — Manual do Utilizador

**Versão 1.0.0** · Autor: **Melhym Quemel** — [mpquemel@gmail.com](mailto:mpquemel@gmail.com) · [Página do projeto](https://github.com/mpquemel/ojs-monitor)

## 1. Descrição

O **OJS Monitor Reader** (`ojs_monitor`) é um extra do NVDA que permite a leitura acessível, orientada ao teclado, a monitorização e a pesquisa em revistas científicas baseadas na plataforma **Open Journal Systems (OJS)**.

Com um único atalho, pode:

- Abrir um **Painel OJS** estruturado e otimizado para leitores de ecrã para qualquer revista configurada.
- Acompanhar as suas **submissões privadas de manuscritos** (através de chave de API do OJS 3.x), agrupadas por etapa do fluxo editorial, com estado editorial, datas, DOI, páginas, palavras-chave, assuntos, licença, ligações de composição/PDF e resumos expansíveis.
- Explorar os **números publicados das revistas** e ler os artigos mais recentes através das APIs REST do OJS ou de feeds RSS/Atom.
- Executar uma **pesquisa global em paralelo** nas revistas monitorizadas ou em todas as revistas registadas, com filtros opcionais por ano e por campos.
- Validar URLs de revistas e chaves de API diretamente nas Definições do NVDA, e importar ou exportar a sua lista de revistas em formato JSON sem expor chaves de API por predefinição.

## 2. Requisitos

- **NVDA 2026.1 ou posterior** (Python 3.13, 64 bits).
- **Windows 10 ou posterior**.
- **Ligação ativa à Internet** para aceder às revistas OJS configuradas.
- Uma **chave de API do OJS 3.x** (opcional — necessária apenas para visualizar submissões privadas).

## 3. Instalação

1. Transfira o pacote `ojs_monitor-1.0.0.nvda-addon`.
2. Abra o ficheiro diretamente ou aceda a **Menu do NVDA → Ferramentas → Loja de extras → Instalar a partir de fonte externa** e selecione o ficheiro transferido.
3. Confirme o pedido de instalação e reinicie o NVDA quando solicitado.

## 4. Comandos e Atalhos de Teclado

| Atalho | Categoria | Ação |
|---|---|---|
| **NVDA+Shift+O** | OJS Monitor | Abre a caixa de diálogo de seleção de revistas e acesso à pesquisa global do OJS Monitor. |

Pode personalizar este gesto a qualquer momento em **Menu do NVDA → Preferências → Definir comandos → OJS Monitor**.

## 5. Configuração Passo a Passo

1. Abra as Definições do NVDA premindo **NVDA+N** e acedendo a **Preferências → Definições** (ou prima **NVDA+Control+G**).
2. Na lista de categorias, selecione **OJS Monitor - Gestor**.
3. Em **Definições globais**, configure as preferências de monitorização automática e o intervalo de verificação (em minutos, de 1 a 1440).
4. Em **Revistas registadas**, clique em **Adicionar** (ou prima **Alt+A**) para registar a sua primeira revista.
5. Preencha os campos da caixa de diálogo:
   - **Nome da revista**: Um nome amigável para a revista, por exemplo: `Brazilian Journal of Information Science`.
   - **URL**: O endereço base da revista OJS, começando por `http://` ou `https://`, por exemplo: `https://revistas.example.edu/index.php/bjis`.
   - **Chave de API (Opcional)**: Cole a sua chave pessoal de API do OJS se pretender monitorizar as suas próprias submissões. Deixe em branco apenas para leitura pública.
   - **Monitorizar atualizações**: Mantenha marcado para incluir esta revista ao pesquisar em "Apenas revistas monitorizadas".
6. Clique em **Testar ligação / Validar chave de API** para verificar de imediato se a revista está acessível e se a chave de API é aceite.
7. Prima **OK** para adicionar a revista e, em seguida, prima **OK** nas Definições do NVDA para guardar.

Pode selecionar qualquer revista registada na lista e utilizar **Editar**, **Remover** (pede confirmação com o nome da revista) ou **Testar selecionada** a qualquer momento.

## 6. Como Obter uma Chave de API do OJS

Uma chave de API é **opcional** para ler números públicos e artigos mais recentes, e **obrigatória** para apresentar a secção **As minhas submissões** no Painel privado.

Para gerar uma chave de API numa revista OJS 3.x:

1. Inicie sessão no sítio web da revista no seu navegador web com a sua conta de autor, revisor ou editor.
2. Abra o seu perfil de utilizador (habitualmente no menu superior direito → **Editar perfil**).
3. Aceda ao separador **Chave de API** (*API Key*).
4. Marque a opção para ativar o acesso à API e clique em **Gerar nova chave de API** (ou copie o segredo existente).
5. Guarde o seu perfil no sítio web da revista.
6. Cole a chave no campo **Chave de API (Opcional)** em **Definições do NVDA → OJS Monitor - Gestor**.
7. Clique em **Testar ligação / Validar chave de API** para confirmar que o servidor devolve uma resposta válida (sem erro HTTP 401 ou 403).

## 7. Utilizar o Painel OJS

Prima **NVDA+Shift+O** para abrir a caixa de diálogo **OJS Monitor - Leitor**, escolha uma revista e prima **Enter** (ou clique em **Ler / Explorar**).

### 7.1 Ler uma Revista com Chave de API (Painel Privado)

Quando a revista selecionada tem uma chave de API configurada, o OJS Monitor abre o **Painel privado** diretamente numa janela HTML navegável acessível do NVDA com o título `<Nome da revista> — Painel OJS`.

O painel está organizado com uma hierarquia rigorosa de cabeçalhos (`h1` para a revista, `h2` para cada secção, `h3` para cada item) e sem emojis decorativos:

- **Cabeçalho**: Nome da revista, URL clicável, indicador de modo (`Painel privado`), data e hora da consulta formatadas no idioma do seu NVDA e descrição da revista, quando disponível.
- **Secção 1 — As minhas submissões** (apresentada em primeiro lugar):
  - Apresenta uma contagem resumida por etapa (por exemplo: `3 submissões: 1 em Revisão externa, 2 em Produção`).
  - Lista as submissões agrupadas por etapa do fluxo editorial. Cada entrada inclui o `#id` da submissão e a ligação para o fluxo editorial, autores, etapa do fluxo e etiqueta de estado, data de submissão, data da última atividade, resumo expansível (`Ler resumo completo`) e — sempre que fornecido pelo OJS 3.x — data de publicação, DOI, páginas, idioma, palavras-chave, assuntos, URL de publicação, ligação da licença e ligações diretas de composição/PDF.
- **Secção 2 — Artigos mais recentes da revista** (apresentada após as submissões):
  - Apresenta a contagem de artigos e cada publicação recente com título clicável, autores, data de publicação, sumário e resumo completo expansível. (quando os dados vêm da API do OJS, aparece o resumo completo expansível; feeds RSS/Atom costumam trazer apenas o sumário)

### 7.2 Ler uma Revista sem Chave de API (Explorador de Números e Recurso a Feed)

1. O extra consulta os números publicados da revista através da API REST do OJS.
2. Se forem listados números, abre-se a caixa de diálogo **Selecionar número para ler**. Escolha um número e prima **Enter** para carregar os respetivos artigos no painel.
3. Se a revista restringir a API do arquivo de números (devolvendo uma lista vazia sem erro de rede), o NVDA anuncia *"Arquivos restritos. A carregar os artigos mais recentes..."* e carrega automaticamente os artigos mais recentes do feed RSS/Atom da revista.
4. Se ocorrer um erro real de rede ou de servidor (tempo limite excedido, falha de DNS, HTTP 500), o NVDA anuncia o erro exato em vez de indicar que os arquivos estão restritos.

### 7.3 Navegar no Painel com o Modo de Navegação do NVDA

Na janela do painel, utilize as teclas padrão do Modo de navegação do NVDA:

- **H** / **Shift+H**: Mover entre cabeçalhos.
- **2**: Saltar entre as secções principais (*As minhas submissões*, *Artigos mais recentes da revista*).
- **3**: Saltar de uma submissão ou artigo para o seguinte.
- **K**: Saltar entre ligações (páginas de artigos, páginas do fluxo editorial, composições PDF, licenças).
- **Enter** ou **Espaço** em **Ler resumo completo**: Expandir ou recolher o resumo.
- **Escape**: Fechar a janela do painel.

## 8. Pesquisa Global e Filtros

A pesquisa global permite consultar várias revistas em paralelo recorrendo a um único pedido de rede ligeiro por revista.

### Exemplo Passo a Passo

1. Prima **NVDA+Shift+O**.
2. Clique em **Pesquisa global...** (ou prima **Alt+G**).
3. Em **Motor de pesquisa OJS**:
   - **Termo a procurar**: Escreva uma palavra-chave ou expressão, por exemplo `acessibilidade`.
   - **Filtro de ano (opcional, ex.: 2026)**: Deixe em branco para todos os anos ou introduza um ano com quatro dígitos, como `2026`.
   - **Âmbito da pesquisa**: Escolha **Apenas revistas monitorizadas** ou **Todas as revistas registadas**.
   - **Pesquisar nos campos**: Marque ou desmarque **Título**, **Autores**, **Sumário** e **Resumo** (os quatro estão marcados por predefinição).
4. Prima **Enter**. O NVDA anuncia o início da pesquisa e permanece em silêncio até à sua conclusão, anunciando então o total de correspondências e eventuais erros nas revistas.
5. Os resultados abrem-se numa janela HTML acessível:
   - O cabeçalho apresenta o termo pesquisado, os filtros ativos, o total de correspondências e a hora da consulta.
   - Cada revista recebe uma secção `h2` com o seu estado exato: `N encontrados`, `0 encontrados` ou `erro de rede: <motivo>` — as revistas com falha nunca são ocultadas silenciosamente.
   - Os artigos correspondentes são ordenados cronologicamente (do mais recente para o mais antigo) com ligações `h3`, autores, datas, sumários e resumos expansíveis.

## 9. Importar e Exportar Listas de Revistas

Em **Definições do NVDA → OJS Monitor - Gestor**:

- **Exportar lista...**: Guarda as revistas registadas num ficheiro `.json` e indica quantas revistas foram exportadas.
  - **Predefinição de segurança**: As chaves de API são **excluídas** dos ficheiros exportados por predefinição, permitindo partilhar a lista de revistas em segurança. Marque **Incluir chaves de API ao exportar** apenas ao criar uma cópia de segurança pessoal privada ou encriptada.
- **Importar lista...**: Carrega revistas a partir de um ficheiro `.json`, valida os URLs, ignora duplicados e indica quantas novas revistas foram importadas.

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

## 10. Privacidade e Utilização de Rede

- O extra liga-se apenas aos URLs das revistas OJS configurados explicitamente pelo utilizador.
- Quando uma chave de API está configurada para uma revista, é enviada exclusivamente ao servidor dessa revista através do cabeçalho HTTP `Authorization: Bearer <chave>`.
- Não é efetuada qualquer telemetria, análise de utilização ou monitorização externa por terceiros.
- As definições locais são guardadas na pasta de configuração de utilizador do NVDA (`ojs_monitor_storage.json`). No modo seguro do NVDA ou quando a gravação em disco não é permitida (`shouldWriteToDisk()` devolve `False`), o extra abstém-se de gravar em disco.

## 11. Limitações

- O **Painel privado** e o **Explorador de números** dependem da API REST do OJS 3.x (`/api/v1/submissions` e `/api/v1/issues`). Instalações mais antigas do OJS 2.x ou revistas com API REST desativada recorrerão a feeds RSS/Atom para artigos públicos.
- A **Pesquisa global** efetua um único pedido ligeiro por revista (feed RSS2 para revistas públicas ou `/api/v1/submissions` quando está definida uma chave de API), pelo que a cobertura da pesquisa depende dos itens expostos pelo feed ou pela API de cada revista.
- As **notificações automáticas de atualização em segundo plano** estão reservadas nas definições globais para uma versão futura e ainda não enviam alertas em segundo plano.

## 12. Resolução de Problemas

- **Falha na autenticação (HTTP 401)**: A sua chave de API é inválida ou expirou. Gere uma nova chave de API no seu perfil OJS e atualize-a nas Definições do NVDA.
- **Acesso negado (HTTP 403)**: A sua conta OJS ou chave de API não tem permissão para aceder ao ponto de acesso solicitado.
- **URL inválido. Utilize http:// ou https://**: Certifique-se de que o endereço da revista começa por `https://` (ou `http://`) e inclui um nome de domínio válido.
- **Feed RSS não encontrado**: Algumas revistas desativam o *WebFeedGatewayPlugin*. Experimente apontar o URL da revista diretamente para o endereço do feed RSS ou Atom se necessitar apenas de leitura pública, ou configure uma chave de API caso possua conta.
- **Erro de ligação / Tempo limite excedido**: Verifique a sua ligação à Internet ou confirme num navegador se o servidor da revista está atualmente operacional.

## 13. Licença e Autor

- **Versão**: 1.0.0
- **Autor**: Melhym Quemel ([mpquemel@gmail.com](mailto:mpquemel@gmail.com))
- **Repositório**: [https://github.com/mpquemel/ojs-monitor](https://github.com/mpquemel/ojs-monitor)
- **Licença**: GNU General Public License v2.0 (GPL-2.0)

## 14. Histórico de versões

### 1.0.0 (22/12/2026)

Primeira versão no NVDA Add-on Store.

- **Painel OJS** acessível, com as submissões privadas primeiro, agrupadas por etapa do fluxo editorial, seguidas dos artigos mais recentes da revista.
- **Pesquisa global** nas revistas monitorizadas ou em todas as registadas, com filtros de ano e de campos, um pedido por revista e estado explícito por revista.
- **Painel de configurações** com Testar ligação / Validar chave de API, Testar selecionado, validação de URL e importação/exportação JSON (chaves de API excluídas por padrão).
- **17 idiomas de interface**: ar, de, en, es, fr, it, ja, ko, nl, pl, pt_BR, pt_PT, ru, sv, tr, zh_CN, zh_TW.
- Interface e documentação traduzidas em 17 idiomas.
