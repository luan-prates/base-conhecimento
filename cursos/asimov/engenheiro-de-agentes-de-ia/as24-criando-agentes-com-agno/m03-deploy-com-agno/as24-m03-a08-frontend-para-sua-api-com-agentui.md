---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando Agentes com Agno"
modulo: "Deploy com Agno"
aula: 8
titulo: "Frontend para sua API com AgentUI"
duracao: "14:15"
status: transcrita
conteudo_id: 68103
video_id: "ce62a0da-32ba-425c-9e53-c78f149a0537"
temas: []
---

# Frontend para sua API com AgentUI

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando Agentes com Agno](../as24-criando-agentes-com-agno.md) › [Deploy com Agno](as24-m03-deploy-com-agno.md)

← [Agno AgentOS – uma alternativa simplificada](../m03-deploy-com-agno/as24-m03-a07-agno-agentos-uma-alternativa-simplificada.md) · [Frontend para sua API com Streamlit](../m03-deploy-com-agno/as24-m03-a09-frontend-para-sua-api-com-streamlit.md) →

Material: <https://drive.google.com/file/d/18eX-ADCvaBhrZh_xRkYTK7jnFxTXP_6-/view?usp=sharing>

## Transcrição

**[00:00]** Sejam bem-vindos, e nessa aula a nossa ideia vai ser utilizar uma interface visual para consumir o nosso agente via a API que nós criamos. Para utilizar a API, nós vamos, ao invés de utilizar o FastAPI, que nós tínhamos criado até então e criado uma rota para ele, nós vamos utilizar o AgentOS, que nós vimos que tem bastante endpoints já criados e pré-configurados. Então, vamos aproveitar essa estrutura que já está ali pronta para que a gente integre com a interface visual. E a primeira interface visual que nós vamos utilizar aqui vai ser o AgentUI.

**[00:46]** O AgentUI é o PenSource, ele é criado pela Agno e é uma ferramenta bastante simples e rápida que a gente consegue, com poucos comandos aqui, instalar ela na nossa máquina e já fazer testes nos nossos agentes. E aí vamos para a tela aqui, eu vou mostrar. No Agno, você pode abrir aqui, quando você abre a documentação, você pode vir direto aqui em AgentOS, você vai ver que ele oferece aqui algumas interfaces, e aí a gente vai aqui no AgentUI. Ele já indica aqui qual é a aparência que ele vai ter.

**[01:32]** Algumas coisas são um pouco engessadas, caso você queira, por exemplo, trocar os logos aqui e a disposição, você teria que fazer um fork da biblioteca, você teria que fazer um fork do projeto e fazer essas modificações. Isso exigiria de você um conhecimento em JavaScript. Como a gente vai usar afins de teste, a ideia é usar desta forma mesmo, sem personalizar nem nada, vamos apenas testar os nossos agentes e testar a nossa API, porque se os comandos que a gente fizer aqui funcionarem, isso significa que a nossa API está funcionando corretamente.

**[02:18]** E aí, para a instalação, ele sugere aqui que a gente siga os seguintes passos. Vamos copiar esse comando aqui no nosso terminal. Caso você ainda não tenha instalado, é necessário que você instale o Node.js. E aí, uma vez que você instala o Node.js, você pode utilizar esses comandos aqui. Então, eu vou utilizar, como eu já tenho instalado, eu vou utilizar os comandos aqui para criar o Agent UI. Veja que ele já reconheceu, já clonou o repositório, e agora ele está pedindo para instalar as dependências. Eu vou dizer sim. E não se preocupem, caso vocês não saibam, utilizar Node.js, o que significa Node.js, a instalação é super simples, vocês podem acompanhar.

**[03:19]** Enquanto instala aqui, a gente pode acompanhar, a gente pode dar uma olhada aqui no Node. Na forma de instalar, ela é... E aí, a utilização do Node.js é de forma gratuita, você não precisa pagar, você pode simplesmente instalar aqui no... Aqui já está dizendo para eu instalar no Mac, mas se você tiver o Windows ou o Linux, é só você baixar e instalar. Os passos são next, next, next, muito simples. E aí, uma vez que você instalou, você já pode copiar e colar no seu terminal aqueles comandos. Para mim aqui, aparentemente, já deu tudo certo, deu que a instalação das dependências foi concluída com êxito.

**[04:11]** E agora, vamos seguir os próximos passos aqui, que é, ele está dizendo para a gente abrir a pasta, e depois de abrir essa pasta, ele está concatenando aqui o comando e sugerindo que a gente utilize o comando npm para rodar o nosso Agent UI. Então, eu vou dar um Enter, e agora vemos que ele criou o nosso servidor. A porta padrão aqui é a porta 3.000. Lembra que o nosso agente, quando nós subíamos o servidor pelo Agent OS, ele estava utilizando a porta 7.7.7.7, que precisa ser diferente da porta que eu estou instanciando ao front-end.

**[04:59]** Caso a porta seja a mesma, ele vai dar conflito. Então, eu vou copiar aqui este endereço, vou ir até o navegador e vamos acessar o Agent UI. Então, agora veja que está no meu local host, está funcionando... Aqui, veja que, de início, ele já sugere que a gente passe o endereço do Agent OS, e por padrão aqui, ele já está entendendo que quando nós subirmos o Agent OS, ele vai estar na porta 7.7.7.7. Então, se eu der um salvar aqui, veja que está vermelho, ele aparece como não conectado.

