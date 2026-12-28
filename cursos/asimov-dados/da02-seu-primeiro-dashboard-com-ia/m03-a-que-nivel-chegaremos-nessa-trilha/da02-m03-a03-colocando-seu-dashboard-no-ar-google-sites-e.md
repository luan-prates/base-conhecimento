---
tipo: material
curso: "Analista de Dados"
disciplina: "Seu Primeiro Dashboard com IA"
modulo: "A que nível chegaremos nessa trilha?"
aula: 3
titulo: "Colocando seu Dashboard no Ar: Google Sites e Cloudflare Pages"
duracao: ""
status: material
conteudo_id: 87575
video_id: ""
temas: []
---

# Colocando seu Dashboard no Ar: Google Sites e Cloudflare Pages

[Analista de Dados](../../00-analista-de-dados.md) › [Seu Primeiro Dashboard com IA](../da02-seu-primeiro-dashboard-com-ia.md) › [A que nível chegaremos nessa trilha?](da02-m03-a-que-nivel-chegaremos-nessa-trilha.md)

← [Compartilhando o seu dashboard](../m03-a-que-nivel-chegaremos-nessa-trilha/da02-m03-a02-compartilhando-o-seu-dashboard.md) · [Como garantir que a análise está correta?](../m03-a-que-nivel-chegaremos-nessa-trilha/da02-m03-a04-como-garantir-que-a-analise-esta-correta.md) →

Material: <https://drive.google.com/file/d/1wnk87dE-Buvqg5vAD4QK8BfnCWcKrrEm/view?usp=sharing>

## Conteúdo

#### Introdução

Nesta aula você aprenderá a colocar um dashboard estático no ar usando dois serviços gratuitos: o Google Sites e o Cloudflare Pages. Ao final, você terá um link que pode enviar a qualquer pessoa, sem precisar mandar o arquivo HTML por e-mail ou WhatsApp.

Esse caminho serve para dashboards estáticos, aqueles em que tudo (dados, gráficos e estilo) está dentro de um único arquivo HTML, como os que construímos no início do curso. Para um dashboard dinâmico, ligado a um banco de dados, a publicação exige servidor, login e domínio próprio, e esse é um tema à parte. Se o seu caso é testar uma ideia ou distribuir um relatório semanal ou mensal, um dashboard estático publicado por um dos métodos abaixo costuma resolver.

#### Antes de Começar

Você precisa de três coisas:

- O arquivo HTML do seu dashboard, salvo no computador. Ele deve ser um arquivo único e autocontido, sem depender de outras pastas ou imagens locais.
- Uma conta Google gratuita, para o Google Sites.
- Uma conta gratuita na Cloudflare, para o Cloudflare Pages. Você cria em cloudflare.com, com e-mail e senha.

Uma dica antes de subir: abra o HTML no navegador do seu computador e confirme que ele aparece completo. O que aparece ali é o que vai aparecer no ar. Os serviços mudam o visual das telas com o tempo, então se algum botão estiver em outro lugar, procure pelo nome citado no passo.

#### Parte 1: publicando no Google Sites

O Google Sites monta uma página em branco e deixa você colar o código do dashboard dentro dela. A vantagem é que o controle de acesso usa contas Google, sem configuração extra.

1. Acesse [sites.google.com](https://sites.google.com) com a sua conta Google. Se preferir, pesquise “Google Sites” no Google.

2. Clique em **Site em branco** (o modelo “Site em branco”) para começar um novo site.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/image-6.png)

3. O site vem com um bloco de exemplo. Apague-o clicando no ícone da lixeira.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/image-7.png)

4. No painel da direita, na aba **Inserir**, clique em **Incorporar**.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/image-8.png)

5. Na janela que abrir, escolha a aba **Incorporar código**.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/image-9.png)

