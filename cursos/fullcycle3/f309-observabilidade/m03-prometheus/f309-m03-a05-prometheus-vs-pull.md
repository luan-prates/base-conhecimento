---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Prometheus"
aula: 5
titulo: "Prometheus vs pull"
duracao: "05:44"
status: transcrita
conteudo_id: 7155
video_id: "14d4e900-c655-4863-a5ec-b5e08503641b"
temas: []
---

# Prometheus vs pull

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Prometheus](f309-m03-prometheus.md)

← [Dinâmica de funcionamento](../m03-prometheus/f309-m03-a04-dinamica-de-funcionamento.md) · [Dinâmica dos exporters](../m03-prometheus/f309-m03-a06-dinamica-dos-exporters.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente falou da dinâmica de funcionamento ali entre pull e push, onde o Elastic Stack trabalha de uma forma e o Prometheus trabalha de outra. Então vamos entender um pouco melhor como é que funciona isso aí, dando um pequeno zoom em relação a essa dinâmica com o Prometheus. Maravilha? Então vamos lá. Seguinte, meu povo, vamos lá. No Prometheus eu tenho aí esse cara funcionando, eu tenho a minha aplicação. O Prometheus vai fazer o quê? Ele vai fazer um pull via HTTP. Então olha que loucura, galera, que loucura. Você já imaginou em algum momento que um serviço de monitoramento iria pegar métricas através de HTTP? Então é um pouco estranho a gente começar a pensar porque como que eu vou pegar métricas do MySQL via HTTP? Como que eu vou pegar métricas do sistema operacional via HTTP? E o mais interessante é que no Prometheus a gente configura ele, a gente cria os targets e a gente fala o seguinte, olha, acesse aquela aplicação a cada 15 segundos via HTTP.

**[01:27]** Então ele vai começar a pegar essa informação a cada 15 segundos, ele vai acessando e vai pegando esse tipo de informação. Wesley, mas como que ele pega essa informação? Como que é o tipo de informação? Como que ele parceia os dados? Então acho que essa é uma dúvida que todo mundo de forma genuína acaba tendo porque é um pouco estranho. Quando inclusive eu, Wesley, ouvi falar pela primeira vez do Prometheus e ouvi falar que ele fica pegando métricas via HTTP, eu juro pra vocês, eu torci o nariz e só segui em frente a estudar esse cara porque todo mundo estava falando nele.

**[02:13]** Eu segui o hype, galera, porque senão eu não teria ido atrás. Olha como que às vezes a gente tem preconceito em relação a algumas coisas. Então olha só que interessante. A nossa aplicação vai disponibilizar um endpoint chamado barra métric. Não precisa ser especificamente barra métric, mas normalmente acaba virando uma convenção do endpoint. Quando a gente coloca barra métric, a gente já meio que se liga que é um endpoint de consumo do Prometheus. E aí o que acontece, o que a gente faz? Basicamente nós temos que adaptar esse barra métric para um formato que o Prometheus entenda. Então a gente começa a perceber que não é qualquer métrica, não é de qualquer jeito que você vai disponibilizar. Você tem um formato que você vai disponibilizar e esse formato é mais ou menos dessa forma aqui. Olha só que muito louco, galera. E daí você fica pensando, poxa vida, será que vale todo o meu esforço de eu conseguir disponibilizar as minhas métricas nesse formato específico pro Prometheus começar a pegar essas informações?

**[03:36]** Essa também foi a minha segunda pergunta, depois que eu entendi que a gente tinha que ficar acessando via HTTP, o Prometheus acessa via HTTP, essa URL aí com barra métric no final. E daí eu comecei a perceber que as coisas não funcionam muito dessa forma. Por quê? Porque existe um mecanismo que você consegue pegar informações de MySQL, sistema operacional, NGINX, Oracle, Kubernetes e etc. E deixar isso prontinho, sem praticamente você ter que fazer muita coisa, para que o Prometheus comece a monitorar e pegar as informações nesse formato. Olha só que maneiro, né?

**[04:25]** Então, quando eu ouvi isso, eu fiquei um pouco mais tranquilo. Aí foi o meu outro grau de preocupação, poxa, e se eu quiser disponibilizar as informações de métricas da minha aplicação, métricas de negócio ou inclusive métricas de performance da minha aplicação, como que eu vou ficar me matando para trabalhar dessa forma? E aí é o outro lado, o Prometheus ele tem, vamos dizer, esse de casa ali, que dá tudo quanto é linguagem de programação, para que ele gere essa informação nesse formato. Então, dentro da sua própria aplicação, você consegue importar bibliotecas específicas do Prometheus e essa biblioteca específica do Prometheus vai conseguir gerar essas informações da forma como o Prometheus entende.

**[05:20]** Então, isso aí é um ponto extremamente importante e que se você não torcer o nariz, que nem eu torci no começo, já vai te ajudar bastante conforme você vai trabalhando. Maravilha? Então, no nosso próximo vídeo, a gente vai continuar falando um pouco mais sobre esse cara e entender um pouco mais o funcionamento dele. Vamos lá!

---

← [Dinâmica de funcionamento](../m03-prometheus/f309-m03-a04-dinamica-de-funcionamento.md) · [Dinâmica dos exporters](../m03-prometheus/f309-m03-a06-dinamica-dos-exporters.md) →
