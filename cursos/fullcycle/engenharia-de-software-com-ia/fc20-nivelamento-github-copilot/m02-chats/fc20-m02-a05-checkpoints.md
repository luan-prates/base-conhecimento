---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Github Copilot"
modulo: "Chats"
aula: 5
titulo: "Checkpoints"
duracao: "07:45"
status: transcrita
conteudo_id: 17493
video_id: "e7fde4ef-85ce-491c-851e-856e51af09f0"
temas: []
---

# Checkpoints

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Github Copilot](../fc20-nivelamento-github-copilot.md) › [Chats](fc20-m02-chats.md)

← [Sessions](../m02-chats/fc20-m02-a04-sessions.md) · [Smart actions](../m02-chats/fc20-m02-a06-smart-actions.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre os checkpoints. Como nós já falamos de uma sessão, o checkpoint está presente em uma sessão. Ele é um estado das mudanças dos arquivos disparado de acordo com a mensagem que você fez para o GitHub Copilot. Então, como essa mensagem que está aqui? Eu pedi para ele persistir os pagamentos usando uma biblioteca e etc. Isso aqui vai acabar desencadeando em criação de arquivo, adição de linha, remoção de linha e tudo mais. Então, ele cria um estado da mudança desses arquivos, permitindo que, à medida que o chat vai avançando, eu posso estar aqui nesse espaço e voltar novamente para cá.

**[00:54]** Então ele descarta todas as mudanças que foram feitas e deixa somente essas aqui. Mas eu consigo regredir, eu consigo refazer de novo. Ah, eu quero voltar lá para aquele estágio que está lá na frente. Então eu volto para lá, ele vai modificar toda a cadeia de arquivos novamente. Então isso aqui ajuda demais porque você pode desfazer, às vezes, muitas coisas erradas que a IA fez ou você quer refazer de novo porque você viu que dá para consertar, enfim, por qualquer motivação. Mas aqui vai uma dica importante porque o melhor gerenciador de versões e de arquivos que nós temos é o próprio Git. Então, ainda mais agora, com esse paradigma de usar IA para desenvolver, fazer os commits com uma frequência maior é indispensável, não tenha medo. É porque com Git nós podemos regredir e desregredir o que vai ser limitado com GitHub Copilot. Porque nós vamos ver aqui que se essa primeira mensagem for regredida nós vamos perder todas as mudanças e eu não consigo voltar ao estágio que estava antes. Nós temos que tomar esse devido cuidado, mas enfim.

**[02:18]** Vamos chegar aqui até o final. Nós temos tudo o que foi construído, oito arquivos que foram modificados, temos as linhas que foram adicionadas, as linhas que foram removidas. Mas vamos imaginar que, ao longo da sua interação com o Copilot, você quer ver as mudanças etapa por etapa. Então, dessa primeira mensagem, Ele mostra que é uma sub-área das mudanças chamada de Changed Files. Veja, eu consigo clicar nessa entidade, que foi um arquivo criado do zero, não tem nenhuma linha removida, apesar que ele mostrou uma linha aqui em cima, é um arquivo que não existia antes. Mas, mais pra frente, a mensagem que eu pedi para ele mudar o nome dessa entidade para Payments, ou seja, no plural, ele vai modificar novamente alguns arquivos. Ele modificou 5. Então, quando eu marco, olha que legal, ele mostra apenas a mudança. Então, essa opção não vem por padrão no Copilot, você pode habilitá-la através dessa instrução que está aqui. É esse.

**[03:41]** chat.checkpoints.showFileChains igual a true. Uma vez fazendo isso, as próximas interações ele já vai mostrar exatamente ali daquela forma. Então você vai conseguindo ver essas modificações. Agora, como que funciona o checkpoint pra valer? Nós podemos regredir pra antes dessa mensagem que está aqui, através desse restore.checkpoint ou com esse botão que está aqui, que é o Restore to Last Checkpoint. Então eu vou clicar aqui, e aí eu consigo reaplicar novamente, fazendo um redo. Pronto. Eu tenho que tomar cuidado da forma que eu estou usando a aprovação dos arquivos, porque se eu clico aqui na entidade, Ele ainda está mostrando as linhas que foram modificadas, inclusive com S. Se eu marco aqui com um Keep ou um Undo, Ele consegue reverter, mas ele não vai mostrar as linhas que foram modificadas ou não. Por isso que é importante ter esse intermediário entre o intervalo das conversas, porque aí você consegue... Eu vou até mostrar aqui o exemplo. Vou confirmar aqui.

**[05:12]** E agora confirmado, quando eu venho aqui e clico, eu consigo ver a modificação, mas se eu abrir o arquivo novamente, eu não vejo mais. Então, se ele reinstaura, não vai mais permitir que você aprove ou não. Tá, ele reinstaura, mas isso é somente a questão do keep e do undo, é somente uma vez. Mas nós temos que tomar cuidado exatamente quando nós queremos regredir até a primeira mensagem daquela sessão. Porque se eu fizer, inclusive, uma edição novamente, que vai ser a mesma coisa de fazer a regressão dela. Eu já tinha passado uma opção aqui no Settings. Vamos ver. É a parte aqui do Hover.

**[06:03]** Essa parte aqui, o edit request, a request é justamente a mensagem que você está enviando, isso permite que eu chegue em qualquer mensagem e faça a edição dela. Então se eu refizer isso aqui, ele vai me mostrar que ele vai perder tudo, então a mudança em todos os arquivos. Se você fizer isso em mensagens internas, então aqui ele só vai refazer daqui pra baixo e ele mantém o histórico de cima. Ele mantém, na verdade, o estado de cima. Então tome cuidado com isso. Aqui eu vou fazer um restore. Na verdade, ele tá me mostrando aqui essa parte do restore. Deveria mostrar o botãozinho pra eu poder regredir. Mas vamos regredir aqui.

**[06:57]** E agora ele vai mostrar o de cima. Então se eu fizer a regressão aqui é a mesma coisa de editar a mensagem lá, de ter tudo do zero. Ele até volta a mensagem para o chat para que eu refaça novamente. Então todos os arquivos aqui, exceto o package.json que ainda ficou com alguma coisa, eles estão todos zerados. É bom que você faça aqui o undo ou keep para tirar desse estado e não gerar um conflito ou uma confusão do que foi alterado que não está aí você faz tudo novamente então esse checkpoint ajuda nesses determinados momentos mas nada impede de que você o use em conjunto com o git para que você tenha um controle melhor dessas versões dos seus arquivos

---

← [Sessions](../m02-chats/fc20-m02-a04-sessions.md) · [Smart actions](../m02-chats/fc20-m02-a06-smart-actions.md) →