1. Abra o arquivo HTML do dashboard em um editor de texto (o Bloco de Notas serve), selecione todo o conteúdo com Ctrl+A e copie com Ctrl+C.
2. Cole o código na caixa do Google Sites e clique em Avançar. Uma prévia do dashboard aparece.
3. Se estiver certo, clique em Inserir.
4. O dashboard entra em um quadrado pequeno. Arraste as bordas e os cantos do bloco para ampliá-lo até ocupar a largura e a altura que quiser. Confira a página inteira, pois o bloco pode cortar o final do dashboard se ficar baixo demais.

![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/image-10-1024x477.png)

##### Publicar

1. Clique em **Publicar**, no canto superior direito.

2. Escolha o endereço do site. O nome que você digitar vira parte do link, no formato `sites.google.com/view/nome-escolhido`. O Google também sugere um domínio profissional próprio, mas isso é opcional e não é necessário aqui.

3. Clique em **Publicar** para confirmar. O site já está no ar.

4. Para abrir a versão publicada, clique na seta ao lado de **Publicar** e escolha **Ver site publicado**.

Sempre que você alterar o dashboard, clique em **Publicar** de novo. As edições só vão para o link depois disso.

##### Quem Pode Ver

Na tela de publicação, o botão Gerenciar abre as configurações de acesso.

- Para deixar o dashboard público, mantenha a opção de que qualquer pessoa com o link pode ver. Quem receber o endereço acessa direto.
- Para restringir, remova o link público. Assim, só você e as pessoas que você adicionar pelo e-mail Google conseguem abrir.
- Para dar acesso a alguém específico, digite o e-mail da pessoa no campo de compartilhamento.

Para testar o bloqueio, abra o link em uma janela anônima. Se o site estiver restrito, o Google pede login. A pessoa convidada precisa entrar com a conta cujo e-mail você cadastrou.

Dois detalhes que você vai notar: o dashboard aparece com margens brancas ao redor, porque a página do Google Sites tem espaçamento próprio, e o resultado pode variar um pouco do que você via ao abrir o arquivo direto no navegador. Isso não afeta os dados. Se um trecho do dashboard não carregar, o mais comum é que o HTML dependa de algum recurso externo (uma fonte, uma biblioteca, uma imagem) que precisa estar acessível pela internet.

#### Parte 2: publicando no Cloudflare Pages

No Cloudflare Pages você envia o arquivo HTML e recebe um endereço no formato nome-do-projeto.pages.dev. Diferente do Google Sites, o dashboard ocupa a tela toda, sem margens.

##### Prepare o Arquivo

O Cloudflare procura um arquivo chamado exatamente index.html como página inicial. Se o seu dashboard tem outro nome, como dashboard_vendas.html, renomeie para index.html antes de enviar. Sem esse nome, o link abre vazio ou com erro.

##### Passo a Passo

1. Entre em dash.cloudflare.com com a sua conta.

2. No menu lateral, abra Computes e em seguida clique em Workers & Pages.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/image-16.png)

3. Clique em Create application (Criar aplicativo). A tela mostra várias opções de projeto, siga com Upload your static files.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/image-12-1024x161.png)![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/image-13-1024x455.png)

4. Arraste o index.html para dentro do quadro de upload. Você também pode arrastar uma pasta, se o dashboard tiver mais arquivos.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/image-17.png)

5. Digite o nome do site. Ele vira o início do link. Em seguida, clique em **Deploy**.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/image-14.png)

6. Ao terminar o deploy, a Cloudflare mostra o endereço do projeto. Clique em **Visit site** (visitar site) para ver o dashboard no ar.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/image-15-1024x143.png)

##### Atualizando o Dashboard

Para subir uma versão nova, abra o projeto e clique em New deployment (criar nova implantação) e envie o novo index.html. O endereço continua o mesmo.

##### Quem Pode Ver

Por padrão, o dashboard no Cloudflare Pages é público: qualquer pessoa com o link acessa.

Para limitar o acesso, a Cloudflare oferece o Cloudflare Access, dentro da área Zero Trust. Nele você cria uma regra que libera só e-mails específicos ou um domínio de e-mail, e quem abrir o link precisa fazer login. A configuração é feita na aba Access.

