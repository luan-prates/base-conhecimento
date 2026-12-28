---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Github Copilot"
modulo: "Chats"
aula: 4
titulo: "Sessions"
duracao: "08:45"
status: transcrita
conteudo_id: 17492
video_id: "3c1cf9ab-f749-41ea-9922-efbd67864723"
temas: []
---

# Sessions

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Github Copilot](../fc20-nivelamento-github-copilot.md) › [Chats](fc20-m02-chats.md)

← [Símbolos de prompt do Github Copilot](../m02-chats/fc20-m02-a03-simbolos-de-prompt-do-github-copilot.md) · [Checkpoints](../m02-chats/fc20-m02-a05-checkpoints.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos conhecer as sessões do GitHub Copilot. A sessão é todo o histórico de uma conversa que você vai tendo com o GitHub Copilot, como essa conversa que está aqui, ela está dentro de uma sessão. Para ter uma outra conversa, eu inicio uma outra sessão e vou digitando o que eu quero. Então, ela fica posicionada nesse painel do lado direito. O GitHub Copilot armazena todas as sessões que você vai fazendo. Ele ordena por data, então tem as sessões de hoje, as sessões de semana passada e por aí vai. Nós podemos acessar qualquer sessão a qualquer momento, ele guarda essas informações quando ele não dá um erro. Agora sim, ele está mostrando novamente. Você tem todo o histórico e você pode continuar de onde você parou. Essas seções ficam armazenadas na pasta de configuração do VS Code. Para cada sistema operacional tem uma pasta, inclusive você pode pegar esse arquivo jogar na mesma pasta de um outro VS Code e ele vai mostrar essas seções. Elas não ficam salvas em Cloud ou em outro lugar. Então você precisa, se você quer de fato manter elas na sua máquina ou fazer até um backup, seria recomendado você usar essa opção de export chat. Que aí você passa o caminho

**[01:43]** o que você quer salvar como eu já tinha feito aqui anteriormente eu tenho acho que eu tinha excluído então nós podemos fazer novamente eu vou salvar exatamente nessa pasta então ele cria um json depois pode ser convertido para Markdown fazer o que você quiser Ele mostra todos os detalhes, porque não é só a mensagem. Tem as tools que foram utilizadas, outros recursos. Então, tem o texto e várias outras informações. Então, aqui é armazenado todo o histórico. Quando nós estamos trabalhando com a visualização dessas sessões, aqui eu estou com o Copilot em modo tela cheia no VSCode. Então, obrigatoriamente, ele vai aparecer aqui desse lado direito.

**[02:39]** Mesmo criando uma nova sessão, ele fica ali. O que eu gosto, para mim, acaba sendo eficiente. Mas nós temos uma outra opção quando você não está com tela cheia. Você pode mudar o side-by-side convencional para o stacked. Então, o que vai acontecer é que ele vai mostrar sempre em uma nova sessão. Aí você clica lá e aparece. Então, ele não vai mostrar mais lado a lado, nem se você abrir bastante o Copilot. Mas se você joga pra tela cheia, aí obrigatoriamente ele vai pra side by side. Através dessas seções, nós conseguimos ver qual é o estado daquela conversa, se a conversa está em atividade, se ela está com algum problema ou se precisa de alguma autorização sua, algum comando que o agente quer executar e você precisa permitir. Então, quando nós digitamos alguma coisa que vai fazer ela ficar em atividade, veja que tem aqui o em progresso E agora ela mudou para um estado normal. Se eu pedir para que ele instale o Axios, nós vamos ver que ele está em atividade e agora ele entra nesse estágio de aguardando, com esse ícone azul, de aguardando para que você faça alguma coisa então isso aqui é interessante porque você pode ter várias sessões ao mesmo tempo fazendo várias coisas no seu projeto e você pode acompanhar o que que precisa da sua intervenção o que aconteceu um problema que às vezes pode ter dado um erro e ele mostra todo esse estado da conversa

**[04:29]** em que você está fazendo a sua interação. À medida que isso aqui vai crescendo, nós podemos querer excluir o que é possível, mas ele exclui definitivamente da sua máquina, nós podemos chegar aqui e fazer um delete. Então, ele é totalmente removido. Ou é possível arquivar. O archive, apesar de ter com o shortcut delete, ele não vai excluir. Você pode apertar o delete e ele vai só colocar em arquivado. E aí depois você pode reinstaurar ou fazer a exclusão definitiva. E é possível até fazer outras questões aqui com a sessão, como abrir como se fosse numa aba, abrir lado a lado, abrir numa nova janela, marcar como lido ou não, porque pode ter aqui um estágio Como está aqui em cima, isso inclusive foi lançado na versão 109 do VS Code, mas aqui você já conseguiria ver que tem uma conversa que eu tenho que fazer alguma coisa. Às vezes, a sua conversa pode ter ligação... Vou pegar aqui o que nós tínhamos feito anteriormente.

**[05:51]** tem algo que eu não mostrei, se você apertar para cima ele vai armazenando o histórico nós poderíamos usar, na verdade não está aqui, fazer aquela... eu quero criar uma feature de alph ia falar que eu vou criar o app-request etc então ele vai acabar Delegando isso para o CodeAgent, como nós já tínhamos visto. Aqui ele vai fazer algumas perguntas. E aí, mesmo que você tenha terminado tudo, ele vai aparecer aqui um ClosePullRequest. Da sessão você consegue fechar uma PullRequest. Só quando ela estiver totalmente mesclada ou fechada, é que ele vai mudar o status para o normal.

**[06:41]** É porque aqui eu marquei apenas o que eu preciso de intervenção. Então nós temos que ficar de olho que essas sessões devem, com o tempo, ser integradas a várias coisas que, através dela, você pode ter uma... estar ligado com uma tarefa. Enquanto essa tarefa não estiver concluída, ela vai ser marcada com um azul ou referenciada de alguma outra forma. À medida que você vai interagindo com a sessão, Como as LLMs hoje trabalham de modo stateless, tudo que vai acontecendo no histórico é enviado, mas nós temos uma janela de contexto. Hoje o GitHub Copilot, isso aqui eu gostei muito que foi lançado, é esse ícone que te permite ver quantos tokens do total de tokens da sua janela de contexto já foi preenchido.

**[07:37]** Quando chegar aos 128.000 tokens, o que o Copilot vai fazer? Toda a ferramenta vai criar a sumarização do histórico para que abra a janela de contexto e você continue interagindo. E, obviamente, quando sumariza, nós vamos perdendo detalhes ou determinada riqueza do histórico que aconteceu. Então, agora, nós conseguimos facilmente saber quantos por cento desse consumo são instruções do sistema, é definição de tools, são as mensagens de usuário e outras coisas que vão acontecendo. O ideal é que nós saibamos usar com discernimento para não chegar naquele ponto de alucinação e ter aquelas experiências ruins com a inteligência artificial. Então, fique ligado nessa opção aqui.

---

← [Símbolos de prompt do Github Copilot](../m02-chats/fc20-m02-a03-simbolos-de-prompt-do-github-copilot.md) · [Checkpoints](../m02-chats/fc20-m02-a05-checkpoints.md) →
