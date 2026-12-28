---
tipo: material
curso: "AI Designer"
disciplina: "O Método para Criar Designs Absurdos com IA"
modulo: "Ferramentas essenciais para a formação"
aula: 5
titulo: "Instalando skills do GitHub no Antigravity IDE"
duracao: ""
status: material
conteudo_id: 89965
video_id: ""
temas: []
---

# Instalando skills do GitHub no Antigravity IDE

[AI Designer](../../00-ai-designer.md) › [O Método para Criar Designs Absurdos com IA](../ad02-o-metodo-para-criar-designs-absurdos-com-ia.md) › [Ferramentas essenciais para a formação](ad02-m03-ferramentas-essenciais-para-a-formacao.md)

← [Antigravity (e outras ferramentas para AI)](../m03-ferramentas-essenciais-para-a-formacao/ad02-m03-a04-antigravity-e-outras-ferramentas-para-ai.md) · [A skill de $1000](../m03-ferramentas-essenciais-para-a-formacao/ad02-m03-a06-a-skill-de-1000.md) →

Material: <https://drive.google.com/file/d/1-u-S5HIllqYXxweUAyLtafJz9EgJciUP/view?usp=sharing>

## Conteúdo

Nesta aula você vai pegar uma skill pronta, publicada por alguém no GitHub, e fazê-la funcionar dentro do Antigravity IDE. Instalar uma skill é, no fundo, copiar uma pasta para o lugar certo. Por isso, a aula se concentra em duas coisas: saber qual é esse lugar e conferir, a cada passo, se a pasta chegou lá.

Você não vai precisar de Git, terminal nem conhecimento de programação. Todo o processo usa o navegador, o Explorador de Arquivos do computador e o próprio Antigravity.

Ao final, você vai saber:

1. O que é o Antigravity IDE e o que são skills.
2. Em quais pastas o Antigravity procura skills.
3. Como baixar uma skill do GitHub e instalá-la manualmente.
4. Como testar a skill e resolver os problemas mais comuns.

#### Antes de começar

