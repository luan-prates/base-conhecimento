---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD em um projeto prático"
aula: 5
titulo: "Playwright-cli e potenciais problemas"
duracao: "05:23"
status: transcrita
conteudo_id: 17783
video_id: "d4a2d645-ec09-4d61-8772-dbb4d477ab88"
temas: []
---

# Playwright-cli e potenciais problemas

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD em um projeto prático](fc09-m03-sdd-em-um-projeto-pratico.md)

← [Feature de autenticação e guidance](../m03-sdd-em-um-projeto-pratico/fc09-m03-a04-feature-de-autenticacao-e-guidance.md) · [Acessando feature e entendendo problemas](../m03-sdd-em-um-projeto-pratico/fc09-m03-a06-acessando-feature-e-entendendo-problemas.md) →

## Resumo da plataforma

### Playwright CLI como alternativa ao uso via MCP
Playwright CLI é uma forma de operar o Playwright orientada ao uso por agentes de IA via linha de comando e skills, em vez da interação predominante via MCP. Retomando o uso anterior do Playwright para automação visual, a diferença nova aqui está no canal de operação: o agente passa a executar capacidades do navegador por comandos e instruções encapsuladas em uma skill. Isso tende a melhorar velocidade e fluidez de execução em certos fluxos agentivos, especialmente quando o objetivo é testar ou inspecionar a aplicação sem depender da mediação típica do MCP.

### Execução em Headless Mode e inspeção opcional
Com Playwright CLI, o navegador pode rodar em Headless Mode, isto é, como processo sem abrir a interface gráfica na tela. Esse modo reduz atrito operacional e favorece automações rápidas, porque o agente consegue executar navegação e testes sem ocupar a sessão visual do desenvolvedor. Quando for necessário inspecionar o comportamento, ainda é possível pedir a abertura do navegador e observar diretamente o que está sendo executado.

### Preview em ambientes como Cloud Desktop e comportamento semelhante no Codex
Em ambientes como Cloud Desktop, a execução pode ser acompanhada por um preview do que está sendo desenvolvido. Esse preview funciona como apoio de observabilidade, permitindo verificar o resultado da automação mesmo quando a interação principal ocorre por CLI. O mesmo padrão tende a se repetir em ferramentas como Codex, desde que a skill correspondente esteja instalada e disponível no ambiente.

### Erro comum de instalação: Playwright normal no lugar do Playwright CLI
O ponto mais sensível da instalação é distinguir o pacote correto. Em vez de instalar apenas o Playwright padrão, é necessário usar a variante de CLI com a referência adequada, porque muitos modelos interpretam o pedido de forma imprecisa e instalam o pacote errado. Esse erro é relevante porque o Playwright normal não entrega automaticamente o fluxo baseado em skill que o agente precisa para operar da forma descrita aqui.

### Instalação da skill com `playwright-cli install --skills`
Depois da instalação do Playwright CLI, o comando `playwright-cli install --skills` adiciona ao computador a skill que expõe essas capacidades ao agente. A skill é a ponte prática entre o agente e os comandos de automação: sem ela, o binário pode existir, mas o fluxo agentivo fica incompleto. Quando a skill está presente, o agente consegue usar o Playwright CLI para testar a aplicação de forma integrada ao ambiente de desenvolvimento.

### Capacidades expostas pela skill
A skill do Playwright CLI reúne referências e operações como geração de testes, `storage state`, `tracing`, `video recording`, navegação, uso de teclado e mouse, manipulação de abas, acesso a `network`, `dev tools` e captura de snapshots. Isso concentra em um único ponto operacional várias capacidades úteis para validação funcional e inspeção do browser. Em vez de o agente improvisar comandos isolados, ele passa a atuar sobre um conjunto de ações já organizadas e documentadas.

### Sinais de problema em saídas geradas pelo agente
Quando o agente entrega um sumário com etapas como fundação, estágios, rotas, testes de integração e instruções locais para subir banco, copiar `.env`, rodar migração, iniciar a aplicação e executar testes, vale inspecionar se isso corresponde de fato ao contexto do projeto. A preocupação aqui não é com os comandos em si, mas com a possibilidade de a IA produzir uma sequência plausível sem estar ancorada no guidance correto. Esse tipo de desvio é comum em fluxos agentivos: a saída parece organizada, porém pode introduzir dependências, etapas ou infraestrutura que não eram necessárias.

## Transcrição

**[00:00]** Bom, pessoal, enquanto o Claudio está desenvolvendo as coisas aqui para a gente, o que acontece? Eu quero falar rapidamente do Playwright CLI. O que acontece é o seguinte, nós temos o projeto Playwright. O Playwright possibilita que um navegador seja aberto e fazer com que, através de MCPs, que é a forma mais utilizada, você consiga navegar na página e tudo mais. Porém, existe... Um projeto chamado Playwright-CLI. Esse projeto, o Playwright-CLI, ele foi feito focado mais para quê? Para trabalhar com agentes de A, usando CLI e com skills ao invés de usar o MCP.

