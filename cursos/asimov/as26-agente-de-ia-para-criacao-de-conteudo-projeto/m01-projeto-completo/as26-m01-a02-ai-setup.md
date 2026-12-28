---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Agente de IA para criação de conteúdo (projeto)"
modulo: "Projeto Completo"
aula: 2
titulo: "AI Setup"
duracao: "07:16"
status: transcrita
conteudo_id: 87798
video_id: "dd97eb31-15a4-4b3c-8cd5-606a06424260"
temas: []
---

# AI Setup

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Agente de IA para criação de conteúdo (projeto)](../as26-agente-de-ia-para-criacao-de-conteudo-projeto.md) › [Projeto Completo](as26-m01-projeto-completo.md)

← [Apresentação do projeto](../m01-projeto-completo/as26-m01-a01-apresentacao-do-projeto.md) · [Setup manual](../m01-projeto-completo/as26-m01-a03-setup-manual.md) →

Material: <https://drive.google.com/file/d/1sQr6iD25qTUHfh0blGHtFx6yI2lWivi-/view?usp=sharing>

## Transcrição

**[00:00]** Fala pessoal, sejam muito bem-vindos a mais uma aula e eu sei que vocês já foram muito bem apresentados a esse projeto pelo professor Rodrigo na última aula, mas agora chegou o momento de nós colocarmos a mão na massa, beleza? Nessa aula eu vou mostrar de forma prática e rápida como fazer esse projeto, o Agente de A para Criação de Conteúdo, rodar na sua máquina, e o melhor de tudo, contando com a ajuda da inteligência artificial. Então isso vai fazer com que vocês ganhem muito tempo e consigam executar esse projeto na máquina de vocês bem mais rápido, beleza? Então vamos colocar a mão na massa. A primeira coisa que vocês vão precisar para fazer esse projetinho rodar aí no computador de vocês é um zip com todos os arquivos do projeto. Obviamente nós vamos disponibilizar esse zip aqui para vocês, então não precisam se preocupar.

**[00:49]** E a segunda coisa que vocês vão precisar, nesse caso especificamente, para ter o auxílio de algum agente de inteligência artificial durante o processo de instalação, é que vocês tenham algum software que dê acesso a agentes como o Codex, o Cloud, o Gemini CLI, o Antigravity, e a gente também vai precisar que esse software em especial permita que o agente execute comandos no terminal da sua máquina, beleza? Todos esses que eu falei para vocês conseguem fazer isso, tá certo? Se tiver dúvida vocês podem consultar aqui, obviamente, mas de uma forma geral não é difícil encontrar softwares que façam isso, show? No caso dessa aula eu vou estar usando o Cloud Code. Então o primeiro passo é nós extrairmos esse cara, então a gente toca com o botão direito, eu vou usar aqui o extrator do próprio Windows, então a gente encontra a opção extrair tudo, mas vocês poderiam também estar utilizando o próprio WinRAR ou qualquer outro software, no final não faria tanta diferença.

**[01:51]** Eu já deixei uma pasta prontinha aqui para ele, a gente vai selecionar, vocês vão ver que a extração vai ser bem rápida, e já foi, beleza? Então a primeira parte nós já resolvemos, nós já temos todos os arquivos necessários, agora nós vamos chamar algum agente de inteligência artificial para executar a instalação para gente, no meu caso eu vou estar chamando o Cloud, mas vocês poderiam chamar o Gemini CLI e o próprio Codex do chat IPT, vocês fiquem à vontade, beleza? A gente já conseguiu executar o Cloud Code, e agora a gente vai dar o comando para que ele siga o passo a passo do arquivo redmi.md, então a gente vai colocar que siga o passo a passo do arquivo redmi e depois execute o projeto, e beleza, só com esse comando o Cloud já vai ser capaz de instalar para a gente, porque especificamente nesse arquivo aqui nós temos um passo a passo detalhado de instalação, ele vai pedir uma ou outra confirmação, vocês dão uma lida, mas não precisam se preocupar, e agora nós vamos precisar adicionar três chaves de APIs diferentes, a do Grok, a da OpenAI e a do Tavli, a do Grok ela vai servir, como vocês viram o projeto na aula passada, ela vai servir para transcrever aquela base de vídeos que o Rodrigo está mandando junto do resto do projeto, beleza?

