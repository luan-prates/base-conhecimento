---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Gestão e versionamento de prompt"
aula: 13
titulo: "Entendendo Langsmith"
duracao: "02:55"
status: transcrita
conteudo_id: 16727
video_id: "b7a4ff8d-6c97-458e-915b-aeb77a2536be"
temas: []
---

# Entendendo Langsmith

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Gestão e versionamento de prompt](fc06-m06-gestao-e-versionamento-de-prompt.md)

← [Langsmith Prompt Hub](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a12-langsmith-prompt-hub.md) · [Criando prompt via interface](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a14-criando-prompt-via-interface.md) →

## Resumo da plataforma

### LangSmith dentro do ecossistema LangChain
LangSmith não deve ser visto apenas como um repositório de prompts. Dentro do ecossistema da LangChain, ele ocupa a camada operacional de acompanhamento da aplicação, enquanto LangChain e LangGraph ficam mais ligados à construção do fluxo e da lógica de execução. Essa distinção importa porque desenvolver uma aplicação com IA não termina quando o prompt ou o agente funciona localmente; depois disso, ainda é preciso inspecionar execução, custo, falhas e qualidade. O Prompt Hub, já visto antes, é apenas uma das capacidades que aparecem dentro dessa plataforma mais ampla.

### Relação entre LangChain, LangGraph e LangSmith
LangChain e LangGraph atuam como frameworks para construir aplicações com IA, incluindo agentes e fluxos mais estruturados. Quando o sistema cresce, surge a necessidade de enxergar o que está acontecendo durante a execução real, e é aí que LangSmith entra como suporte de observabilidade e análise operacional. Se o agente foi modelado em grafos com LangGraph, essa necessidade fica ainda mais forte, porque o fluxo passa a ter múltiplos passos, estados e decisões. O valor do LangSmith está em tornar esse comportamento visível e inspecionável.

### Observabilidade em aplicações com IA
Observabilidade é a capacidade de entender o comportamento interno de uma aplicação a partir dos sinais que ela produz em execução. Em sistemas com LLMs, isso inclui acompanhar chamadas, entradas, saídas, custo, falhas, tempo de resposta e outros dados que ajudam a explicar por que o sistema se comportou de determinada forma. Sem essa camada, o time enxerga apenas o resultado final e perde contexto para diagnosticar erro, regressão ou desperdício. Em aplicações com IA, observar bem não é um extra: é parte da operação.

### Tracing e monitoramento
Tracing registra o caminho percorrido por uma execução, permitindo inspecionar chamadas e etapas do fluxo em vez de olhar apenas para a resposta final. Isso ajuda a debugar cadeias, agentes e integrações porque mostra onde uma decisão foi tomada, onde houve erro e quanto cada etapa consumiu. Monitoramento complementa esse rastreamento com visão contínua de comportamento, como volume de uso e gasto operacional. Juntos, tracing e monitoramento transformam a execução da aplicação em algo auditável.

### LangSmith como ferramenta operacional completa
Além de observabilidade, LangSmith reúne capacidades como debugging, testes, acompanhamento em equipe e evaluation, que já foi discutida anteriormente. O ponto novo aqui é entender que gestão de prompts aparece como uma função dentro de uma plataforma maior, e não como o produto inteiro. Retomando o cenário dos prompts de aplicação já integrados ao código, agora eles passam a viver em um ambiente que também mede execução, custo e qualidade. Isso muda a forma de operar o prompt: ele deixa de ser apenas um artefato versionado e passa a ser um componente monitorado.

### Adoção prática e contexto de mercado
LangSmith é uma ferramenta usada no mercado e tende a aparecer com frequência em ambientes que trabalham com LangGraph ou com aplicações de IA mais estruturadas. A existência de plano gratuito reduz a barreira de entrada para exploração inicial, mas o ponto principal não é comercial: é reconhecer que esse tipo de plataforma atende necessidades reais de desenvolvimento e produção. Quando uma equipe precisa debugar, monitorar e governar comportamento de agentes em operação, soluções desse tipo deixam de ser conveniência e passam a ser infraestrutura.

## Transcrição

**[00:01]** Bom pessoal, então o que eu quero falar rapidamente aqui pra você, porque daí a gente vai ver mais código de como que isso funciona, a gente vai falar rapidamente da Langsmith. Eu já tinha mostrado pra vocês o Hub, mas somente pra você entender como é que isso funciona, tá? Então, basicamente, se você for na LangChain, os caras têm diversos produtos, tá? Então, pelo menos até o momento dessa gravação, pode ser que tenha outros produtos, outras coisas que mudam, mas eles têm dois frameworks que são extremamente importantes, o LangChain e também o LangRef. Juntos, esses caras de forma complementares, permite com que você faça desenvolvimento de aplicações com IA, desenvolvimento de agentes e um monte de coisa. Mas, ao mesmo tempo, eles têm a LengSmith e a LengGraph Platform. LengGraph Platform é uma forma de você conseguir ter observabilidade e conseguir entender como você está construindo o seu agente de IA baseado em grafos, que é a forma de como o LengGraph funciona. Mas você vai perceber também que ele tem o LengSmith.

**[01:00]** E esse Langsmith é um cara muito interessante, porque ele permite com que você faça a observabilidade e a evaluação, você conseguir fazer a avaliação, vamos dizer assim, da sua aplicação. Onde eu consigo fazer isso, consigo fazer testes, consigo fazer isso no meu time, consigo debugar, consigo monitorar, consigo ver o quanto eu estou gastando, eu consigo ver muita coisa. Então, ele é realmente uma ótima ferramenta pra observabilidade. Você tem tracing das suas chamadas, você consegue gerenciar os seus prompts, você consegue fazer muita coisa. É uma ferramenta realmente bem completa e, obviamente, também nesse mundo, tudo tem seu preço. E eu não tô aqui pra vender Langsmith, mas tem plano gratuito, então...

**[01:51]** faça os seus testes, brinquem. É uma ferramenta de mercado em muitos locais onde você pode chegar a trabalhar. Provavelmente, eles podem também estar utilizando o Langsmith. Inclusive, para desenvolvimento ou em produção, mesmo para desenvolvimento, você vai precisar utilizar, vai ser recomendado você utilizar caso você trabalhe lá em Graph, que é um dos frameworks mais completos e, vamos dizer assim, fundamentados, mais estabelecidos nesse mundo de desenvolvimento com o IA, fechou? Então, essa que é a grande sacada aqui do Langsmith, e agora a gente vai entrar na plataforma, você vai ver que ele traz aqui bastante informação do que tem, do que não tem e tudo mais.

**[02:36]** Aqui é mais, vamos dizer, uma página de venda do que qualquer coisa, mas agora, já no nosso próximo vídeo, a gente já vai entrar na interface dela ali. E para você fazer, você vai dar um sign up para fazer o login. Você vai criar uma conta normal, como qualquer um, e depois você já vai entrar na interface que eu vou te mostrar a seguir.

---

← [Langsmith Prompt Hub](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a12-langsmith-prompt-hub.md) · [Criando prompt via interface](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a14-criando-prompt-via-interface.md) →