Para acompanhar a aula, você precisa do Antigravity IDE instalado e aberto, com login feito na sua conta Google. O download é gratuito em [antigravity.google/download](https://antigravity.google/download) e há versões para Windows, macOS e Linux.

Confira também se o painel do agente está visível. É a área de conversa com a IA, na lateral direita do IDE. Se você consegue mandar uma mensagem e receber uma resposta, está tudo pronto.

Dois termos vão aparecer bastante ao longo da aula:

- **Projeto** é uma pasta do seu computador que você abriu no Antigravity. Ela não precisa ter código; uma pasta vazia já serve.
- **Raiz do projeto** é essa pasta principal, a que aparece no topo do explorador de arquivos do IDE. Quando a aula pede para criar algo na raiz, significa criar diretamente dentro dela, e não dentro de uma subpasta.

#### O que é o Antigravity IDE

O Antigravity IDE é o editor de código com agentes de IA do Google, lançado em 18 de novembro de 2025. Ele é baseado no VS Code, então quem já usou o VS Code reconhece a interface, com o explorador de arquivos à esquerda, o editor no centro e o terminal embaixo.

O que muda é o agente embutido. Em vez de só sugerir a próxima linha de código, ele planeja a tarefa, edita vários arquivos e roda comandos. No fim, entrega o que chama de “artefatos”, como planos, diffs e capturas de tela, para você revisar o que foi feito.

O Google oferece o Antigravity em três formatos: o app Antigravity 2.0, a CLI, que roda no terminal, e o IDE. Esta aula usa o IDE, mas as skills funcionam da mesma forma nos três.

#### O que são skills

Uma skill é uma pasta com um arquivo `SKILL.md` dentro. Esse arquivo traz instruções que o agente segue quando faz um tipo específico de tarefa, como um manual de procedimento que ele consulta só quando precisa.

As skills seguem um padrão aberto, então a mesma skill também funciona no Claude Code, no Cursor e em outras ferramentas.

Além do `SKILL.md`, que é obrigatório, uma skill pode trazer outros arquivos de apoio. Uma estrutura comum é esta:

```
minha-skill/
├── SKILL.md      # obrigatório: instruções + metadados
├── scripts/      # opcional: scripts Python, Bash ou Node
├── examples/     # opcional: exemplos de entrada e saída
└── resources/    # opcional: modelos, textos, dados
```

```
minha-skill/├── SKILL.md      # obrigatório: instruções + metadados├── scripts/      # opcional: scripts Python, Bash ou Node├── examples/     # opcional: exemplos de entrada e saída└── resources/    # opcional: modelos, textos, dados
```

No início de cada conversa, o agente vê apenas a lista de skills instaladas, com o nome e a descrição de cada uma. Quando o seu pedido combina com alguma descrição, ele abre o `SKILL.md` completo e segue as instruções.

Essa ordem explica um detalhe do Passo 6. Uma conversa que já estava aberta montou a lista antes da instalação e, por isso, não sabe que a skill nova existe.![Fluxo de como o agente usa uma skill](https://hub.asimov.academy/wp-content/uploads/2026/10/como-agente-usa-skill.png)

#### Onde as skills ficam

O Antigravity IDE procura skills em dois lugares: um dentro do projeto e outro na sua pasta de usuário.

| Escopo | Pasta | Quando usar |
|---|---|---|
| Projeto | `<raiz-do-projeto>/.agents/skills/<nome-da-skill>/` | A skill só faz sentido naquele projeto, ou você quer versioná-la no Git para o time todo usar |
| Global | `~/.gemini/config/skills/<nome-da-skill>/` | A skill é útil em qualquer projeto (formatar commits, revisar código etc.) |
![Comparação entre instalação de skill no projeto e global](https://hub.asimov.academy/wp-content/uploads/2026/10/escopos-projeto-global.png)

Na primeira instalação, use o escopo de projeto. Todo o processo acontece dentro do Antigravity, e você acompanha o resultado no explorador do IDE. O escopo global envolve pastas ocultas do sistema e aparece como opção no fim do Passo 4.

Repare que o nome da pasta é `.agents`, com ponto no início e “s” no final. O ponto faz parte do nome, e esquecê-lo é um dos erros mais comuns.

No caminho global, o `~` representa a sua pasta de usuário. Em cada sistema, essa pasta fica no seguinte caminho:

| Sistema | Caminho da pasta global de skills |
|---|---|
| Windows | `C:\Users\<seu-usuário>\.gemini\config\skills\` |
| macOS | `/Users/<seu-usuário>/.gemini/config/skills/` |
| Linux | `/home/<seu-usuário>/.gemini/config/skills/` |

#### Passo a passo: instalando uma skill baixada do GitHub

O exemplo desta aula é a skill [extract-ds](https://github.com/rtadewald/skills/tree/main/extract-ds), do repositório [rtadewald/skills](https://github.com/rtadewald/skills). Ela transforma um site local já pronto em um catálogo de design system. Para isso, copia o projeto, troca os textos de marketing por Lorem Ipsum e monta uma página `design-system.html` com as abas Overview e Components, pedindo sua aprovação a cada etapa. O processo de instalação é o mesmo para qualquer outra skill.

##### Passo 1: crie e abra uma pasta de projeto

Se você ainda não tem um projeto, crie um agora:

1. No Explorador de Arquivos (Windows) ou no Finder (macOS), crie uma pasta vazia, por exemplo `Documentos/meu-primeiro-projeto`.
2. No Antigravity, abra o menu **File > Open Folder**.

![Menu File do Antigravity com a opção Open Folder destacada](https://hub.asimov.academy/wp-content/uploads/2026/10/ide-01-open-folder.png)

1. Na janela que abrir, navegue até a pasta que você criou, clique uma vez nela e depois em **Select folder**.

![Janela Open Folder com a pasta meu-primeiro-projeto selecionada](https://hub.asimov.academy/wp-content/uploads/2026/10/ide-02-selecionar-pasta.png)

1. O Antigravity pergunta se você confia nos autores dos arquivos da pasta. Como a pasta é sua, clique em **Yes, I trust the authors**. Se escolher a outra opção, o projeto abre em modo restrito e o agente fica limitado.

![Janela de confiança do Antigravity com o botão Yes, I trust the authors](https://hub.asimov.academy/wp-content/uploads/2026/10/ide-03-confiar.png)

Com o projeto aberto, o nome `meu-primeiro-projeto` aparece no topo do explorador de arquivos, à esquerda, como destacado na imagem. Essa é a raiz do projeto. O painel do agente fica no lado direito da janela.![Antigravity com o projeto vazio aberto e o nome do projeto destacado no explorador](https://hub.asimov.academy/wp-content/uploads/2026/10/ide-04-projeto-aberto.png)

##### Passo 2: localize a pasta da skill no repositório

No GitHub, a skill é a pasta que contém o arquivo `SKILL.md`. É essa pasta que você vai copiar, inteira, com tudo o que estiver dentro.

Um repositório pode ter uma skill só ou dezenas delas, cada uma em sua própria pasta. No `rtadewald/skills`, a skill que usaremos está em `extract-ds`. Antes de instalar qualquer skill, abra o `SKILL.md` e leia a descrição para ter certeza de que ela faz o que você procura.![Lista de pastas do repositório rtadewald/skills com a pasta extract-ds destacada](https://hub.asimov.academy/wp-content/uploads/2026/10/github-01-pasta-skill.png)

##### Passo 3: baixe e extraia o repositório

1. Abra [github.com/rtadewald/skills](https://github.com/rtadewald/skills).
2. Clique no botão verde **Code** e depois em **Download ZIP**.

![Menu do botão Code no GitHub com a opção Download ZIP destacada](https://hub.asimov.academy/wp-content/uploads/2026/10/github-02-download-zip.png)

1. Extraia o arquivo. No Windows, clique com o botão direito no ZIP baixado e escolha **Extrair tudo**. No macOS, dê dois cliques no ZIP.
2. Abra a pasta extraída e navegue até encontrar a pasta `extract-ds`.

Dentro de `extract-ds`, você deve ver o arquivo `SKILL.md` e a pasta `references`. No Windows, o “Extrair tudo” costuma criar uma pasta repetida, como `skills-main\skills-main\extract-ds`. Isso é normal, basta continuar entrando nas pastas até chegar em `extract-ds`.

> Quem já usa Git pode trocar os itens 2 e 3 por `git clone https://github.com/rtadewald/skills.git`. O resultado é o mesmo.

##### Passo 4: crie a pasta `.agents/skills` pelo Antigravity

Faça este passo dentro do Antigravity, e não no Explorador de Arquivos do sistema. Pastas que começam com ponto ficam ocultas no Windows e no macOS, mas aparecem normalmente no explorador do IDE.

1. No explorador de arquivos do Antigravity, passe o mouse sobre o nome do projeto, no topo.
2. Clique no ícone de nova pasta (**New Folder…**), que tem o desenho de uma pasta com um sinal de “+”.

![Ícone New Folder destacado ao lado do nome do projeto](https://hub.asimov.academy/wp-content/uploads/2026/10/ide-05-new-folder.png)

1. Uma caixa de texto aparece no explorador, logo abaixo do nome do projeto. Digite `.agents/skills`. A barra no meio do nome faz o IDE criar as duas pastas de uma vez, uma dentro da outra.
2. Pressione Enter.

O explorador passa a mostrar `.agents` logo abaixo do nome do projeto e, dentro dela, a pasta `skills`.![Explorador mostrando a pasta .agents com a pasta skills dentro](https://hub.asimov.academy/wp-content/uploads/2026/10/ide-07-pastas-criadas.png)

Se `.agents` apareceu dentro de outra pasta, você clicou numa subpasta antes de criar. Apague a pasta e repita o passo clicando no nome do projeto.

> Para instalar a skill no escopo global, valendo para todos os projetos, a pasta de destino é `~/.gemini/config/skills/`. Para chegar até ela, ative a exibição de itens ocultos. No Windows, use **Exibir > Mostrar > Itens ocultos** no Explorador de Arquivos; no macOS, pressione **Cmd + Shift + .** no Finder. Se a pasta `skills` não existir dentro de `.gemini/config/`, crie-a.

##### Passo 5: copie a pasta da skill

1. Deixe a janela do Explorador de Arquivos, com a pasta `extract-ds` visível, ao lado da janela do Antigravity.
2. Arraste a pasta `extract-ds` e solte em cima da pasta `skills`, no explorador do Antigravity.

![Explorador com a pasta extract-ds dentro de .agents/skills e o SKILL.md aberto no editor](https://hub.asimov.academy/wp-content/uploads/2026/10/ide-08-skill-instalada.png)

O erro mais comum nesta etapa está na quantidade de níveis. O `SKILL.md` precisa estar dentro de `extract-ds`, e `extract-ds` precisa estar diretamente dentro de `skills`. Se aparecer `skills/skills-main/extract-ds/` ou `skills/extract-ds/extract-ds/`, arraste a pasta `extract-ds` correta para cima de `skills` e apague a que sobrou.![Estrutura de pastas certa e dois erros comuns](https://hub.asimov.academy/wp-content/uploads/2026/10/estrutura-certa-errada.png)

##### Passo 6: abra uma nova conversa com o agente

Como o agente monta a lista de skills no início da conversa, abra uma conversa nova depois de instalar. Para isso, clique no botão **+**, no canto superior direito do painel do agente.![Botão + de nova conversa destacado no topo do painel do agente](https://hub.asimov.academy/wp-content/uploads/2026/10/ide-09-nova-conversa.png)

#### Testando a skill instalada

##### Teste 1: a skill aparece na lista?

Na conversa nova, envie a pergunta *“Quais skills estão disponíveis neste projeto?”*. A resposta deve citar a `extract-ds` como skill do projeto, na pasta `.agents/skills/`, separada das skills que já vêm com o Antigravity.![Resposta do agente listando extract-ds como skill do projeto](https://hub.asimov.academy/wp-content/uploads/2026/10/ide-10-agente-lista-skills.png)

Se a `extract-ds` não aparecer, consulte a tabela de problemas comuns antes de continuar.

##### Teste 2: a skill funciona na prática?

A extract-ds trabalha a partir de um site já pronto. Se você não tem um, peça ao próprio agente para criar um site de exemplo dentro de uma subpasta do projeto:

1. Na conversa, envie a mensagem: *“Crie um site simples de uma página para uma cafeteria fictícia chamada Café Aurora, com HTML e CSS, na pasta meu-site.”*
2. Quando terminar, o agente lista os arquivos que criou e mostra os botões **Reject all** e **Accept all**, logo acima da caixa de mensagem. Clique em **Accept all** para manter os arquivos.

![Resposta do agente com o site criado e o botão Accept all destacado](https://hub.asimov.academy/wp-content/uploads/2026/10/ide-11-site-criado.png)

1. O explorador agora mostra `meu-site/index.html`. Para ver o site, clique com o botão direito em `index.html`, escolha **Reveal in File Explorer** (ou **Reveal in Finder**, no macOS) e dê dois cliques no arquivo para abri-lo no navegador.

O site fica numa subpasta porque a extract-ds cria o catálogo ao lado do site. Com o site em `meu-site/`, o catálogo também fica dentro do projeto e aparece no explorador.![Onde a extract-ds cria o catálogo conforme a posição do site](https://hub.asimov.academy/wp-content/uploads/2026/10/site-ao-lado.png)

Com o site pronto, chame a skill pelo nome e diga onde ele está:

1. Envie: *“Use a skill extract-ds para criar um design system a partir do site na pasta meu-site.”*
2. O agente verifica se o site abre direto no navegador (`file://`) ou se precisa de um servidor local. Um site simples como o do exemplo abre direto. No outro caso, ele perguntaria se você quer adaptar o projeto.
3. Em seguida, ele cria a pasta `<nome-da-marca>-design-system/` ao lado de `meu-site` (no exemplo, `cafe-aurora-design-system/`), com o arquivo `design-system.html`, e para à espera da sua aprovação da aba Overview. Clique em **Accept all** para manter os arquivos, como no item 2.

![Explorador com a pasta cafe-aurora-design-system ao lado de meu-site e o agente pedindo aprovação do Overview](https://hub.asimov.academy/wp-content/uploads/2026/10/ide-12-aprovacao-overview.png)

1. A skill não abre o navegador sozinha, então a conferência visual fica com você. No explorador, clique com o botão direito em `design-system.html`, escolha **Reveal in File Explorer** e dê dois cliques no arquivo que aparece selecionado.
2. Se o resultado estiver de acordo, responda na conversa algo como *“Aprovado, pode seguir para Components.”* Só então o agente monta a segunda aba e para mais uma vez, para a aprovação final.

Se o agente seguir esse roteiro sem que você explique o processo, a skill foi carregada. Se ele seguir outro caminho, consulte a tabela a seguir.

#### Problemas comuns e cuidados

| Sintoma | Causa provável | Como resolver |
|---|---|---|
| A skill não aparece na lista | Pasta extra no meio do caminho, comum ao extrair um ZIP (`.agents/skills/skills-main/extract-ds/`) | Deixe o `SKILL.md` exatamente em `.agents/skills/extract-ds/SKILL.md` (veja o Passo 5) |
| A skill não aparece na lista | A conversa já estava aberta antes da instalação | Abra uma conversa nova no painel do agente |
| A skill não aparece na lista | Pasta criada no lugar errado (dentro de uma subpasta, ou fora do projeto aberto) | Confirme que `.agents` aparece logo abaixo do nome do projeto no explorador do IDE |
| A skill não aparece na lista | Nome da pasta digitado errado (`agents`, `.agent`, `.Agents`) | Renomeie para `.agents`, com ponto no início, “s” no final e tudo minúsculo |
| A skill aparece, mas nunca é usada | O pedido não combina com a descrição da skill | Cite a skill pelo nome no pedido, como no Teste 2 |
| O agente diz que não encontrou o site | O pedido não indica onde está o site | Diga o nome da pasta do site no pedido (“o site na pasta meu-site”) |
| A pasta do design system não aparece no explorador | O site estava na raiz do projeto, e o catálogo foi criado ao lado dele, fora do projeto | Coloque o site numa subpasta do projeto e repita o pedido |
| A skill falha ao rodar um script | Falta alguma dependência (Python, uma biblioteca) | Leia o README do repositório e instale o que ele pede |
| Não acho a pasta `.agents` no Explorador de Arquivos | Pastas que começam com ponto ficam ocultas no sistema | Use o explorador do Antigravity, que mostra a pasta, ou ative os itens ocultos (veja o Passo 4) |

Se nada disso resolver, tire dois prints antes de pedir ajuda: um do explorador do Antigravity com as pastas `.agents`, `skills` e `extract-ds` expandidas, e outro da resposta do agente à pergunta *“Quais skills estão disponíveis neste projeto?”*. Essas duas imagens costumam mostrar em que ponto a instalação deu errado.

Tome cuidado com a segurança. Uma skill pode conter scripts que o agente executa no seu computador. Antes de instalar uma skill de um repositório que você não conhece, abra o `SKILL.md` e os arquivos da pasta `scripts/` e veja o que eles fazem. Dê preferência a repositórios oficiais ou populares e desconfie de skills que pedem para baixar ou executar coisas da internet.

#### Fontes oficiais para consulta

- [Agent skills — documentação oficial do Google Antigravity](https://antigravity.google/docs/skills)
- [Antigravity IDE — visão geral (documentação oficial)](https://antigravity.google/docs/ide/overview/)
- [Criação de habilidades do Google Antigravity — Google Codelabs](https://codelabs.developers.google.com/getting-started-with-antigravity-skills?hl=pt-br)
- [Skill de exemplo extract-ds (rtadewald/skills)](https://github.com/rtadewald/skills/tree/main/extract-ds)

---

← [Antigravity (e outras ferramentas para AI)](../m03-ferramentas-essenciais-para-a-formacao/ad02-m03-a04-antigravity-e-outras-ferramentas-para-ai.md) · [A skill de $1000](../m03-ferramentas-essenciais-para-a-formacao/ad02-m03-a06-a-skill-de-1000.md) →