**[05:46]** Por quê? Porque para subir o Agent OS... Então, vamos aqui no código... E aí, o código do exemplo 2, exatamente aquele que a gente viu na última aula. Vamos acessar o terminal... E, para isso, vamos rodar... este código. Exemplo2.py... Veja que o OS está rodando exatamente... no link que nós esperávamos. E agora, se eu atualizar aqui, veja que a cor da bolinha aqui mudou para verde, e ele já reconheceu que o nome do meu agente é Agente de PDF.

**[06:41]** E o modelo que eu estou usando é o GPT-5 Nano. Ele já entendeu os parâmetros do agente. Tem a parte de time, mas como não temos time, vamos utilizar o agente. E agora, vou fazer aqui perguntas que eu já tinha feito anteriormente, que é qual é a receita líquida da Grandini no segundo TRI de 2025? Veja que ele já dá aquela cara de chat que a gente está acostumado com o Gemini e com o chat APT.

**[07:28]** Deixou a minha pergunta. Ele mostrou aqui que foi utilizada uma ferramenta. Ele não dá mais detalhes, mas ele mostra que a ferramenta Search Knowledge Base foi utilizada. E aí, falou, senhor, a receita 500 reais. Receita 555 milhões. Essa resposta está correta. E aí, a gente poderia aqui continuar o nosso chat. Eu poderia perguntar qual foi o EBIDA. E aí, a conversa continua da mesma forma que nós estaríamos conversando com o chat APT.

**[08:19]** Uma coisa que eu quero atentar para vocês que eu acabei mudando no código é para que as conversas fiquem salvas e ele lembre o que a gente comentou no último prompt, você precisa habilitar a memória do usuário. Então, se você não deixar o EnableUserMemoriesIgualTrue, ele não vai lembrar da conversa e provavelmente aqui ele ia falar que EBIDA, de que empresa, do que você está falando, se eu não lembro do que você falou acima. Então, é importante, agora que nós já estamos nesse passo de chat, você habilitar o EnableUserMemoriesIgualTrue. Uma outra alteração que eu fiz foi que eu quero...

**[09:07]** Eu estou instruindo ele para buscar as informações do PDF. Só essa instrução a mais que eu indiquei para ele, para reforçar que ele precisa buscar no PDF para não inventar informações. Então, tá. E aí, a gente consegue ver aqui em cima que existe uma opção de criar um novo chat. E agora eu posso perguntar, por exemplo, outra coisa. Quantos países a Grenden exporta? Para, né? Para quantos países a Grenden exporta? Utilizou a ferramenta.

**[10:01]** Segundo relatório, a GRANDENE, no primeiro semestre de 2025, mais de 70 países receberam os produtos da GRANDENE. Veja que ele inclusive indicou qual foi a página que ele tirou essa informação. E aí você já vê aqui a facilidade que é, porque você consegue consultar os teus históricos. Aí vocês vão ver que quando a gente for criar a nossa interface visual, organizar essas sessões aqui, criar esses ícones é um pouco mais complicado. Todo esse desenvolvimento aqui exige um pouco mais de trabalho para que essas integrações aconteçam de forma sincronizada, visualmente bonitas, responsivas.

**[10:53]** Então a facilidade do Agent Y é que isso é mantido e desenvolvido pela comunidade. E todas essas integrações aqui que a gente deveria fazer na mão, nós mesmos, quando a gente for utilizar o streamlit, ela acaba se tornando um pouco morosa, porque esse tipo de organização e integração depende de nós criarmos o código. Por exemplo, o simples fato de eu deletar essa primeira conversa aqui, por trás dos panos, o que está acontecendo? Quando eu aperto para deletar, lembra que se eu vim aqui no local host, eu estou no 7777 docs, eu estou utilizando esse endpoint aqui.

**[11:45]** E aí o que essa interface está fazendo? Para fazer essa listagem de sessões, ela está requisitando aqui a lista de sessões, e aí quando eu aperto no botão delete, isso aqui também teria que ser construído, caso vocês quisessem construir uma interface visual, para ter esse tipo de responsividade. Sessão deletada. Veja que eu acabei de utilizar, por baixo dos panos, esse método HTTP e esse endpoint aqui. Session delete, session ID. Vejam que por trás dos panos, e aí porque eu estou falando por trás dos panos?

**[12:32]** Porque aqui no debug, nós estamos visualizando o que está sendo feito. Então vejam que aqui nós estamos visualizando que foi feito uma requisição do tipo delete, e aí passado aqui o endpoint correto. Esse é o grande diferencial de utilizarmos o Agent UI. Então entendemos aqui que o Agent UI, ele é muito bom caso a gente queira testar os nossos agentes. A gente teste o time, a gente consiga entender se o nosso modelo, os nossos prompts, eles estão de acordo e as respostas são satisfatórias. Agora, para uma aplicação que você precisa dar uma cara, dar um visual da tua empresa, fazer um pouco mais elaborado esse front-end, ele já não é tão interessante porque você teria que saber GS e passar um tempo desenvolvendo em cima dessa plataforma.

**[13:39]** Então na próxima aula eu quero fazer com vocês um exercício simples de como seria integrar o nosso agente no Streamlit, que provavelmente é uma ferramenta mais conhecida por vocês que já programam em Python e traz mais familiaridade. Isso pode possibilitar vocês aí sim desenvolverem essa interface um pouco mais robusta porque vocês já conhecem a linguagem de programação. Então eu aguardo vocês para a próxima aula.

---

← [Agno AgentOS – uma alternativa simplificada](../m03-deploy-com-agno/as24-m03-a07-agno-agentos-uma-alternativa-simplificada.md) · [Frontend para sua API com Streamlit](../m03-deploy-com-agno/as24-m03-a09-frontend-para-sua-api-com-streamlit.md) →