**[00:53]** Usar MCP é super relevante, é importante, tem diversas formas que... O agente consegue interagir. Mas, pra velocidade, entendeu? E a forma de como trabalhar com o Playwright, usar o Playwright CLI, pelo menos pra mim, tá sendo algo, assim, muito, mas muito mais bacana, tá? Então, de forma geral, eu hoje estou usando muito mais o Playwright CLI do que o Playwright MCP. Tanto o Playwright normal, né? com o Playwright CLI, você pode rodar ele em Headless Mode, ou seja, ele não precisa ficar abrindo o navegador na tela do seu computador, ele abre como um processo, mas se você quiser, você pode pedir para ele abrir o navegador, daí você vê o que ele está trabalhando.

**[01:38]** Eu também, depois eu vou mostrar para vocês, no caso do Cloud, tá? Ele tem a aplicação do Cloud Desktop, onde você pode trabalhar por lá, e lá ele tem um preview. do que ele está sendo desenvolvido, onde ele gera um arquivo pontuante, tá? Tem o Codex também, que o comportamento dele, nesse caso, vai ser basicamente o mesmo, uma vez que você tem skill instalada, tá? Como é que funciona essa skill aqui? Uma coisa que você tem que tomar cuidado é que gera muita confusão na hora que você pede para instalar o Playwright CLI, porque normalmente quando a gente vai instalar o Playwright, a gente coloca npm install -g Playwright, barra latest ou alguma coisa desse tipo, mas nesse caso tem que ter o barra CLI arroba latest.

**[02:28]** Por que que eu tô dando e falando esse detalhe aqui pra você, galera? Eu tô falando isso porque grande parte dos modelos, quando você pede pra instalar, mesmo que você fale instale o Playwright CLI, ele vai lá e instala o Playwright normal. Aconteceu comigo um monte de vezes, então só tô dando esse detalhe aqui. E junto... com o Playwright CLI, quando você pede para ele instalar, você pode dar um, depois que você instalou, você pode dar um Playwright CLI install --skills. Quando você faz isso, ele vai instalar a skill no seu computador, de forma que você pode utilizar. E uma vez que você tem essa skill, essa skill faz com que o agente consiga utilizar o Playwright CLI para testar.

**[03:14]** A sua aplicação, Tá? Então, é basicamente isso que acaba acontecendo, tá? Então, a skill dele tá aqui, ó. Cadê? Eu estava na skill agora há pouco. As skills, Playwright, CLI. Então, aqui tem as referências, O código, geração de teste, storage state, tracing, video recording, ele tem bastante opções, né? E tem a skill principal que fala do que é capaz de fazer, Quais são os principais comandos, navegação, keyboard, mouse, Save, tabs, storage, né? Como que ele vê network, dev tools, Então, ele consegue pegar todas as opções do browser, Snapshots, então, ele tem bastante coisa e gera as referências ali pra gente, Tá? Então, essa é uma skill super útil, Eu tenho, e vocês viram essa skill.

**[04:02]** Sendo utilizada ali, por baixo dos panos, obviamente, Mas eu acredito que deva ter ficado agora um pouquinho mais claro. Eu não quero ficar focando nesse detalhe, Especificamente do Playwright, Porque a gente vai ter bastante para falar na parte de Harness Engineer. Legal? Vamos ver aqui o nosso Cloud, Que às vezes com o zoom ele dá essas paradas. Então, ele fez aqui. Sumário, ele rodou a fundação, fez o estágio 2, primitivos, Actions, routes, estágios, testes, ele rodou os testes, Fez os testes de integração e etc. E blá blá blá, para rodar localmente, Você tem que usar o Docker Compose app -depostgres, Copiar o .env para .env.local, rodar a migração, Rodar o npm run dev e rodar o npm test. Aqui eu já começo a ficar...

**[05:00]** Preocupado e por isso que às vezes falta de guidance acaba gerando um problema. Eu vou falar com vocês sobre isso. Logo em seguida, eu vou parar esse vídeo pra ele não Ficar grande e daí eu vou mostrar um comportamento que é muito, Mas muito comum da IA quando a gente tá trabalhando dessa forma, tá? Vamos nessa.

---

← [Feature de autenticação e guidance](../m03-sdd-em-um-projeto-pratico/fc09-m03-a04-feature-de-autenticacao-e-guidance.md) · [Acessando feature e entendendo problemas](../m03-sdd-em-um-projeto-pratico/fc09-m03-a06-acessando-feature-e-entendendo-problemas.md) →