#### Google Sites ou Cloudflare Pages: qual escolher?

Escolha o Google Sites quando o dashboard for interno e você quiser controlar o acesso por e-mail sem configurar nada. Escolha o Cloudflare Pages quando quiser um link limpo, com o dashboard ocupando a tela inteira, ou uma página pública simples.

| Critério | Google Sites | Cloudflare Pages |
|---|---|---|
| Conta necessária | Google | Cloudflare |
| Como envia o dashboard | Cola o código em um bloco “Incorporar” | Arrasta o arquivo `index.html` |
| Endereço | `sites.google.com/view/nome` | `nome.workers.dev` |
| Visual | Bloco dentro da página, com margens brancas | Página inteira, sem margens |
| Acesso restrito | Simples: convida e-mails Google | Exige configurar o Cloudflare Access |
| Atualizar | Editar o bloco e clicar em Publicar | Criar novo deployment com o arquivo novo |

#### Problemas Comuns e Como Resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O link do Cloudflare abre vazio ou dá erro 404 | O arquivo não se chama `index.html` | Renomeie o arquivo e crie um novo deployment |
| O Google Sites mostra o dashboard cortado | O bloco de incorporação está pequeno | Arraste as bordas do bloco para aumentar largura e altura e publique de novo |
| Alterei o dashboard, mas o link continua igual | A mudança não foi publicada | No Google Sites, clique em Publicar. No Cloudflare, crie um novo deployment |
| O Google Sites pede login para quem recebeu o link | O site está restrito | Em Gerenciar, deixe o acesso público ou adicione o e-mail da pessoa |
| Gráficos ou fontes não aparecem no ar | O HTML usa arquivos locais ou bibliotecas que não estão acessíveis | Gere o dashboard de novo pedindo à IA que inclua tudo em um único arquivo HTML |
| O upload no Cloudflare não aceita o arquivo | Passou de 25 MiB ou de 1.000 arquivos | Reduza o tamanho, remova arquivos inúteis ou comprima em ZIP |

Se a tela do serviço estiver diferente da descrita aqui, procure pelo nome do botão citado no passo a passo. Os nomes e a posição dos menus mudam com o tempo, mas o processo continua o mesmo: enviar o HTML e publicar.

> **Boa prática: consulte sempre a documentação oficial.** Serviços como o Google Sites e o Cloudflare mudam telas, nomes de botões e limites com frequência, e a documentação oficial é a fonte mais atualizada para conferir cada passo. Quando algo não sair como descrito aqui, ou quando quiser ir além (domínio próprio, controle de acesso, novos recursos), abra a documentação e siga por ela. Para a Cloudflare, o ponto de partida é a [documentação de Workers e Pages](https://developers.cloudflare.com/workers/). Acostumar-se a ler a documentação é um hábito que economiza tempo e evita depender de tutoriais desatualizados.

#### Resumo e Próximos Passos

Publicar um dashboard estático leva poucos minutos: no Google Sites, você cola o HTML em um bloco de código e clica em Publicar; no Cloudflare Pages, você renomeia o arquivo para `index.html`, arrasta para a tela de upload e clica em Deploy site. Nos dois casos, o acesso pode ser público ou restrito, e para atualizar basta publicar de novo.

Quando o projeto crescer e precisar de dados sempre atualizados, login, domínio próprio e servidor, será hora de uma estrutura com front-end, back-end e banco de dados. Por enquanto, o dashboard estático já cobre muitos casos. Na próxima aula, vamos ver como garantir que a análise da IA está correta e que os dados do dashboard são confiáveis.

---

← [Compartilhando o seu dashboard](../m03-a-que-nivel-chegaremos-nessa-trilha/da02-m03-a02-compartilhando-o-seu-dashboard.md) · [Como garantir que a análise está correta?](../m03-a-que-nivel-chegaremos-nessa-trilha/da02-m03-a04-como-garantir-que-a-analise-esta-correta.md) →
