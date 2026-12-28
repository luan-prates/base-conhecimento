---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Workflows"
aula: 3
titulo: "Primeiro exemplo com workflow"
duracao: "11:53"
status: transcrita
conteudo_id: 18567
video_id: "dfedbb40-3ac0-4027-937f-16f80bc87a4b"
temas: []
---

# Primeiro exemplo com workflow

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Workflows](fc10-m05-workflows.md)

← [O grafo do workflows](../m05-workflows/fc10-m05-a02-o-grafo-do-workflows.md) · [Criando nó function code para triage do ticket](../m05-workflows/fc10-m05-a04-criando-no-function-code-para-triage-do-ticket.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos criar o primeiro exemplo com workflows. Eu não quero já sair criando alguma coisa do Ticket Resolution, mas só o que nós vamos já fazer de primeiro exemplo já vai permitir que a gente entenda várias coisas ao em volta desse ecossistema do workflows. Mas vamos criar então a pasta do Ticket Resolution, porque já vai ficar criada. E dentro dela... o agent.py. Então, veja que mesmo trabalhando com workflows, nós queremos trabalhar com as boas práticas do ADK. Porque aí, na hora que eu rodar o ADK Run, o ADK Web, ele vai encontrar a pastinha com o agent.py.

**[00:48]** Então, a nossa ideia é criar também o root agent, só que ele vai ser igual ao workflow. Nós vamos importar esse workflow de google.adk import Workflow. Dentro dele nós vamos passar um nome e aí é aquela mesma história de definir o nome do agente, então TicketResolution, esse nome que vai aparecer lá no topo do DecalWeb, é como se fosse o nome do agente. Tem a descrição dele que é importante também fazer a definição. Aqui eu vou colocar descrição do agente. Eu não quero definir nada nesse momento, mas é bom que a gente já... Entenda isso. E a parte mais importante que é a parte dos edges, onde nós vamos definir os nós.

**[01:41]** Então declaramos o array do Python, que é a lista, e aí criamos várias tuplas, que vai ser a definição de cada nó. Aqui nós não vamos desenhar o grafo e colocar setinhas. Quando nós estamos falando de tupla, é importante explicar, principalmente se você não tem experiência com Python, ela também é um tipo de array, só que é um array imutável. Então, uma vez que você define a tupla, você não consegue pegar aquele objeto e adicionar um elemento, remover. Então, a tupla faz com que nós tenhamos uma estrutura mais eficiente para poder lidar, ela é mais rápida, utiliza menos memória, porque ela não tem que ficar alocando...

**[02:35]** se preocupando em alocar mais memória. Definiu a tupla, acabou. Então, por isso que nós podemos definir aqui, na verdade, o grafo conforme a gente quiser. A questão é que você defina certo. O start pode estar aqui, como pode estar aqui em cima. O ponto é que tem que ter o start para o ADK saber como que ele começa a montar esse grafo. Então, não precisa definir isso aqui de forma ordenada, mas é óbvio que nós vamos definir de forma ordenada. para que fique fácil o entendimento, fique legível. Até mesmo se a gente passa de forma desordenada, pode ser que a gente faça coisas erradas. Então, nós temos que importar o google.adk.workflow import start, totalmente em maiúsculo.

**[03:22]** Então, aqui vem o start. É o primeiro nó. O start é um base node. Na verdade, tudo é um base node, se a gente for olhar no final das contas. Então esse nó inicia, mas eu tenho que fazer alguma coisa. Então eu tenho que passar aqui uma tool, uma function code ou um agente. Como nós não criamos nada, vamos usar o próprio recepcionista para isso. Então eu vou colocar agents .ticketReceptionist .agent import rootAgent e aí eu vou colocar um alias, porque senão vai confundir com essa variável que aqui está. Então... Vamos passar lá para cá. Ok, está montado aqui o meu primeiro workflow, que na verdade é só a execução do próprio agente, não vai mudar nada a princípio.

**[04:20]** Nós vamos ter o agente sendo executado da mesmíssima forma. A questão é que na hora que nós vamos tendo o nosso gráfico, vai tendo as várias tuplas e nós vamos tendo aqui um monte de coisas. Isso aqui pode ficar gigante. Vamos executar este agente. Então, eu vou rodar a DKWebTicketResolution. Da mesma forma, ele vai subir o agente. Nós vamos tê -lo aqui. Então, TicketResolution, tudo bonitinho. Vamos colocar que nós queremos criar um ticket para informar erro de integração com GitHub. Mesma coisa, gente. Erro 500.

**[05:10]** Veja só, já apareceu aqui o diagrama e agora nós temos um grafo. Ele fez a primeira parte corretamente, mas deu um erro aqui no final. Então tem o start, iniciou, foi para o ticket receptionist e teve o final que foi com um erro. Não tivemos nem a execução do registrar ticket. Então o princípio se comporta da mesma forma. Por que aconteceu esse erro aqui? Ele falou que no function call foi encontrada para function response id. Ele está dando esse id aqui.

**[06:04]** Vamos voltar para o VS Code. Eu vou copiar esse trecho e substituir por esse id para correlacionar com o que a gente tem. Nós tivemos quatro eventos acontecendo. O primeiro evento que eu quero criar um ticket, o segundo. Aqui nós estamos considerando que isso aqui foi enviado para a LLM, aí a LLM pediu para fazer um function call para o ticket classifier, lembrando que o nosso subagente é um single turn, então é como se fosse uma tool. Então é ticket classifier passando parâmetro, devolve a resposta. Então isso aqui é um function call que a LLM considera e depois temos o function response.

**[06:57]** Então, quando isso acontece, o ticket classifier devolve o JSON, Então há o function response sendo enviado lá para a LLM. E a LLM precisa que tenha um ID relacionado, é uma identificação para aquela função que está acontecendo, porque depois, quando nós mandamos tudo, lembrando que a LLM é stateless, ela não guarda nada, nós precisamos sempre enviar as coisas para ela. Porque quando nós enviamos o function response desse ID, nós falamos que há esse function call. Então, ela relaciona o function call com o response. Toda function response precisa ter uma function call.

**[07:45]** Mas isso, na verdade, não aconteceu. O que ele está dizendo aqui é que, olha, para essa function response, eu não tenho function call. Isso acontece exatamente por conta do comportamento padrão do workflow. O nosso agente é um modo chat. Só que quando nós o declaramos sem definir o modo chat, o workflow muda ele para single churn. E aqui que é o segredo do erro. Não foi nada de errado que nós fizemos. Então, assim como o ticket classifica single churn, também ele se transforma dessa forma. E quando é um single churn, é adicionado um include, Contents igual a None.

**[08:37]** Justamente para que não signifique que esse include content não significa que não vai trabalhar com nenhum conteúdo. A ideia é que eu não adicione o histórico de conteúdos na hora de mandar para a LLM. Então aquele agente ali não vai pegar todo o histórico. Ele está se comportando apenas como uma ferramenta. Então a ideia no single churn é que ele pegue... O último, na verdade, o primeiro evento, ele verifica de trás para frente, do último para o primeiro. Vai pegar o primeiro evento cuja autoria da resposta não é dele. Então, pense que o receptionist vai enviar esse function response aqui.

**[09:26]** Então, ele vai olhar para o evento 3. Ah, tem ali a resposta do ticket classifier. Ah, o autor é outro agente, então... ele não vai pegar mais nenhum outro conteúdo, justamente para poder fechar esse escopo mais simplificado. Então, enviando apenas essas duas coisas, ele não envia o function call. Ele deveria, na verdade, enviar tudo, né? Nesse caso. Então, como ele não envia um function call, a LLM dá aquele aviso. Então, mudando o nosso agente para chat, fazendo justamente isso aqui, vai mudar tudo.

**[10:14]** Então, nós vamos ter o mesmo comportamento que tínhamos antes. Então, é importante entender essas nuances, porque veja, não é tão simples. Temos meio que uma cilada por trás. Nós vamos ver que agora ele vai conseguir fazer a criação. Então, registrar ticket e pronto. Então, o nosso grafo foi executado desde Aqui de cima. Temos o start e o end. Então, ticket Receptionist. Obviamente o single channel vai aparecer, mas ele executou, aí vem registrar ticket, aí teve o envio, a setinha, voltou, e agora a resposta final.

**[11:01]** O workflow faz isso porque ele entende que a princípio nós estamos enviando uma mensagem e essa mensagem vai já ser processada direto por esse pipeline. Ela vai navegando até terminar. Obviamente nós podemos ter o workflow que o chat precisa do controle, né? Desse controle, inclusive até para fazer perguntas e etc. Porque se ela é um single churn, ele não vai poder interagir com o usuário. Mas enfim, então temos aqui o nosso primeiro exemplo, já aprendemos mais coisas sobre o modo single churn e também detalhes específicos sobre o workflow.

---

← [O grafo do workflows](../m05-workflows/fc10-m05-a02-o-grafo-do-workflows.md) · [Criando nó function code para triage do ticket](../m05-workflows/fc10-m05-a04-criando-no-function-code-para-triage-do-ticket.md) →
