---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Seu Agente no WhatsApp Hoje"
modulo: "Curso Completo"
aula: 5
titulo: "A memória do agente"
duracao: "05:36"
status: transcrita
conteudo_id: 91920
video_id: "c75ac449-c69e-4b76-97ec-3398005b6424"
temas: []
---

# A memória do agente

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Seu Agente no WhatsApp Hoje](../as09-seu-agente-no-whatsapp-hoje.md) › [Curso Completo](as09-m01-curso-completo.md)

← [O esqueleto do projeto e o PydanticAI](../m01-curso-completo/as09-m01-a04-o-esqueleto-do-projeto-e-o-pydanticai.md) · [A personalidade do agente](../m01-curso-completo/as09-m01-a06-a-personalidade-do-agente.md) →

Material: <https://drive.google.com/file/d/1qsXBNCRZ8S8O9101OFvLf-2tkBkkPg9J/view?usp=sharing>

## Transcrição

**[00:00]** Fala, pessoal! Então, bem-vindos à aula 5 aqui, e na aula passada, o teu agente, ele ganhou um cérebro, ele respondeu com a chave da API da Grok, né? Só que, tem um problema, e aí eu quero que tu acompanhe esse problema aqui comigo, que é, basicamente, se tu disser aqui, ó, meu nome é Pedro, qual o meu nome? Desculpe, não tenho como saber seu nome apenas pela mensagem. Vai ver que eu disse que meu nome é Pedro, e eu perguntei meu nome, mas ele falou, desculpe, eu não tenho como saber seu nome pela mensagem, por ele me dizer como prefere ser chamado, ele não sabe. E aí, lembra do um dos pilares que eu trouxe lá na aula número 2, que é o pilar da memória. Repara que a gente não construiu esse pilar, que é um dos principais na hora de um agente humanizado. O cliente diz o nome, e o bot pede o nome de novo. É exatamente isso que o nosso agente está fazendo hoje.

**[00:47]** E nessa aula, a gente vai resolver isso. Então, a gente vai colocar uma memória aqui no nosso agente. Então, repare, pessoal, que a LLM, ela nunca vai lembrar. Quem lembra é o código. E aí, a gente vai começar a construção desse código. E aí, eu vou mandar esse prompt aqui, ó. Agora, dá a memória para o agente. Preenche o app memory e ajusta o chat.py. Aí, ó, a memória, guarda o histórico de cada contato num dicionário em memória, onde a chave é o identificador do contato. Duas funções, pegar o histórico, contato, que devolve a lista de mensagens vazia, se for um contato novo, e salvar no histórico, contato, mensagens. O chat.py, antes de chamar o agente, pega o histórico do contato e passa para o message history do underline sync, que é o que roda toda vez que a gente chama aqui no terminal, né.

**[01:38]** Então, eu vou colocar aqui a LLM a fazer o que ela precisa. Então, perfeito. Agora, o que a gente vai precisar fazer? A gente vai precisar rodar no terminal de novo, né. Então, eu vou salvar isso aqui, ó. Esse é o comando para a gente rodar o chat. Eu vou fechar esse terminal e a gente vai começar ele do zero. Então, aqui, ó, já estava falando com o Pedro. Olá. Olá, bem-vindo. Meu nome é Pedro. Quero cortar o cabelo. Oi, Pedro. Agora, eu vou perguntar de novo qual o meu nome. Seu nome é Pedro. E aí, repare, pessoal, que agora cada chamada desse agente, ele vai ter uma forma de resposta e ele vai lembrar também tudo. Então, agora, o que a gente pode fazer? Vamos explorar as pastas. Aqui, ó, a gente consegue ver os arquivos. O terminal, eu posso mover para cá. E aí, aqui, ó, a gente consegue ver as pastas, ó.

