---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Encerramento"
aula: 3
titulo: "Agente SRE Operacional pt2"
duracao: "07:00"
status: transcrita
conteudo_id: 18551
video_id: "e45dc1dc-130e-4e03-92a6-fe0c63b36a02"
temas: []
---

# Agente SRE Operacional pt2

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Encerramento](fc15-m06-encerramento.md)

← [Agente SRE Operacional pt1](../m06-encerramento/fc15-m06-a02-agente-sre-operacional-pt1.md) · [Demo Prática pt1](../m06-encerramento/fc15-m06-a04-demo-pratica-pt1.md) →

## Transcrição

**[00:00]** Então aqui, uma estratégia de adoção gradual. Eu acho que é bacana a gente entender como que você pode adotar isso nos seus ambientes. Então, o ambiente progressivo aqui. Primeiro você vai fazer tudo em dev, deixar o agent agir livremente, fazer o reinício que precisar, fazer tudo certinho ali que precisar. Depois você vai subir para a stage e você vai agir. O agent vai agir com aprovação humana e em produção você pode colocar ele agindo também. Você também pode colocar, se você tiver confiança naquele agent e não for alguma coisa tão, como é que eu vou te explicar, tão danosa assim para o seu ambiente, para a sua empresa, você pode colocar o agent ali agindo com aprovação, porém inicialmente você pode colocar apenas como sugestão e depois ir evoluindo. Ok?

**[00:58]** Então, no segundo aqui, na parte 2 aqui, nós temos o Blast Rays pré-aprovado, que basicamente, se você falar assim, que você vai fazer um restart no ambiente de dev, ok. Fazer um scale no staging, talvez. Fazer um drop, database em produção, nunca. Você não pode fazer isso. Então, você coloca todo o script para ele, o que ele pode e o que ele não pode fazer. Tá bom? Então, aqui nesse lado a gente tem o QSuite mais observabilidade, que é o QSuite sempre disponível, ou seja, a observabilidade completa via LinkFuse e Audit Log estruturado. Com o QSuite você vai conseguir parar as ações do agent ali. Então, você quer que o agent não faça mais restart dentro do seu ambiente.

**[01:49]** Você pode usar o QSuite para isso. Tá legal? Então, basicamente, você vai falar com o agent assim. Não faça mais esses tipos de ações. Você ativa com Kill Switch. Ok? Governança do agent aqui. Então, tem nossas regras de governança que a gente criou à medida que a gente foi implementando. Então, nós vamos falar um pouco aqui do fluxo que a gente seguiu. Tá bom? Basicamente, as ações supervisionadas. Registrar pending action com Blast Rays. Ok? Aprove. Reject Action Human Decide via o chat OpenAI com linguagem natural. O LangFuse Audit Log, onde a gente consegue ver tudo o que aconteceu dentro daquele chat.

**[02:34]** A gente consegue ter tudo certinho. Tudo de ponta a ponta o que aconteceu. E o Kill Switch, que bloqueia ações automaticamente quando ativado. Então, se ele estiver ativado, ele vai bloquear qualquer tipo de ação que for ocorrer ali dentro. Então a gente implementou essa stack de governança para evitar problemas dentro da orquestração do nosso agent. Isso é interessante, você implementar a governança para evitar que aconteça uma catástrofe dentro do seu sistema e você pode ter algum problema no seu ambiente ou na sua empresa por causa disso. O problema que eu digo é até deixar um sistema, uma aplicação fora do ar.

**[03:21]** Então, alguns casos práticos aqui por indústria, tá? Então, a gente tem aqui Fintechs, que têm alta criticidade financeira e regulamentação rígida, que é feita pelo Banco Central e assim por diante. O que é interessante? O agent diagnostica apenas. Então, o agent vai apenas diagnosticar para você. Então, tome bem cuidado dentro de uma empresa financeira quando você for implementar esses tipos de agents, ok? Ação corretiva sempre com aprovação humana. Sempre coloque aprovação humana se você for fazer alguma ação dentro do seu ambiente. E audit logs imutáveis para compliance. Ou seja, você tem que garantir que os logs que você está gerando ali de aprovação, de restart das coisas, sejam bem estruturados e que sejam entregues de maneira estruturada, e rápida para auditoria e compliance. Ok?

**[04:24]** Health Tech, dados de paciente. Então, a gente tem vida e risco nesses tipos de indústria. Então, assistido com open code ali que você pode usar. Agents autônomos não em produção de paciente. Então, assim, se você tiver agents ali que podem arriscar a vida de alguém dentro de uma indústria do tipo, pode ser um problema. Então, tomem cuidado com essa parte também. Ok? Staging ok com supervisão, então, quando você for passar por um ambiente de staging para fazer seus testes ali para a produção sempre com supervisão e rollback instantâneo e obrigatório de qualquer problema, pode correr algum risco de vida para alguém, etc. Faça o rollback rapidamente, para evitar qualquer tipo de problema, tá?

**[05:11]** Infraestrutura crítica, então sistemas de energia, telecom sistemas desse tipo de tema, você não pode ter problemas com esses tipos de infraestrutura. Imagina se você faz algum agent autônomo que derruba a energia de sei lá quantas pessoas. Imagina que você faz algum agent autônomo que ele faz o processo todo completo lá, que você derruba a internet de muita gente. Então, isso pode ser um problema. Então, Blast Heroes muito limitado, deixa sempre bem fechadinho. QSuite é obrigatório. Você sempre tem que ter a opção de colocar um QSuite para ele não fazer coisas automáticas. E modo assistido é prioridade, tá bom? Então, sempre tente trabalhar no modo assistido. Então, alguns casos aí onde a gente pode aplicar Agents, mas com bastante cuidado onde a gente vai aplicar e como a gente vai aplicar, tá bom? E claro que eles vão ajudar bastante no dia a dia, eles vão automatizar bastante coisa, tirar bastante trabalhos manuais, mas sempre com governança e olhando onde você pode colocar ou não, ok?

**[06:17]** Então, a gente falou um pouco aqui só do aspecto de autonomia dos nossos agents. Igual eu falei, nosso módulo aqui vai ser mais prático. Então, a parte teórica aqui vai ser bem rápida. Falamos um pouco de governança e falamos um pouco de alguns casos práticos. Que a gente deve evitar tanta autonomia para um agente de AI fazer isso, fazer qualquer ação. E na próxima parte, vamos falar um pouco das demos que a gente vai trabalhar. Então a gente vai fazer quatro demos para mostrar como está funcionando o nosso ambiente. E é isso aí. Daqui a pouco eu volto com a próxima parte. E um abraço a todos.

---

← [Agente SRE Operacional pt1](../m06-encerramento/fc15-m06-a02-agente-sre-operacional-pt1.md) · [Demo Prática pt1](../m06-encerramento/fc15-m06-a04-demo-pratica-pt1.md) →
