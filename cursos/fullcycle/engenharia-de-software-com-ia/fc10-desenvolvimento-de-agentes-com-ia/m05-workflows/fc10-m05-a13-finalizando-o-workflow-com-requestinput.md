---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Workflows"
aula: 13
titulo: "Finalizando o workflow com RequestInput"
duracao: "13:35"
status: transcrita
conteudo_id: 18577
video_id: "3125dde3-16ef-47eb-943b-36e30d139d11"
temas: []
---

# Finalizando o workflow com RequestInput

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Workflows](fc10-m05-workflows.md)

← [Adicionando escalonamento no workflow](../m05-workflows/fc10-m05-a12-adicionando-escalonamento-no-workflow.md) · [Limitação do Workflow com Tool Confirmation](../m05-workflows/fc10-m05-a14-limitacao-do-workflow-com-tool-confirmation.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer a confirmação desse estorno que está acima do teto, dado o processo que nós criamos. Porque agora nós temos esse escalonamento, depois que se cria no linear, cria-se também no banco de dados, chegou aqui na triagem, aí nós temos que parar o processo como se fosse uma tool confirmation. Nós já aprendemos durante essa disciplina, para que um usuário autorizado possa fazer a confirmação. Porém, nesse caso, nós não temos uma tool. Vamos voltar aqui para o código, porque quando chega na triagem do escalonamento, se eu verifico que não há falha e que tem o Refund Confirmation, o que nós vamos fazer?

**[01:02]** Nós já poderíamos resolver aqui, mas... sempre a dica que eu estou mostrando nesse capítulo. Sempre crie nós menores, porque fica fácil na hora de você ver o graph, fazer debug, a IA, também na hora que você estiver desenvolvendo o seu agente de IA com IA, fica tudo mais fácil. Então, na verdade, aqui eu vou criar uma nova rota que eu vou chamar de Refund Await Input, porque vai precisar de uma entrada do usuário. Então, disso, vai desencadear, vamos abrir o agent do workflow, então nós vamos ter refund, await, input.

**[01:51]** Então eu vou criar o await, refund, input, node. Então vai ser mais um nó, aqui nós vamos colocar async, def, com o mesmo nome, e aqui eu não tenho nenhuma informação, obviamente nós... Podemos receber alguma coisa aqui, nós já aprendemos a passar através do output, mas eu não tenho nenhuma necessidade. O que nós vamos retornar aqui vai ser um request input, que ele é parecido com o tool confirmation, na verdade é muito parecido. Então aqui de eventos nós vamos requisitar o request input.

**[02:42]** Nele nós vamos definir primeiro qual é a mensagem que vai aparecer para o usuário. Vai aparecer o irmão da KWeb, ou que a gente mostraria... para alguém que estivesse manipulando numa outra interface. A gente pode colocar assim, aprovação humana necessária para o refund, algo do tipo. Vamos colocar para o store. A ideia é passar, eu vou colocar de uma forma mais didática, mas obviamente não precisaria ser dessa forma. Vou colocar assim, responda com...

**[03:32]** confirmed igual a true para provar ou confirmed igual a false para provar. Lembra do que nós já fizemos de tool confirmation? Em alguns dos exemplos, temos aqui tool confirmation. Será que é exatamente esse? Exatamente isso aqui. Temos o Tool Context, verificamos ali no Tool Confirmation se é Confirmed. Aqui é a mesma ideia. Então, temos essa primeira parte. Agora, a segunda vai ser o Response Schema, para que a gente delimite padrão conforme as informações que nós queremos. Pense que nesse Request Input nós poderíamos preencher sem o Confirmed True ou qualquer coisa que a gente quisesse.

**[04:23]** Então, aqui é um JSON Schema. Vou falar que ele é do tipo Object. Nós vamos receber um Confirmed que é do tipo Boolean. Pronto. É somente isso. Mas aqui carrega -se muito mais lógica, em termos do que vai acontecer por trás. Então, quando redirecionar para esse Refund Await Input, vai bater aqui, por causa da nossa rota. Mas ainda não acabou. Por quê? Quando eu tiver o Await Refund Input Node, aí eu posso tomar duas decisões.

**[05:22]** Alguém já confirmou que tem que fazer o reembolso. Então, eu poderia reusar o AutoRefundNode, porque ele já faz todo o reembolso para a gente, ou até criar um outro nó que faria, às vezes, esse reembolso de uma maneira um pouco diferente. A princípio, eu não quero mexer no AutoRefundNode, porque vai ser idêntico, mas nós temos que verificar se tem aquele Confirm para provar ou não. Como nós já vimos lá com o ToConfirmation. Então, eu vou criar mais um nó, só para deixar separado, acho que isso vai ser bom, vou fazer a função de RefundWithConfirmation.

**[06:16]** Então, nós vamos receber aqui um NodeInput, vou colocar como dicionário genérico, porque nós não vamos... nós vamos receber o retorno disso aqui, tipo... de um dicionário, que não tem um tipo forte, não é nada do PyIdentic. Nós vamos receber, na verdade, um CONFIRMED igual a TRUE. Então, nós colocamos esse dicionário genérico. Primeira coisa, vamos pegar o TICKET ID. Nós precisamos pegar ele do contexto também. Então, preciso aqui do contexto. E a gente pode fazer aquela mesma verificação, que eu não estou preocupado com repetição de código.

**[07:06]** Consultamos, e aí se o ticket não existe, ticket não encontrado. Então agora eu pego o Confirm, e ele está no Node Input, porque quando voltar, então isso aqui vai ser a entrada do meu nó. Então, se eu tiver, se não Confirm, nós vamos falar que foi analisado, que não foi aprovado, então ele vai ser resolvido e salvo. Agora... Caso seja aprovado, então nós vamos processar o reembolso. E aí o que nós fizemos aqui em cima vai ser exatamente esse mesmo código.

**[07:54]** Ele tem a resposta final. Ok, então eu tenho acesso ao nosso billing fake, ele chama o issue refund, tem aqui o response e salva. Mas veja que nós temos erros de variáveis que nós não temos aqui. Nós não temos... Nós não vamos ter essa informação no Node Input, diferente do Auto Refund que nós criamos o Auto Refund anteriormente com essas informações. Então eu preciso do Refund Amount, Refund SKU e só. São essas informações aqui. E do Refund Mouth também.

**[08:51]** Então, como que nós vamos lidar com isso? É porque... Eu preciso capturar essas informações e o último lugar que nós manipulamos essas informações é antes aqui na triagem. Nós temos essas informações aqui na triagem. Então nós podemos adicionar essas informações como state delta aqui ou poderia adicionar até aqui na triagem. Eu vou preferir adicionar aqui por mais formalidade, então nós vamos colocar state delta, então refund, amount, month e o sku.

**[09:42]** Que aí eles vão fazer parte do state, então veja que tem essa diferença. Nós vamos pegar essas informações, vou colocar assim, refund, amount, pega do state, month e o sku. Então aqui mudamos para as variáveis e aqui também mudamos para as outras. Pronto. Agora, esse Refund with Confirmation, ele vem para o nosso agente aqui. Ótimo. Agora vamos recarregar aqui só por precaução e vamos fazer o teste. Então, vamos criar um novo ticket. Eu vou reusar a mensagem que a gente já tinha feito.

**[10:46]** Então, o usuário aqui continua... Na verdade, aqui precisa ser o C204. Vou criar nova sessão. Mando a questão do estorno de junho de 2026. Ele vai registrar o ticket. Vamos criar uma nova seção no ticket resolution. Então, aqui vem o ticket ID com o valor. Então, vamos lá. Já está buscando a fatura. Refund confirmation. E a gente vai ver que ele vai parar o processo. Ele vai pedir que... vai ser idêntico ao to confirmation. Agora ele vai escalonar lá no linear.

**[11:43]** Está salvando a sessão no linear, criando o ticket escalonamento localmente. E agora vem o ADK request input, com o que nós colocamos. Então ele vai dar já a opção, como temos um JSON esquema que define toda a tipagem, nós temos a definição em JSON, payload, podemos passar, inclusive o payload é interessante. Eu poderia passar essas informações também ali do refund, mouth e outras coisas, que eu mostraria para o usuário, olha, você autoriza essa operação, envolve essas informações, tem esse valor, esses valores aqui envolvidos. Então, ok, eu marco aqui, como ele já está me dando a opção, e submeto novamente. Pronto, então, seu pedido foi aprovado. Então, agora vamos olhar o que aconteceu.

**[12:45]** Então ele foi para o awaitRefundInputNode e o RefundWithConfirmation. E assim nós terminamos esse fluxo que é o mais complexo do nosso grafo. Então, lembrando mais uma vez o que nós criamos aqui, nós criamos um fluxo com o escalonador que ainda é potente, porque se acontecer qualquer reexecução e é possível, nós não vamos correr nenhum risco de duplicar isso. no linear, ou até mesmo duplicar linhas no banco de dados. Utilizamos essa opção aqui para requisitar essa autorização de restore.

**[13:31]** Então, terminamos o nosso workflow.

---

← [Adicionando escalonamento no workflow](../m05-workflows/fc10-m05-a12-adicionando-escalonamento-no-workflow.md) · [Limitação do Workflow com Tool Confirmation](../m05-workflows/fc10-m05-a14-limitacao-do-workflow-com-tool-confirmation.md) →
