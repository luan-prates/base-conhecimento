---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Workflows"
aula: 7
titulo: "Agentool e integração ao atendimento ao grafo"
duracao: "20:33"
status: transcrita
conteudo_id: 18571
video_id: "bee4e93a-67c6-47d8-9483-8cb59af86341"
temas: []
---

# Agentool e integração ao atendimento ao grafo

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Workflows](fc10-m05-workflows.md)

← [Criando agente de atendimento com MCP](../m05-workflows/fc10-m05-a06-criando-agente-de-atendimento-com-mcp.md) · [Reflexão sobre determinismo e não-determinismo](../m05-workflows/fc10-m05-a08-reflexao-sobre-determinismo-e-nao-determinismo.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos integrar o agente de atendimento geral, que responde às dúvidas gerais, faz até operações da conta através do subagente operador da conta, ao nosso grafo. Nós vamos integrá-lo ao workflow do Ticket Resolution. Então, nós voltamos para a triagem, que é esse novo caminho. Se ele não for Out of Scope, nós retornamos um evento em que nós vamos definir a rota. Vamos colocar o mesmo nome do agente, porque aí vai ficar fácil. Em inglês também, até poderíamos mudar o nome desse atendente, porque às vezes o nome Customer Service é o nome que seria mais adequado ao atendimento, mas aí Service pode gerar confusão no meio do nosso projeto.

**[00:54]** Então eu vou manter esse nome aqui mesmo. Então, dessa forma, nós vamos vir aqui. E aí, quando for o attendant, ele vai para o nó, que é o subagente. Ele importou certo aqui agora, acho que sim, é porque ele tem um delayzinho até assumir essa mensagem. Porém, isso aqui não vai ser suficiente, porque o nosso atendente necessita de duas informações que precisam estar no state, o ticket message e a classification justification. Mais o operador da conta que precisa do Customer ID, mas ele precisa também da mensagem que já estaria no State. Então, nós precisamos adicionar essas informações no State antes de realizar o redirecionamento.

**[01:46]** Elas já vão ser acessíveis. Então, nós usamos o ContextState passando o TicketMessage. É só pegar as informações que nós já temos. E tem o Customer ID. É tudo bem do Ticket. Aqui nós poderíamos pegar também o context e o user ID. Mas é até bom pegar com o ticket Customer ID, porque a gente não teria que mudar o usuário na hora de usá-lo no ADK Web, mas na hora de criar com o ticket receptionist, nós vamos ter que mudar o usuário para poder brincar com a questão da conta. Se eu quero apenas testar uma resposta genérica, não precisamos mudar o ID do usuário, que vai acabar sendo o Customer ID. Então, pronto.

**[02:35]** Com isso aqui, o nosso agente vai ser executado, mas e agora o final desse grafo? Porque temos o atendente, e o que vai acontecer depois daqui? Nós vamos precisar salvar as informações no banco de dados. E essa discussão, essa visão sobre como fazer isso é importante, porque vem mais uma vez o contraste do determinismo versus o não determinismo. Nós poderíamos chegar nesse atendente, no System Prompt, e colocar uma tool que vai realizar esse salvamento. Ah, então depois que você finalizou tudo, então salve aqui as informações do ticket e segue a vida. Mas veja, uma vez que a gente tem esse workflow e A oportunidade de fazer essa operação de forma linear, nós Vamos... economizar mais complexidade no System Prompt.

**[03:35]** Vamos ver se isso aqui depois pode ir mudando. Não deixamos chance para o acaso. Nós vamos ter certeza, não vai restar nenhuma dúvida, que depois desse agente nós vamos salvar de fato. Então, eu gosto dessa ideia do determinismo, essa ideia de ter um nó para um nó pós que resolve. O que o agente anterior fez, isso não significa que eu estou dizendo aqui que o agente não tem que salvar nada no banco de dados, não tem que escrever nada. Não, mas esse resultado que está saindo do agente nós podemos deixar para um nó. Então a ideia vai ser semelhante ao que nós fizemos com o Fuse.

**[04:27]** Até para ficar um nome sugestivo, vou colocar assim, FinishTicketNode, porque em inglês fica complicado colocar um... FinishCustomerService, porque service já é um nome muito utilizado em programação. Então, nós já temos o Ticket ID, nós vamos consultar, mas eu vou precisar das informações que o atendente vai retornar através do output, e aqui nós ganhamos o NodeInput, que vai ser do tipo AttendantOutput. Isso aqui é muito... importante porque não só eu recebo essa informação e ela não vai ser apenas um dicionário, ela vai ser um objeto. Aqui nós temos o uso mais avançado do Python, que vamos dizer assim, que se o agente produzir um resultado e não for desse tipo aqui, o nó vai fazer com que seja validado o dado.

**[05:36]** Então, se o dado chegar inválido, vai lançar um erro e a gente nem faz nada. Então, nós temos total confiança que o NodeInput é o objeto desse tipo, nós conseguimos pegar todas as informações. Então, nós podemos pegar o NodeInput.Message, colocar aqui no TicketMessage, e no caso do status, lembrando que nós temos um erro, vai ser o TicketResolved se o status for sucesso. Caso contrário, acho que tem um Failed. Nós poderíamos colocar. Enfim, é que se tivesse falha, teria resposta. Nós poderíamos ter um outro processo que permitisse continuar nesse ticket, mas nós não estamos fazendo isso.

**[06:21]** Ou de um erro também poderia desencadear alguma coisa. Nós poderíamos muito bem fazer um se o status é igual a erro. Aí a gente poderia fazer alguma coisa. Poderia fazer... Algum tratamento de erro aqui, enfim, só para que nós possamos lembrar disso. Então ele vai lá, atualiza o ticket e depois retorna a mensagem. Então agora, no TicketResolution, como que nós vamos encaixar esse nó? Aqui, essa tupla já está pronta, não temos mais nada para mexer.

**[07:07]** A continuidade do grafo se dá em uma outra tupla. Repetindo quem nós queremos manipular, que vai ser o agente de atendimento, passando o nó. Pronto. Então, veja que esse ponto liga com esse. Nós não temos aqui um design para fazer a setinha. Então, se eu quisesse fazer uma continuidade também para o RefuseTicketNode, declaramos mais uma vez o nó. E colocamos o que nós quisermos. Aí, se tiver o redirecionamento, vem o dicionário com as rotas. Então, aqui não importa, na verdade, a ordem, por isso que tem esse start, como nós já havíamos dito. Então, nós só temos isso aqui.

**[07:59]** E como eu havia falado também, como esse attendant é default, nós poderíamos até colocar isso aqui, dessa forma. Se o triage não fizer nada, na verdade não tomar nenhuma decisão, ele poderia ir para uma rota default. Então, nós poderíamos comentar aqui e comentar essa parte daqui. Mas não tem necessidade. Então, não colocando default route, ele vai aparecer que não tem default, mas obviamente tem default, porque de qualquer forma nós vamos ter alguma coisa acontecendo.

**[08:47]** Ou se é refuse ou se vai para o atendimento. Então, ótimo. Temos tudo isso aqui construído. Agora, vamos rodar todos os agentes, porque nós precisamos criar o ticket. Vou fazer aqui o decal word para a barra agents. Ok, nós conseguimos. Então, vamos até antes disso, na verdade, vamos puxar um novo nó, que aqui vai ser o finish. Então, agora, recepcionista. Como eu quero testar a questão do operador da conta, vou colocar o C -201.

**[09:45]** Então, quero criar um ticket para adicionar o fulano, o arroba -test.com, na minha conta. Ele vai lá no classifier. Pronto, então temos o ticket ID. Agora, selecionamos o resolution. Nós só temos que passar um state a partir da identificação do ticket ID. O restante do state vai ser adicionado pelo próprio nó de triagem. Então, aqui não temos mais nada para dizer, como diria a música.

**[10:31]** Vamos ver o que vai acontecer. Agora, olha só que legal todo o nosso grafo. Tem lá o noDefault. A execução não conseguiu ser concluída com sucesso e nós vamos falar exatamente da mesma questão quando nós fizemos o teste do Ticket Receptionist. E vai ser o mesmo problema aqui, mas vamos analisar o que foi feito. Então, o state foi gerado, roteamento para o atendente, o subagente foi executado com a sua devida tool Edge Team Member. Depois teve esse set model. Response associado aqui ao account operator, teve a resposta dele e aí vem de novo para o atendente e teve o problema.

**[11:25]** Nós já entendemos que todo agente que é adicionado aqui em ads, no nosso grafo, ele vai se transformar num single churn. Por padrão não fizemos nenhuma modificação, ele é chat, mas ele vai virar single churn. Então tem aquela situação que ele tem que reconstruir pegando do último evento qual foi o evento diferente, qual foi o evento anterior diferente da autoria dele. Qual foi o, fora os eventos, o evento que eu emiti, qual foi o último evento que é diferente da minha autoria. Então ele quebra daquela mesma forma. Então...

**[12:16]** a LLM não tem condição de saber que esse function call, que foi exatamente esse que aconteceu aqui, corresponde ao function response. Então, aqui nós temos uma restrição, quando nós estamos trabalhando com workflows, então veja que, num cenário que eu não rodasse com workflows, não teria problema nenhum estar com esse subagente adicionado. ele iria se comportar, nós até testamos isso. Mas quando ele está no workflow, ele vai se tornar esse single churn, e um single churn no momento não suporta subagents também.

**[13:05]** Não é bom que você coloque. Então, como que nós vamos solucionar essa questão? Lembra do que nós já fizemos, acho que tem algum exemplo aqui de agent tool? Nós já tínhamos falado, eu não lembro exatamente se a gente tinha feito... Algo desse tipo. Então, nós vamos deixar esse subagente de lado e declarar um agent tool passando o nosso subagente. Então, ele já está pedindo aqui para fazer o import.

**[14:00]** Na verdade, o import está totalmente errado. Não é exatamente isso. Ele vem aqui das tools, ele pode até colocar aqui em cima. Então a diferença agora é que ele sendo de fato, tendo essa execução da tool, ele é totalmente isolado, nós não vamos ter toda aquela visibilidade, o que não é um problema para o nosso caso. Então quando tiver essa situação, quando eu tenho uma agente que não vai ter nenhuma interatividade, ele vai executar diretamente, ele vai virar esse single churn. Não declare subagents, mas aí aqui eu chamo atenção sobre a construção do ADK e de outros frameworks, que pode ser que numa outra versão posterior isso tenha sido mudado, esse suporte tenha sido adicionado.

**[15:01]** Mas a questão também é que nós poderíamos mudar esse agente de atendimento para chat, mas aí ele poderia... Chamar o usuário, né? Chama o usuário para falar alguma coisa, o que nós não queremos. Então, eu poderia mudar para chat, eu não vou fazer isso, mas fazer isso nesse fluxo, eu tenho que deixar uma instrução nele para não chamar o usuário em hipótese nenhuma. Uma restrição, não chama o usuário. Execute diretamente, mas enfim. Então, fizemos essa mudança, agora vamos rodar novamente. Agora aqui o problema que eu não tenho, na verdade a gente tem o ticket, como não aconteceu nada, nós podemos rodar facilmente sem ter que criar um novo. Então, o ticket ID é igual ao ticket.

**[16:07]** Então, bora fazer o nosso novo teste. E aqui na verdade eu tenho que mudar, ele deu restrição no account operator, que nós vamos tirar aqui o single churn. Agora ele já está rodando como uma tool. Então, vamos rodar novamente. Então, ticket ID. Agora nós não vamos ver mais a execução da tool dentro do account operator.

**[17:02]** Pronto. Então, temos o atendente em todo esse fluxo. Ele vai colocar aqui como resolved. Na verdade, isso aqui é o account atendente. Eu tinha colocado exatamente isso no output. Ou ele desobedeceu o que eu coloquei. É bom que a gente coloque informações sobre o status, está vendo como ele desobedeceu, sucesso ou erro, mas ele colocou, não totalmente errado, mas verifiquei com a sua solicitação, após realizarmos a verificação do nosso sistema, constatamos que o usuário já está cadastrado como membro.

**[17:57]** Ah, já tinha adicionado por causa que... Então, esse resultado não está meio que errado, porque como a execução do MCP está ainda em memória, a gente teria que fazer aqui o reset dela, só para rodar novamente. Mas aqui está a nossa resolução final. Então, vamos fazer novamente um teste? Então, eu vou criar aqui com esse mesmo trecho, porque fica fácil. Ele vai registrar o ticket, vai na resolução.

**[18:57]** Passamos o ticket change. Pronto. Então, vamos lá. Ele considerou meio que um resolved, que é um meio termo entre o erro e o sucesso. Está vendo agora como que... Então, a gente dá margem para a interpretação. A gente tem a opção que nós conseguimos passar no agente, informando para a LLM qual é a temperatura do modelo. A gente pode colocar a temperatura totalmente zerada para o modelo... Não ficar fazendo essas invenções ou dar uma instrução também para ele não sair do que nós colocamos. Então, ele rodou todo o fluxo e agora nós temos aqui o que foi feito.

**[19:46]** Então, começou no start, foi na triagem, foi no atendente, aí vai para o account operator, que é uma tool agora, e foi para o end, na verdade foi para o finish ticket node. e foi para o engine. Então agora vai ficando mais claro como que é o comportamento desse grafo. A tendência é que o grafo vai ficando cada vez mais complexo, e ainda como eu tinha falado, nós conseguimos até reroutear para um nó anterior e fazer todo o processo novamente, enfim, nós temos toda a liberdade aqui e usando LLM no meio dessa história toda.

---

← [Criando agente de atendimento com MCP](../m05-workflows/fc10-m05-a06-criando-agente-de-atendimento-com-mcp.md) · [Reflexão sobre determinismo e não-determinismo](../m05-workflows/fc10-m05-a08-reflexao-sobre-determinismo-e-nao-determinismo.md) →