**[03:10]** A da OpenAI ela basicamente vai fornecer um agente para a gente, e a do Tavli vai dar acesso à internet para esse nosso agente, mas vocês vão ver que não é nada de outro mundo tá? A do Grok, vocês vão vir aqui, Grok Apk, vocês vão cair nessa telinha aqui do Grok, que é bem simplesinho, eu vou ter diversas aqui tá, porque eu uso para diversas coisas diferentes, vamos colocar criação de conteúdo, vocês podem ver que o próprio Cloud é capaz de receber essas nossas chaves, eu vou colocar aqui só bem simples, Grok igual a, vou pular uma linha, já enviei aliás, agora a gente vai atrás do Tavli, Tavli Apk, ele vai entrar na plataforma, beleza? Vocês podem entrar seja com o Google, com o GitHub, com conta da Microsoft, com o LinkedIn, eu vou entrar com o GitHub porque eu já estou logado, beleza?

**[04:02]** Não quero receber e-mails de marketing, vamos aqui adicionar uma Apk nova, vamos colocar criador de conteúdo, create, beleza? Vamos copiar, a gente joga aqui no terminal, tá, vamos deixar só ele criar, beleza? Vamos colocar aqui Tavli, show, beleza? Agora nós vamos atrás da da OpenAI, mesma coisa aqui, a gente entra na OpenPlatform Apk, beleza? Eu já tenho aqui, vocês vão e criam outra, tá? Vocês vão aqui em Create New Secret Key, a gente pode colocar aqui, até deixar MyTestKey ou Criador de Conteúdo igual, beleza? Foi criado, a gente copia e cola lá, beleza? Só falta da OpenAI, a gente vai adicionar aqui, beleza?

**[04:48]** Vocês vão aceitar, beleza? A gente agora vai executar o projeto, beleza? A gente vai iniciar o servidor, só uma coisinha, o projeto do Rodrigo, quando ele gravou, o Agno estava na versão 1.0, acredito eu, e agora já está na 3.0, então a gente adaptou o projeto, obviamente, então o que a gente vai ver não é o Playground, a gente vai ver o Agent OS, é o mesmo sistema, a mesma telinha, tudo igualzinho, só mudou o nome, beleza? Olha, a gente já está disponível, agora é só acessar o osagno.com, CTRL, mouse direito, mouse esquerdo, perdão pessoal, e a gente vai chegar nessa telinha aqui, tá? A gente vai pedir, muito provavelmente, para vocês fazerem login, beleza? Mesma lógica, vou seguir com o GitHub porque já estou logado, vocês podem seguir com o Google sem o menor problema, beleza?

**[05:39]** Vai pedir aqui para eu autorizar, mas relaxem, ele está pedindo um código de verificação que chegou no meu e-mail institucional, beleza? E a gente vai chegar nessa telinha aqui, vocês podem ver que está um vermelhinho aqui com um teste 2, a gente vai tocar aqui em New Agent OS, a gente vai colocar local, beleza? E a gente vai vir aqui, e a gente vai ver que o agente está disponível em HTTP localhost 7777, então a gente vai copiar esse cara e vamos colar aqui, tem espaço aqui, então temos que apagar, beleza? Vamos chamar de criador de conteúdo, vamos dar autorização e vamos conectar, beleza? E aqui está ele, nosso copywriter, a gente toca aqui em chat e ele já consegue responder, sei lá, vamos pegar do GitHub mesmo alguma coisa, a gente vai vir aqui em trending só para ver quais são os conteúdos que estão em alta ultimamente, para a gente ter uma ideia do que criar de conteúdo, tá?

**[06:39]** Agora a gente aqui, super power, agente que escreve framework software, vamos ver alguma coisa, vamos ver se all some gpt images, vamos pedir para criar algo sobre isso, tá? Vamos copiar esse URL aqui, quero criar conteúdo sobre isso aqui, ele vai usar o table para pesquisar, beleza? Ele vai iniciar uma pesquisa profunda, vamos dizer que pode, mas enfim, vocês já podem ver o funcionamento, acho que vocês já entenderam como funciona para que o projeto execute, se vocês tiverem alguma dúvida, obviamente eu sigo à disposição e um forte abraço a todos.

---

← [Apresentação do projeto](../m01-projeto-completo/as26-m01-a01-apresentacao-do-projeto.md) · [Setup manual](../m01-projeto-completo/as26-m01-a03-setup-manual.md) →
