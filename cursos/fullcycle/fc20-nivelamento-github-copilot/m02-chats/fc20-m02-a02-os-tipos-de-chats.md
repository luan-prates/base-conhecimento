---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Github Copilot"
modulo: "Chats"
aula: 2
titulo: "Os tipos de chats"
duracao: "08:07"
status: transcrita
conteudo_id: 17490
video_id: "cf2f316e-3bed-44a7-be80-98a9355faeb7"
temas: []
---

# Os tipos de chats

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Github Copilot](../fc20-nivelamento-github-copilot.md) › [Chats](fc20-m02-chats.md)

← [Inline Suggestions, NES e Geração via Comentários](../m02-chats/fc20-m02-a01-inline-suggestions-nes-e-geracao-via-comentarios.md) · [Símbolos de prompt do Github Copilot](../m02-chats/fc20-m02-a03-simbolos-de-prompt-do-github-copilot.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos conhecer os tipos de chats existentes com GitHub Copilot. Não temos apenas o chat convencional, que é chamado de chat view. Nós temos outros chats pontuais, que vão servir melhor para determinadas situações, principalmente para alterações específicas no código, ou mesmo para interagir diretamente com o terminal. Vamos começar pelo chat tradicional, que nós usamos com mais frequência. Ele é chamado de chat view. Nós conseguimos manter conversas de longa duração e acessar todas as funcionalidades do Copilot, além de não perder o histórico das conversas, porque temos a parte de Sessions com todo o histórico que nós Interagimos com o Copilot ao longo do tempo. Posso clicar numa conversa e ver todo o seu histórico. Nada é perdido. Inclusive, isso fica numa pasta dentro das configurações do VS Code. Você pode até copiar essa conversa para uma outra máquina.

**[01:07]** Também nós conseguimos interagir com vários modos, como o modo agente, que é o modo mais avançado para você poder fazer qualquer tipo de tarefa, ou o modo ask para fazer perguntas, o modo edit para fazer apenas edições e o modo de planejamento antes de executar uma tarefa, além de ter acesso a todos os modelos disponíveis de LLMs. Então é recomendado quando você vai fazer algo mais complexo de longa duração, que você precisa ter acesso a uma série de recursos, inclusive as próprias ferramentas de MCP, que o VS Code vai deixar à disposição dependendo das configurações que você tenha. Eventualmente, podemos querer fazer alterações em um determinado arquivo sem abrir o chat por qualquer conveniência. Então, podemos usar o Quick Chat. Com esse command do VS Code, eu vou usar a opção Chat, Open Quick Chat, e ele vai abrir essa janela aqui de cima.

**[02:11]** Vamos ver as informações que estão aqui. Então, temos esse campo de texto para interagir e pedir o que seja necessário. O contexto já é o próprio arquivo que está em aberto, mas eu posso adicionar arquivos abertos, ou pastas, ou qualquer outra coisa. E nós temos a possibilidade de escolher entre os modelos de LLM. A ideia aqui é para fazer perguntas sobre o arquivo ou fazer alterações que não são complexas, que não demandam planejamento, porque nós não temos um modo de planejamento como há no ChatView. Então, se eu perguntar aqui, quero fazer uma pesquisa perguntar ou esclarecer alguma coisa desse arquivo, como qual é o método que lista os dados. Ele vai olhar sempre para o payments.service, então ele já deu essa resposta para mim, mostrando que ele está utilizando o Raiko, que é um modelo muito rápido, e eu posso continuar fazendo qualquer interação.

**[03:26]** como listar pastas com o bash ele vai acrescentar mais informações e ainda aqui eu tenho possibilidade de inserir esse comando no terminal como está descrito ali Posso inserir no cursor, copiar, enfim. Então eu tenho acesso, apesar que ele cresceu um pouco, eu consigo ter acesso ao código, copiar alguma coisa e colar aqui em cima e fazer as modificações ou esclarecimentos necessários. Em outras situações, podemos querer fazer alterações pontuais em uma linha ou em um trecho de código de um arquivo.

**[04:12]** Não necessitamos do ChatView e nem do QuickChat. Podemos usar o InlineChat, que vai ser o chat exatamente na linha aonde você está com o cursor ou o trecho que você selecionou do código. Então, eu quero fazer uma alteração nesse FindOne. Vou fazer o comando Ctrl-I, e colocar o que eu quero mudar, que é adicionar um segundo parâmetro para lançar uma exceção caso o dado não exista nesse Find1. Eu posso selecionar contexto, como arquivos abertos, ferramentas, e também mudar o modelo de inteligência artificial. Vou dar um Enter. Ele vai fazer a sugestão que eu posso aceitar com Keep, ou desfazer com o undo. Eu vou aceitar e pronto, a minha modificação está feita. Então isso é muito simples. Você pode fazer tanto colocando o cursor na linha ou selecionando o trecho de código, dê o contexto necessário, porque vai fazer com que a IA tenha mais assertividade. Mas esse recurso não serve para fazer perguntas. Se eu selecionar esse código, e pedir explicação sobre o que essa função faz, ele vai pedir para que eu abra o ChatView. E, na verdade, ele até adicionou um comentário, mas vamos fazer novamente. Me explique o que esta função faz.

**[05:56]** Ele vai falar que eu tenho que continuar no ChatView ou poderia abrir o QuickChat. Então, só serve para alterações pontuais. Perguntas ou no ChatView ou no QuickChat. Em outras situações, podemos querer interagir com o terminal. Não precisamos do ChatView e nem do QuickChat. Podemos abrir o terminal com ele focado. e pressionar mais uma vez o CTRL E. Ele vai abrir como se fosse um online chat e aqui podemos pedir explicações sobre alguma coisa e também pedir para que ele gere comandos. Eu quero um comando para buscar o termo payment no arquivo Payment Service. Então, eu dei esse contexto. Posso selecionar também o modelo de inteligência artificial. E aqui ele vai me mostrar o comando que eu posso já rodar, posso inserir, aqui também eu posso inserir, escolher rodar depois. E posso também fechar com ask ou com close. Podemos fazer outras interações, como fazer perguntas.

**[07:20]** Eu posso selecionar esse trecho e com o hashtag terminal selection, quero saber o que este comando faz. Como eu dei o contexto, ele vai falar que o comando está buscando o termo payment. Então podemos selecionar vários trechos, fazer perguntas, fazer perguntas gerais, colocar comandos de forma muito mais produtiva e rápida, sem ter que abrir terminais em outros lugares. Aqui também não é para que você tenha uma conversa de longa duração. Se seja algo de longa duração, use o Chat View.

---

← [Inline Suggestions, NES e Geração via Comentários](../m02-chats/fc20-m02-a01-inline-suggestions-nes-e-geracao-via-comentarios.md) · [Símbolos de prompt do Github Copilot](../m02-chats/fc20-m02-a03-simbolos-de-prompt-do-github-copilot.md) →
