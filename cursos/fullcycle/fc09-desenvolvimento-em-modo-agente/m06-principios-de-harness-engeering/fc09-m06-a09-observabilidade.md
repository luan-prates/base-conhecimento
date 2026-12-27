---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Princípios de Harness Engeering"
aula: 9
titulo: "Observabilidade"
duracao: "02:57"
status: transcrita
conteudo_id: 17893
video_id: "20013662-8a64-49a5-92a0-7da90a430152"
temas: []
---

# Observabilidade

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Princípios de Harness Engeering](fc09-m06-principios-de-harness-engeering.md)

← [Verificação funcional](../m06-principios-de-harness-engeering/fc09-m06-a08-verificacao-funcional.md) · [Gestão de degradação](../m06-principios-de-harness-engeering/fc09-m06-a10-gestao-de-degradacao.md) →

## Resumo da plataforma

### Observabilidade como entrada do harness
Observabilidade reúne sinais operacionais como logs, métricas e traces para tornar o comportamento do sistema inspecionável. Em sistemas com agentes, isso deixa de ser apenas uma preocupação de produção e passa a ser insumo de avaliação durante o desenvolvimento. O harness precisa expor esses dados ao agente para que ele consiga verificar se a aplicação realmente funciona sob os critérios exigidos. Sem essa visibilidade, a validação fica restrita ao comportamento funcional aparente.

### Requisitos não funcionais precisam ser verificáveis
Retomando a ideia de avaliação já estabelecida, requisitos não funcionais também precisam entrar no ciclo de verificação do agente. Latência, comportamento sob carga e conformidade com limites operacionais não podem ser inferidos apenas pelo sucesso de testes locais. Se esses critérios importam para o sistema, o ambiente deve produzir evidências observáveis que permitam ao agente confirmar ou reprovar o resultado. Isso transforma qualidade operacional em dado consumível, e não em julgamento tardio.

### Teste de carga como fonte de evidência
Em uma aplicação crítica, rodar um teste de carga sem tornar seus resultados acessíveis ao agente desperdiça informação valiosa. O fluxo correto é executar o teste, registrar os sinais gerados e permitir que o agente consulte logs e métricas para verificar se o sistema permaneceu dentro dos parâmetros esperados. Essa integração permite detectar casos em que a aplicação funciona em ambiente local, mas degrada quando submetida a concorrência elevada. O problema não é o código “rodar”, e sim sustentar o comportamento exigido.

### Tracing distribuído e OpenTelemetry
Quando o sistema usa OpenTelemetry, o agente pode inspecionar traces para verificar o percurso de uma transação por diferentes partes da aplicação. Os spans embutidos no código mostram onde a operação passou e ajudam a confirmar se a instrumentação esperada está presente. Isso é útil tanto para diagnosticar gargalos quanto para validar se o comportamento observado corresponde ao desenho operacional pretendido. Aquele fluxo antes tratado apenas como execução agora também vira evidência rastreável.

### Stack de observabilidade acessível ao agente
A escolha da ferramenta é secundária diante do requisito principal: o agente precisa acessar os dados de observabilidade. Isso pode ser feito com uma Elastic Stack disponível no ambiente, com componentes subidos em Docker, ou por integrações diretas com OpenTelemetry. O importante é que métricas, logs e traces estejam coletados e consultáveis durante a execução do harness. Observabilidade desconectada do processo automatizado não ajuda o agente a decidir.

### Observabilidade como parte do processo de desenvolvimento
Desenvolver com agentes não elimina restrições clássicas de engenharia de software; apenas aumenta a necessidade de torná-las explícitas no ambiente. Um sistema pode funcionar na máquina do desenvolvedor e ainda falhar quando 100 mil usuários acessam simultaneamente. Por isso, observabilidade precisa ser embutida no processo e no harness customizado, para que o agente seja avaliado também pela capacidade de atender requisitos de qualidade em condições realistas. Ignorar isso produz uma automação funcionalmente correta, mas operacionalmente ingênua.

## Transcrição

**[00:01]** Pessoal, ainda em relação à avaliação, a gente tem parte de observabilidade. O que acontece é o seguinte, a observabilidade é um dos pilares muito grandes quando você está desenvolvendo principalmente sistema de grande porte. Você tem que saber logs, métricas, tracing, você tem que saber se a sua aplicação está passando em requisitos de carga de teste, você tem que garantir... Se o comportamento, a latência das coisas que estão acontecendo, das chamadas, elas estão dentro dos parâmetros. Você tem que conseguir ter essas informações. Então, quando você está pensando em Harness Engineering, você também deve, principalmente, sempre depende do contexto, ter as stacks de observabilidade plugadas na sua aplicação e fazendo com que o agente consiga acessar esses dados para ele verificar.

**[00:57]** Se realmente as coisas estão funcionando. Então, se eu tenho uma aplicação crítica, que eu preciso rodar um teste de carga, o que eu posso fazer? Eu posso rodar o teste de carga, esses logs vão ficar disponíveis para o agente e o agente vai conseguir verificar. Ah, eu preciso verificar se eu, por exemplo, estou usando o OpenTelemetry e, de repente, na hora que ele vai passar por uma determinada transação dentro do sistema... para ver se essas transações estão passando por cada parte da stack de tracing, ou pelas partes, pelos spans que a gente acaba colocando ali, embutido no nosso código. Então, o ponto importante aqui é, se você depende de ferramentas de observabilidade, se você tem requisitos não funcionais, que eles precisam ser tratados, Essas informações precisam estar disponíveis para os agentes. Então, novamente, é mais uma coisa que você pode ou eventualmente deve plugar.

**[01:55]** Sei lá, você pode pegar uma Elastic Stack da vida, deixar disponível, subir com o Docker. E nesse momento, você deixa esses caras rodando. Seu agente tem acesso às métricas, os logs, eles conseguem acessar os tracings. Ou você faz integrações com OpenTelemetry. Não interessa. O ponto é que observabilidade é algo que muitas vezes já está sendo esquecida. Na hora de desenvolver com agentes, porque não adianta o agente desenvolver seu código e no final, quando você for colocar o código no ar, ele não atende aos requisitos de qualidade e às restrições que você tem por conta de latência, por conta de um monte de coisa, simplesmente porque a sua máquina funciona, mas quando tem 100 mil pessoas acessando aquilo simultaneamente, as coisas não vão funcionar.

**[02:41]** Então, a gente não pode pensar e ser ingênuo que essas coisas deixaram de existir. Muito pelo contrário, elas têm que ser embutidas dentro do seu processo de desenvolvimento e, obviamente, nesse caso, dentro do Harness que você está customizando.

---

← [Verificação funcional](../m06-principios-de-harness-engeering/fc09-m06-a08-verificacao-funcional.md) · [Gestão de degradação](../m06-principios-de-harness-engeering/fc09-m06-a10-gestao-de-degradacao.md) →
