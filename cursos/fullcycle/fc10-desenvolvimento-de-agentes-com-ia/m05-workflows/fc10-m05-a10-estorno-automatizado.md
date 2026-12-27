---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Workflows"
aula: 10
titulo: "Estorno automatizado"
duracao: "14:02"
status: transcrita
conteudo_id: 18574
video_id: "774ef14b-5ae6-468e-bc79-88f79bdfe6c1"
temas: []
---

# Estorno automatizado

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Workflows](fc10-m05-workflows.md)

← [Agente investigador de estorno](../m05-workflows/fc10-m05-a09-agente-investigador-de-estorno.md) · [Linear, InputSchema e agente de escalonamento](../m05-workflows/fc10-m05-a11-linear-inputschema-e-agente-de-escalonamento.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer o estorno automatizado. Nós vamos investigar com o que nós vimos na última aula a situação ali do estorno. Uma vez que o agente emite o seu parecer, teremos um function code que faz a triagem e depois o estorno automático. Então, a primeira coisa que nós temos que configurar é na triagem... Ao verificarmos se tem relação com o estorno, ele vai para esse caminho ao invés desse outro caminho que nós temos aqui no grafo. Portanto, aqui em cima, logo depois, porque nós temos essas informações básicas aqui no state, nós podemos fazer um if, e eu coloquei uma função simples para ver se precisa de resolução de refund.

**[00:54]** Como nós temos dentro do classification needs refund, E o confidence, nós vamos usar para ver se ela está true e se o confidence é maior que 60%. Então, que é uma lógica, obviamente, fictícia. Nós consideramos que, de fato, esse estorno tem que ser analisado. Então, veja que eu posso ter a necessidade de estorno, mas uma confiança baixa, ele iria para o atendimento. E do atendimento, talvez, poderíamos escalar. Nós poderíamos criar esse caminho também. Então, se verificarmos que precisa de resolução de refund, ele vai para o caminho Refund Investigator. Então, nós vamos ter que declarar essa linha aqui.

**[01:43]** Refund Investigator puxa o agente Refund Investigator Agent. Ok, ele vai executar, nós já sabemos como que isso funciona. E agora vem o próximo nó com a triagem. Então, depois que tiver a investigação, vamos ter a triagem do Refund Node. O que ele vai fazer? Ele recebe o Node Input e essas informações que vão estar no objeto, inteiramente validadas. Então, nós podemos ter dois tipos de decisão. Ou é Refund ou é Escalar. Então, se não for Refund, aqui nós vamos escalar.

**[02:32]** Esse passo do Python serve para quando eu não quiser colocar nada no if. Por enquanto, se eu deixar a instrução vazia, é um erro de sintaxe. Então, aqui nós podemos prosseguir com o escalonamento. Então, nós vamos pegar o mês, os itens indevidos, o customer ID. Nós vamos calcular. Esse veredito que aconteceu. Então, tem esse computeRefundable. Veja só. Nós estamos chamando o billing mais uma vez com o getInvoice para poder pegar qual é a fatura que tem que ser estornada.

**[03:26]** Então, se tiver um erro, nós retornamos como resultado aqui um erro. E tem a razão. Caso contrário, nós vamos varrer cada item para ver se de fato... Ele está batendo com o que nós mandamos, porque se tiver alguma coisa inválida, não tem nenhuma linha, porque isso aqui é a segurança que a gente está consultando essa informação novamente. Consegui consultar a linha fatura existe, então vamos somar o que foi identificado e analisar se essa somatória é maior que o RefundMaxLimit. Então nós vamos ter duas variáveis, eu acrescentei elas aqui no EnvExample. Eu tenho o Threshold e o Max. Então, o Threshold é 50.

**[04:14]** Então, até esse teto a gente faz automático. E aí tem um 200 que já está extrapolando, que aí a gente tem que ter um cuidado maior. Então, o que eu estou analisando aqui é se é maior que esse limite. Então, nós vamos bloquear esse Refund. Ou nós vamos retornar OK. Então, eu sempre retorno aqui um dicionário com as informações pertinentes. Essa função aqui é uma função que está fazendo uma análise totalmente direta, sem a LLM. Então, ela retorna esse que eu chamei aqui de calc. Então, se tiver o status not found inválido, o block refund, que ele ultrapassou o limite, também eu vou prosseguir com o escalete.

**[05:09]** Agora, se eu fiz toda essa análise, então nós vamos tentar fazer o refund automático. Mas nós temos que tomar o devido cuidado. Na verdade, eu até vou pegar essa partezinha aqui. Ela não faz sentido mais embaixo do que em cima. Então, analisei tudo. Se o limite não foi quebrado, eu vou pegar o Amount e ver se ele está dentro daquele True Short que é 50. Eu criei também, se eu não tinha mostrado, eu criei um Env lendo já direto, conseguimos importar o env aqui sem ter que ficar fazendo código de os .environ, que é a parte do Python. A gente já consegue usar diretamente.

**[06:05]** Então, se for maior, então também aqui nós vamos prosseguir com o escalete. A questão é que cada um desses prossegue com essa human in the loop, passando determinadas informações. Então, passou de tudo isso, sabemos que o amount é 50 ou menor que 50. Então, nós vamos gerar um objeto com as informações necessárias para que nós possamos fazer o nosso estorno. Então, esse auto-refund-request nada mais é do que um tipo do pidentic em que nós adicionamos todas as informações. Por quê?

**[06:52]** Dessa forma aqui... Esse auto refund, que é o novo caminho que nós vamos mandar e vai ter um novo function code, ele recebe a informação validada. Aqui eu posso, nesse output, eu posso passar um dicionário, pode passar um valor básico, mas trabalhando com o pai dentro fica bem melhor, porque está validado. Então, quando tivermos aqui a triagem, nós vamos analisar o caminho. Ah, é um auto-refund? Então vamos colocar auto-refund node, que nós possamos processar.

**[07:39]** Então aqui nós vamos definir um node com async def auto -Refound node. Então nós vamos receber o contexto e o auto-refund request. Então veja que a primeira vez que nós estamos pegando, apesar de que tem o refield, nós já tínhamos feito antes. Um nó. Function Code passando para outro Function Code direto, mas agora esse aqui é bem mais importante. Nós vamos fazer esse estouro. A primeira coisa que nós precisamos fazer é aquela verificação inicial do ticket. Como eu já tinha falado, a gente não está se importando aqui com camadas, fazer alguma coisa de serviço, aplicar qualquer boa prática.

**[08:28]** Estamos duplicando o código, mas isso depois seria facilmente ajustado. E agora, depois que eu já vi que o ticket já existe, antes de fazer qualquer coisa de salvar ali o ticket, nós usamos o Bidding Issue Refund. Então, nós temos que passar o Customer ID, o Amount e Reason. Vai ser uma frase... Na verdade, vamos colocar só Refund aprovado, né? Vamos colocar esse automático. Então, o customer ID pegamos do ticket, o amount do node input.

**[09:14]** Então, se isso aconteceu com sucesso, aí agora vem um ticket response. A própria IA já sacou o que eu quero fazer. Então, o seu pedido de reembolso foi aprovado, processado, o valor tal. Vou tirar esse S daqui, referente à fatura do mês tal, com as linhas tal, e será creditado na sua conta em até 5 dias úteis, enfim. Aí depois vem o status, atualizou o ticket e retorna a mensagem. Então, pronto. Agora temos que importar corretamente aqui.

**[10:00]** Temos vários nodes, né? Vou colocar tudo em múltiplas linhas porque aí fica fácil para que a gente veja melhor. Pronto. Então agora vamos... Fazer aqui o ADK Web na pasta Agents, porque nós temos que criar o ticket. Então, vamos selecionar o ticket Receptionist. Quero criar um ticket de estorno da fatura de junho de 2026. Ele vai fazer a classificação e vai registrar o ticket. Então, pronto.

**[11:01]** Agora, vamos para o ticket Resolution. Então, tem o ticket ID, que é o que foi gerado. Então vamos mandar qualquer coisa e agora veja o tamanho do nosso grafo. Tem certa complexidade. Eu fiz errado exatamente porque não tem o ID correto aqui. Tem que colocar o C203, porque senão ele não vai conseguir consultar. Conforme ele retornou aquele erro ali.

**[11:47]** Vamos pegar a mensagem para não ter que digitar de novo. O usuário está correto. Agora sim. Então, vamos para o Ticket Resolution, Ticket Age. Vamos acompanhar todo o andamento do grafo, porque à medida que ele for fazendo as coisas, nós vamos vendo. Ele foi no Finding Voices. Agora, pegou esse caminho daqui. Então, ele tomou a decisão de Refund, e aí foi para o Auto Refund e teve ali o pedido que foi feito. Então, o nosso grafo tomou este caminho. Ele chegou aqui no Refund Investigator.

**[12:49]** Teve o findVoices que não vai aparecer aqui porque ele só vai mostrar os caminhos que foram feitos, a tool está dentro do agente. Então aqui também não temos o default no refundNode, mas nós já fizemos toda a lógica dentro dele, aconteceu o autoRefund, então houve o estouro. Então aqui nós agora temos um vislumbre com o que é... Criar uma aplicação ágil. E você pode começar a questionar agora se os agentes de IA que você trabalha, será que quantos agentes existem? Quais os fluxos podem existir lá? Outros vão trabalhar de forma semelhante também.

**[13:36]** Você não sabe quantos agentes vão ter ali. Você sabe que o core da aplicação são agentes de IA. Então, um cenário como esse é algo fantástico porque... Eu tenho um agente de A tomando essa decisão do reembolso, mas delegando mesmo a operação crítica para ser determinística, para ler para o function code, que é mais um nó que nós temos no nosso grafo.

---

← [Agente investigador de estorno](../m05-workflows/fc10-m05-a09-agente-investigador-de-estorno.md) · [Linear, InputSchema e agente de escalonamento](../m05-workflows/fc10-m05-a11-linear-inputschema-e-agente-de-escalonamento.md) →
