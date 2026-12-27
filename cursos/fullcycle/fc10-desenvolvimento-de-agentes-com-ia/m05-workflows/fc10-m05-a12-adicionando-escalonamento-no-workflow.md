---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Workflows"
aula: 12
titulo: "Adicionando escalonamento no workflow"
duracao: "12:14"
status: transcrita
conteudo_id: 18576
video_id: "a3e6f9de-ffa9-4ddd-ab26-3065c3b04b10"
temas: []
---

# Adicionando escalonamento no workflow

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Workflows](fc10-m05-workflows.md)

← [Linear, InputSchema e agente de escalonamento](../m05-workflows/fc10-m05-a11-linear-inputschema-e-agente-de-escalonamento.md) · [Finalizando o workflow com RequestInput](../m05-workflows/fc10-m05-a13-finalizando-o-workflow-com-requestinput.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos adicionar o nosso agente de escalonamento, o escalonator agent, no meio do workflow. Então, onde que ele vai entrar no meio desse processo? Depois que nós fizermos o refound investigator, podemos fazer o auto -refound, mas dentro desse agente, temos no output schema, decision. Pode ser refund ou escalate. Então, nós vamos... capturar isso na triagem do estorno e colocar o escalate equivale ao escalator agent.

**[00:50]** Então, acho que aqui já importou de forma correta. A descrição nós não tínhamos mudado antes, vou aproveitar o momento, foi passando o tempo e não mudamos, então pronto. Agora vamos para o node. Então, aqui embaixo na triagem, temos a parte do auto -refound, e nesse if que o amount é maior que o threshold, que é o 50, é que nós vamos colocar. Então, nós conseguimos fazer o escalonete nesses três lugares. Cada um dos três lugares nós vamos passar informações diferentes.

**[01:38]** Então, aqui eu vou retornar o evento em que, em actions, Vamos ter o event actions. Então nós já sabemos que o route vai ser igual a escalonate e temos que passar o output. Vamos pegar novamente, agora é um monte de agent .py, né? Antes tínhamos um monte de index .ts, agora são vários. Vou colocar escalonator, é esse aqui.

**[02:28]** ele tem o escalonator input. Então, o output deste evento tem que ser o input do outro. Então, nós vamos chamar o escalonator input, passando as três informações. Então, vem o intent, que aqui vai ser o refound confirmation. Então, chamamos novamente o escalator input ponto... Na verdade, é escalator intent que temos um em um com essas informações. Então passamos aqui, we found confirmation. Summary vai ser um texto, o pedido de um estorno, vou deixar com que aí eu preencha o pedido de estorno, referente, a fatura e etc. E a severidade, que aí nós poderíamos fazer um certo cálculo.

**[03:38]** eu acho que eu tenho essa função já aqui em cima, eu passo o status e o amount. Então, se for igual a um block e found é alto, porque eu bloqueei de alguma forma, identifiquei um problema, se é not found ou invalid, porque eu posso não ter encontrado ali abaixo, E se o amount não existe, Ou melhor, se ele não é None, e se ele é menor que duas vezes o threshold, Então, eu considero como alto ou médio. Eu criei uma lógica de exemplo para que Nós pudéssemos colocar aqui e não ter apenas uma informação fixa. Então, nós poderíamos colocar toda essa lógica. Veja, Mais uma vez, nós estamos nos pautando pelo determinismo para mandar as coisas para o agente e não deixar que tudo seja processado por IA também.

**[04:41]** Então, excelente. Temos... Tudo isso aqui feito, Colocamos o escalate. Agora, O que vai acontecer quando o escalator agent processar? Então, mais uma tupla do escalator agent Vai para um function code. Nós vamos ter uma triagem da escalação. Vou colocar uma triagem de escalation. Acho que já está de bom tamanho. Assim, dessa forma. Pronto.

**[05:29]** Então, vai ser mais um node, vamos colocar aqui de baixo, node, def, Vamos colocar já um async aqui, só que eu acho que não é necessário, mas podemos colocar. Nós vamos receber como node input o escator output, e aí nós vamos tomar alguma providência. Então, se eu tiver node input status, diferente de failed, que nós podemos ter, Vamos voltar aqui, nós podemos ter created, reused e failed. Então, se for diferente de failed, aconteceu sucesso.

**[06:21]** Então, eu vou olhar se o node input é um refound confirmation. Ah, um refound confirmation. O que nós vamos fazer? Nós vamos ter que parar o nosso processo, porque Aí vai precisar da ação lá externa do usuário. Mas o que nós vamos fazer aqui depois disso? Nós não vamos definir nessa aula. Então, eu vou colocar apenas um pass. Mas aí nós vamos ver que há esse nó. Agora eu preciso voltar aqui e importá-lo. Importou aqui em cima. Já temos um grafo bem complexo. Pronto. Então, agora em termos de execução.

**[07:10]** Vamos fazer o ADK Web apontando para Agents, Porque agora nós vamos precisar criar o ticket e tudo mais. Então, vamos selecionar o ticket Receptionist. Como nós temos a questão do estorno maior, eu Acredito que seja o usuário 204, que é o que está aqui. Então, a fatura de junho que ele vai extrapolar. Na verdade, aqui ele tem que estar dentro do limite. Vamos testar com esse cara que eu acredito que vai dar certo. Então, user. Pronto. Então, vamos colocar aqui.

**[08:00]** Quero criar um ticket para se Tornar fatura de junho de 2026. Vai fazer a classificação. Então, o usuário solicita o estorno da fatura que se enquadra em questão de cobrança. Vai a billing. Pronto. Então, vamos para TicketResolution. Então, agora, TicketId e vamos lá. Agora, olha a complexidade do nosso grafo. Está ficando bem interessante. E assim vai.

**[08:47]** Podemos ter um grafo bem mais complexo do que esse. Aqui é a boa vontade da LLM. Então, olha só o que aconteceu. Tivemos aqui... Find Invoice, nós estamos no Refund Investigator. Então, ele colocou a decisão Refund, ou seja, tem que fazer o estorno, só que o valor é maior. Então, foi para a triagem do Refund. Então, ele vai dar entrada no escalador com o Refund Confirmation, com o assunto, tem lá o pedido de 480 reais, a fatura de junho.

**[09:36]** E aí vai entrar no nosso agente de escalonamento. E aí, no final das contas, ele foi aqui para o escalador e nós não conseguimos ver o processo. Será que tem alguma coisa incorreta? Porque também nós não retornamos nada aqui. Então, poderíamos colocar um teste só para que a gente veja mais esse grafo, mas antes até de eu fazer de novo, vamos olhar agora o que está acontecendo.

**[10:29]** Olha só o caminho, então ele vai no Start, triagem do Ticket, Refund Investigation, triagem do Refund e o Escalador com todo o aparato que ele tem. Aí depois ainda eu teria a triagem do escalonamento. Eu fiz a criação de outro Ticket e justamente agora com a mudança que nós fizemos, então agora ele bate na triagem do... escalonamento e terminou. Mas ainda nós vamos ter um último passo aqui. Então agora, voltando até para as nossas issues, temos essa última que foi feita.

**[11:18]** Pedido de refund de tantos reais. Enfim, poderíamos calibrar da forma que fosse necessária. E a questão justamente, aqui eu não quero falar de outras plataformas ou... querer focar no linear. A questão do webhook é irrelevante para o nosso agente de IA, porque ele vai acabar fazendo uma chamada para a API, nós vamos formatar os dados conforme o agente de IA precisa, mas tudo vai desencadear, fez aqui o don, desenvolveu para don, desencadeou, o webhook vai lá para a nossa API, mas então fizemos essa parte, agora nós vamos criar a última parte, Que nós vamos criar... que nós vamos construir esse workflow, que é aprovar esse reembolso acima do teto.

---

← [Linear, InputSchema e agente de escalonamento](../m05-workflows/fc10-m05-a11-linear-inputschema-e-agente-de-escalonamento.md) · [Finalizando o workflow com RequestInput](../m05-workflows/fc10-m05-a13-finalizando-o-workflow-com-requestinput.md) →
