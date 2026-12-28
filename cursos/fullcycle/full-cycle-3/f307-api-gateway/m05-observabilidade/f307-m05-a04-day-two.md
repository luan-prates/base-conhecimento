---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Observabilidade"
aula: 4
titulo: "Day two"
duracao: "06:24"
status: transcrita
conteudo_id: 8402
video_id: "845dd184-009f-499f-bb26-061e47607331"
temas: []
---

# Day two

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Observabilidade](f307-m05-observabilidade.md)

← [Tracing](../m05-observabilidade/f307-m05-a03-tracing.md)

## Transcrição

**[00:00]** Bom pessoal, a gente viu aí como escolher o API Gator e tudo mais, agora a gente vai falar um pouco do dia 2. O dia 2, esse jargão, quando a gente fala em software, na verdade se diz como que você vai operar, como você vai manter e evoluir o determinado elemento que você colocou na sua infraestrutura, no nosso caso, como o API Gator. Então, como que a gente vai fazer para evoluir a plataforma e fazer com que a gente consiga ter mais sucesso na adoção e utilização do Kong API Gator. Então, o primeiro passo que eu acho que é importante no dia 2 é você tentar atingir esses 3 elementos aqui, monitoramento, login, tracing, nessa ordem.

**[00:47]** Isso não significa que você vai fazer tudo isso de uma vez, você pode fazer em etapas, mas é importante que você tenha uma boa estratégia de monitoramento para ver como está a utilização da plataforma, o número de repacks atendidos pelas plataformas, qual API está sendo mais utilizada, ter indicadores de API também é importante. Lembrando, isso vai justificar o investimento que você fez na plataforma, você precisa desses números que facilitam você conseguir mais budget para continuar evoluindo na plataforma. Então, monitoramento é um cara bastante importante para que você entenda o comportamento da ferramenta e consiga, ali, entender o engajamento dos desenvolvedores com sua API. Então, monitoramento é um elemento principal e você pode começar por ele, usando Prometheus.

**[01:36]** A outra parte do dia 2 é aplicar logs. O Congue produz logs que ajudam você a identificar alguns comportamentos na utilização da sua API. Então, quais headers estão vindo, qual é o user agent que está mais chamando a minha API. Então, aplicar uma estratégia de log distribuído, coletando logs dos Congues e analisando depois, via uma plataforma de visualização, vai te ajudar muito a entender o comportamento do seu API Gateway e das suas APIs. Lembrando que entender o comportamento da API é essencial para o sucesso dela, para que você melhore ela, para que você adeque ela ao que o desenvolvedor precisa, ao que os clientes precisam.

**[02:24]** Então, o log pode te ajudar muito com isso. Outra parada importante para você entender o seu ecossistema de serviços é usar tracing distribuído, aplicar tracing distribuído. Como a gente viu, o Congue suporta isso. Como ele é um endpoint, ele pode começar a propagar os traces. Então, é bem importante que você aplique isso. De novo, você pode fazer isso de maneira gradativa. Não significa que no dia 2 você vai colocar tudo isso. Mas você tem que pensar e evoluir para você entender o seu ecossistema do Congue. Outra parte legal para você começar a aplicar e evoluir sua arquitetura é usar o Congue API Gateway para a aplicação do Strangler Application. Como a gente falou, você tem aqui um consumidor que acessava seu monolito.

**[03:12]** Você pode fazer com que o consumidor acesse seus APIs no API Gateway do monolito e você comece a desviar. Uma das características de um API Gateway é fazer roteamento. Você comece a rotear as chamadas de algumas APIs que você escolheu para a nova arquitetura de microserviços que você está implementando. Então, o API Gateway se torna um ponto de manobra no seu ecossistema e você consegue ir decomissionando o monolito para a nova arquitetura de microserviços. Em geral, isso não significa que microserviços são uma evolução do monolito, mas significa que você pode utilizar o API Gateway, se você escolher para uma arquitetura de microserviços, para fazer roteamento e ir tirando funcionalidades do monolito até acabar com ele.

**[04:09]** Então, é bem legal usar o API Gateway para isso porque, de novo, você vai ter métrica, você vai conseguir entender o comportamento dessa manobra, desse estrangulamento da aplicação que você está fazendo. O API Gateway vai te dar essas métricas e vai ser bem mais confortável você fazer essa modernização da sua arquitetura utilizando o API Gateway. Outra parte importante no dia 2 é automatizar tudo o que você puder. Desde a instalação do Kong, até o pipeline de construir o monitoramento, até o pipeline de deploymento de APIs. Então, sempre que você puder, automatize isso. Forneça uma plataforma para que os usuários consigam fazer o deploymento das APIs de maneira organizada, estruturada e padronizada.

**[04:56]** Então, sempre que você puder e tiver uma chance de automatizar, faça isso para que facilite um pouco a adoção da plataforma do API Gateway e seja uma solução para o usuário e não um problema para o usuário. Então, eu acho que esses três pontos, monitoramento e observabilidade em geral, modernização da arquitetura e automatização fazem parte do dia 2 do Kong API Gateway. Então, vamos ter esse mindset de tentar automatizar, de metrificar tudo que possível e entregar modernizações da arquitetura. Então, é isso que a gente tinha para falar nesse modo do Kong API Gateway. A gente navegou por muitas configurações, por como configurar cada plugin, por como escolher o API Gateway e, por fim, algumas preocupações que você tem que ter depois que você colocou esse produto.

**[05:57]** Então, a gente finaliza esse modo. O próximo módulo, a gente vai falar de Kong API Gateway também, mas especificamente ligado à utilização do Kubernetes. Então, a gente vai ver como usar o ConfigMaps para fazer o deployment, como usar o Kubernetes para provisionar suas APIs. Então, vai ser um módulo bem legal e a gente vai poder entender um pouco desse sistema Kong mais Kubernetes. Então, muito obrigado pessoal e até lá.

---

← [Tracing](../m05-observabilidade/f307-m05-a03-tracing.md)
