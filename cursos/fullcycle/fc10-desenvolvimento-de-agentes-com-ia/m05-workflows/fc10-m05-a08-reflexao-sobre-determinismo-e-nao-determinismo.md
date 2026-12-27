---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Workflows"
aula: 8
titulo: "Reflexão sobre determinismo e não-determinismo"
duracao: "05:05"
status: transcrita
conteudo_id: 18572
video_id: "550ca39a-7b2e-4e36-b827-fbfebdba1d6d"
temas: []
---

# Reflexão sobre determinismo e não-determinismo

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Workflows](fc10-m05-workflows.md)

← [Agentool e integração ao atendimento ao grafo](../m05-workflows/fc10-m05-a07-agentool-e-integracao-ao-atendimento-ao-grafo.md) · [Agente investigador de estorno](../m05-workflows/fc10-m05-a09-agente-investigador-de-estorno.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos começar a trabalhar com a ideia de um estorno que vai ser feito através da abertura do ticket. Nós já estamos entendendo a dinâmica de trabalhar com workflow, que é justamente alinhar o que pode ser determinístico versus o que não deveria ser determinístico. Então, mix, nós devemos colher esse paradigma. Só determinístico, nem só não determinístico. Nós estamos trabalhando com agente de IA. E quando nós estamos falando de estorno, estamos falando de valores, avaliar se realmente o estorno deve ser feito. Isso aqui dá muito trabalho para a empresa.

**[00:48]** Então nós vamos automatizar esse processo. Só que nós podemos dividir em duas partes. Podemos criar um agente de investigação do estorno. Ele não vai fazer nada, a não ser nos dar um veredito. Então, é estorno ou ficou meio incerto. Se foi o estorno, nós podemos criar um function code, como o nó, para executar esse estorno. de maneira determinística.

**[01:35]** Então, veja que interessante. Enquanto eu tenho uso das propriedades de um agente para nos dar um panorama, se o estorno deve ser feito ou não, eu processo esse estorno sem dar brechas para o acaso. Nós poderíamos criar um agente que faz tudo, tem lá as tools, mas a gente está lidando com valores. Ainda mais aqui, nós ganhamos muito com isso. porque o nosso agente fica mais seguro, ele não vai fazer nenhuma operação desse tipo, e nós temos mais controle sobre o estorno que vai ser feito. Então a nossa ideia é criar este agente, ele vai ser o investigador do estorno.

**[02:31]** Então da triagem, quando verificarmos que é estorno, vem para cá. Então depois que esse agente executar, vamos ter o veredito. E do veredito, vamos ter a triagem do estorno. É estorno ou inseto. Então, essa triagem ainda, ela vai pegar e mandar para um outro function code, em que nós fazemos um estorno automático, baseado num valor, ou caso contrário, um humano pode fazer essa avaliação. Podemos ter um agente ainda para poder analisar a situação com mais calma, seria um segundo nível. Então, veja que interessante esse tipo de workflow.

**[03:32]** Nós não transferimos toda a responsabilidade para o agente. Nós usamos para investigar e fizemos, vamos fazer o estorno de forma determinística. A ideia é justamente essa. Então nós temos que ter consciência dessa dobradinha, de fazer o uso do agente. Do function code logo em seguida, faz uma triagem. Eu poderia fazer o estorno logo em seguida, mas É justamente diluir essas responsabilidades que faz com que o nó fique mais conciso, Fique mais enxuto, mais fácil de testar.

**[04:21]** Eu tenho a triagem, aí eu tenho outro nó para cuidar desse estorno automático. Outras coisas para chamar um humano no meio do processo. Vai ser assim que nós vamos trabalhar. Então, eu queria trazer essa ideia justamente para que A gente pense de uma forma diferente, Porque nós estamos acostumados a trabalhar de forma determinística, Nós podemos sempre pensar em fazer alguma coisa e Logo em seguida já matar com o resultado obtido, Eu já faço o que tenho que fazer. Nós podemos ramificar isso. Diluir, fazer as etapas de forma mais granular.

---

← [Agentool e integração ao atendimento ao grafo](../m05-workflows/fc10-m05-a07-agentool-e-integracao-ao-atendimento-ao-grafo.md) · [Agente investigador de estorno](../m05-workflows/fc10-m05-a09-agente-investigador-de-estorno.md) →