**[02:25]** Então, vamos ver aqui, ó. App. Prontos, tá? Tudo certo. Prontos também. App. Agora, a gente tem a memória aqui que salva. A gente também pode ver aqui, por exemplo, cadê o chat? Aqui, ó. O chat também a gente consegue ver o código. Pode ver, ó, que ele pega o message history aqui, ó, para rodar. E aí, a gente já conseguiu ver que ele está guardando, então, a memória. Só que, se a gente não limitar isso, ele vai ficar armazenando, armazenando, armazenando e a gente não quer isso. A gente quer limitar esse contexto. Então, o que a gente vai fazer? A gente vai colocar um limite de 30 mensagens, ó. Então, ele está falando aqui, ó, no app memory, o histórico tem que ser as últimas 30 mensagens de cada contato. Quando cortar, garante que o histórico sempre comece em uma mensagem do cliente, nunca em uma resposta do agente.

**[03:13]** Então, já vamos mandar esse prompt. Então, aqui, ó, limite feito. Ele fez o limite aqui no memory. Agora, o corte. Se o histórico passa de 30 mensagens, fica só com as 30 últimas, entendeu? Então, ele fica sobrepondo, perfeito. E aí, agora, a gente vai fazer um teste. A gente vai rodar o chat pai de novo, mas antes a gente vai botar aqui, ó, um sair. Ó, ele saiu, fechou o meu agente e agora eu vou mandar uma mensagem de novo, ó. Olá, ó o meu nome. Ainda não tenho o seu nome registrado aqui. Quando a gente fechar essa janela, ele não vai me relembrar isso. Eu não quero que isso aconteça. O histórico some quando o programa fecha. O programa que seria esse nosso chat no terminal, né? Então, o que a gente vai fazer? A gente vai mudar para salvar em um arquivo. E aí, eu tenho esse prompt pronto aqui, ó. Agora, a gente vai criar a pasta histórico.

**[03:59]** Que o que essa pasta histórica vai ser? Ela vai ser salva o histórico que a gente precisa de cada pessoa. Aí, repara que eu botei 20, mas é 30. Perfeito. Agora, o que a gente faz? Pega o código aqui de novo, que é o .venvbin e aí eu vou botar sair. Vamos rodar de novo. Olá, meu nome é Pedro e gostaria de cortar o cabelo. Olá, Pedro. Que ótimo. Beleza. Vamos botar aqui um sair. Vamos rodar de novo. Olá. Olá, Pedro. Tudo bem? Então, repara que eu saí da execução do chat aqui no terminal, mas ele se lembrou de novo assim que eu executei. Então, já está funcionando a parte do nosso histórico. Porque aqui, por exemplo, ele já criou uma estrutura aqui de histórico. Então, ele criou aqui, por exemplo, o pedro.json que é uma pessoa, ou seja, eu, Pedro, todo o nosso contexto de conversa que ele entra na hora de esperar a resposta da LLM.

**[04:52]** Então, recapitulando, pessoal. A LLM, ela nunca vai lembrar de nada sozinha. O que vai lembrar é o código que a gente está construindo. E aqui, a gente já conseguiu adicionar memória no nosso agente nas últimas 30 conversas. E tudo pelo message-underline-history que a gente acabou de criar. E detalhe, a gente não escreveu uma linha de código, a gente utilizou totalmente a linguagem natural aqui para o nosso agente. E agora, o teu agente aqui, ele lembra do teu cliente toda vez que ele entrar em contato de novo. Mas, repara no jeito que ele está respondendo. Ainda é muito genérico. Por quê? Porque a gente não aplicou ainda os outros pilares na qual a gente tem que aplicar para ele se tornar um agente humanizado. Então, eu espero vocês aí na próxima aula e até lá.

---

← [O esqueleto do projeto e o PydanticAI](../m01-curso-completo/as09-m01-a04-o-esqueleto-do-projeto-e-o-pydanticai.md) · [A personalidade do agente](../m01-curso-completo/as09-m01-a06-a-personalidade-do-agente.md) →
