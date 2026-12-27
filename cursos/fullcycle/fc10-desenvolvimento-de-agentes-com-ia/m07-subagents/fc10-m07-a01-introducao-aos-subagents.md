---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Subagents"
aula: 1
titulo: "Introdução aos Subagents"
duracao: "11:00"
status: transcrita
conteudo_id: 18256
video_id: "3bc2c398-3725-44d4-bbe1-a37fa3080e6d"
temas: []
---

# Introdução aos Subagents

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Subagents](fc10-m07-subagents.md)

← [Conclusão](../m06-final/fc10-m06-a03-conclusao.md) · [Primeiro Exemplo de Subagents](../m07-subagents/fc10-m07-a02-primeiro-exemplo-de-subagents.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos iniciar um novo capítulo dedicado aos subagentes. Nós vamos falar de forma introdutória o que é esse conceito, que eu imagino que você já tenha ouvido falar, e não só ouvido falar, mas visto em alguma dessas ferramentas de codificação. Em algum momento, em alguma sessão, você viu que ele estava delegando alguma coisa a um subagente. Então, é um agente que está rodando ali no contexto... na sessão que está aberta, mas não é o agente coordenador ou principal. Então, para lidar com esses subagentes, nós precisamos, obviamente, entender os fundamentos e, nisso, o ADK vai ter a sua forma de lidar com subagentes. Outros frameworks vão ter as formas deles de lidar com subagentes, mas nós precisamos saber quando usar ou não usar. E, obviamente, fundamentos que vão ser únicos, independentes do framework que você está utilizando.

**[01:02]** Vamos pegar esse quadro laranja como exemplo de um subagente, ou melhor, de um agente. Subagente ainda nós não chegamos nesse ponto. Assim como um software vai crescendo e vai se tornando complexo, um agente também tende a fazer isso. Isso significa que ele vai ter mais system prompt, mais tools, mais uma série de outras ferramentas. Tudo isso vai fazendo com que seja difícil testar esse agente, gerenciá-lo, fazer avaliação, nós podemos avaliar gasto de tokens, latência, qualidade de resposta, enfim, várias outras coisas.

**[01:58]** Então, nós podemos dividir esse agente ou extrair determinados pedaços, para que um outro agente desempenhe esse papel. Até mesmo porque, quanto maior a complexidade de um agente, nós já sabemos sobre a janela de contexto, mais contexto nós vamos ter que lidar de uma vez só. Isso também acaba gerando problemas. Então, pensando que esse agente está fazendo um monte de coisas, ele está fazendo esse pedaço, esse pedaço e esse pedaço. Às vezes, nós queremos só testar esse pedaço final, mas, obviamente, no meu teste, todos esses anteriores vão ter influência.

**[02:55]** Às vezes, eu quero testar somente esse primeiro, os outros também vão ter influência. Então, essa quebra eu gosto muito de comparar quando nós estamos... quebrando um monolito em um sistema separado para que ele tenha mais independência, seja mais fácil testar, ou até mesmo quando temos uma classe que se tornou muito complicada de manter, nós vamos tender a quebrá-la também. Então, nesse caso, nós podemos trabalhar com os subagentes. Vamos pegar esse terceiro bloco e transformá-lo em um subagente. Então, nós temos um outro agente, ele está encaixado, no agente principal, e Nós podemos até chamá-lo de agente coordenador. Então ele está subordinado a esse agente. O que poderia ser aqui?

**[03:52]** Nós poderíamos criar um subagente de pesquisa, vai que numa situação eu tenho que fazer uma pesquisa, que vai procurar alguma coisa na web ou em outros lugares. Isso é que acontece muito nas nossas ferramentas de codificação. Porque você tem a tarefa principal que você pediu, que é planejar uma nova feature, explorar alguma coisa para criar um planejamento. Então, essa exploração não precisa fazer parte do contexto principal. Ela vai só para o subagente e ele só retorna um resultado já condensado para o agente coordenador. E aqui nós podemos pensar também num ganho que num cenário sem o subagente...

**[04:40]** Imagine que aqui eu preciso de um modelo com mais qualidade. Já nos outros pedaços, eu não preciso de um modelo de LLM com muita qualidade. Então, esse pedaço pauta todo o agente, porque eu vou sempre colocar um modelo com qualidade para atender aquele pedaço ali. Então, aqui e aqui que eu não preciso de qualidade, eu estou pagando mais tokens. Então, nós temos essa vantagem de poder... colocar um modelo mais específico que vai atender à necessidade do subagente. Fora a questão da janela de contexto. Então, nós economizamos a janela de contexto.

**[05:26]** Tudo que acontece aqui vai ser descartado quando ele processar. Ele vai retornar o resultado para o agente coordenador e ele pega somente o que é necessário. Ele não precisa ficar com todo o histórico da pesquisa. Então, nós temos reunido nisso vários benefícios, poder selecionar um modelo melhor, ter mais janela de contexto. Uma vez que temos também vários subagentes, vai que nós temos agora dois subagentes, e a execução puder ser paralela, nós ganhamos isso. Então, execução paralela, o que vai fazer com que o meu agente coordenador... consiga dar a resposta mais rápida antes que ele tivesse que executar todas as etapas, passo a passo, ele delega para os dois agentes ao mesmo tempo, os dois retornam a resposta para o coordenador e o coordenador continua fazendo a sua execução.

**[06:24]** E aí nós ganhamos em todos esses pontos de testabilidade, porque se eu tenho um agente só de pesquisa, eu posso rodar uma bateria de testes focados em várias questões da pesquisa que eu estou fazendo. Posso lançar a web e ver como ele se comporta de outras formas, lançar várias chamadas, ir avaliando o modelo, gasto de tokens, a janela de contexto. Eu tenho um ambiente muito mais fechado, muito mais conciso, muito mais específico. Então, a testabilidade, o gerenciamento e a avaliação são bem melhores. Eu consigo testar o subagente... de forma totalmente separada do agente coordenador.

**[07:09]** Obviamente, nós vamos querer testar o agente coordenador. Vamos querer testar a relação dele com os subagentes, mas essa granularidade acaba nos dando mais refinamento e qualidade no que nós queremos fazer. Temos também o benefício do reuso. Imaginando que eu tenho muitos agentes no meu projeto, muitos agentes coordenadores, e muitos deles precisam de pesquisa, por que não criar um subagente de pesquisa, não muito genérico, mas que vá atender a esse contexto? Ele pode ser reusado em todos os agentes que precisam de pesquisa, não preciso criar um novo. Como é um subagente que é fácil de testar, gerenciar, fazer avaliação, ele vai se encaixar muito bem em todos esses contextos.

**[07:59]** Então nós podemos criar vários subagentes. E fazer o reuso deles. Então, nós temos vários benefícios, mas, obviamente, nós estamos falando aqui de quando usar por conta dos benefícios e quando não usar. Nem tudo é perfeito. Imaginando que esse agente, que pode ter essas quatro etapas, por que eu criaria subagentes? Às vezes, ele pode estar conciso. Não precisa fazer essa separação, porque a separação, na verdade, ela pode trazer mais latência de processamento, se você não tem processamento paralelo, por exemplo. Adicionar subagentes vai adicionar mais carga de processamento.

**[08:45]** Pode até diminuir a qualidade, dependendo do que você fizer no subagente, com a troca de modelo ou outras configurações. Pode até ter mais gasto de token, e aqui não é o problema só de ter mais gasto, é o gasto de tokens versus... versus o que está sendo colhido de resultado. Então, às vezes, pode não se pagar, o gasto de token pode se tornar mais caro. Então, não vale a pena. Então, nesse caso, o que eu tenho a avaliar, a não ser que eu tenha um motivo já inicial de ver que esse subagente não deveria fazer todo esse contexto que está programado logo de cara, eu já vou fazer uma quebra, mas você pode criar o seu agente.

**[09:36]** Colocá-lo em produção e, à medida que você vai entendendo os resultados, vai vendo o que ele está fazendo, aí sim você pode avaliar o que poderia ser quebrado. Ou crie o seu agente e faça uma avaliação dele primeiro. Não tente já, você vai ser seduzido por ficar às vezes pegando dois trechos, duas linhas do seu system prompt e transformar isso num subagente. Não é assim. O subagente tem que se justificar. Nós vamos vendo os fundamentos e onde que ele vai se encaixando, vai ficando mais claro quando eu deveria criar esse subagente. Então, é isso que eu quero alertar.

**[10:24]** Não é só o ponto de quando usar, mas quando não usar também. Os mesmos princípios e fundamentos, aqueles fundamentos mais conservadores quando você está tomando decisões tecnológicas, cabem aqui também. Então, primeiro, crie o seu agente, faça alguns testes. Veja como ele se comporta. Depois, você sai criando os seus subagentes. Vai avaliando o que fazer. Então, a partir de agora, nós vamos mandar ver com a DK, vendo esses subagentes em funcionamento.

---

← [Conclusão](../m06-final/fc10-m06-a03-conclusao.md) · [Primeiro Exemplo de Subagents](../m07-subagents/fc10-m07-a02-primeiro-exemplo-de-subagents.md) →
