---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura do projeto prático - Codeflix"
modulo: "Visão geral"
aula: 7
titulo: "Mensageria"
duracao: "04:08"
status: transcrita
conteudo_id: 7611
video_id: "09fe750b-f824-4103-a1d0-bf2f85ef072d"
temas: []
---

# Mensageria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura do projeto prático - Codeflix](../f329-arquitetura-do-projeto-pratico-codeflix.md) › [Visão geral](f329-m01-visao-geral.md)

← [Consistência eventual](../m01-visao-geral/f329-m01-a06-consistencia-eventual.md) · [Resiliência e self healing](../m01-visao-geral/f329-m01-a08-resiliencia-e-self-healing.md) →

## Transcrição

**[00:00]** E como a gente já estava falando em duplicação de dados, comunicação de dados e tudo mais, vamos falar aqui um pouquinho mais sobre mensageria. E logo ali na direita você já consegue ver o logo ali do RabbitMQ, legal? Então vamos entender um pouquinho melhor como é que essa parada funciona. Seguinte, como parte da comunicação entre os microserviços é assíncrona, um sistema de mensageria nesse caso vai ser necessário. E o que o sistema de mensageria faz? Ele mostra mudanças de status, dados que estão circulando entre os nossos microserviços, legal? E nesse nosso caso a gente está utilizando, a gente escolheu o RabbitMQ.

**[00:48]** O RabbitMQ é uma ferramenta extremamente consolidada no mercado, extremamente rápida, extremamente robusta, de fácil manutenção ali de forma geral. Tem diversos recursos, inclusive numa versão dele, a 3.9, ele tem suporte a stream de dados também. Então o RabbitMQ é uma solução sólida e que nesse caso ele mais do que nos atende ali para a gente fazer as nossas comunicações via filas, legal? Um outro ponto importante que você deve estar se perguntando é, por que então eu não posso usar o Apache Kafka ou o Amazon SQS da vida e eu escolhi o RabbitMQ? Outro ponto, para fins didáticos a gente resolveu colocar o RabbitMQ porque ele é uma solução bem padrão do mercado, a gente queria que você tivesse uma experiência com o RabbitMQ, legal?

**[01:40]** Um outro ponto aqui que eu quero que esteja muito claro aqui para você é o seguinte, o Apache Kafka também resolveria esse tipo de problema, porém o Apache Kafka ele não é uma ferramenta apenas de mensageria, o Apache Kafka ele vai muito além disso, ele tem todo um ecossistema em volta e às vezes, principalmente para esse tipo de caso, seria matar uma formiga com uma bazuca. Por outro lado, como eu falei para você antes, a gente achou um local para encaixar o Apache Kafka exatamente para trabalhar com ingestão e integração de dados trabalhando com recurso do Kafka Connect aí nesse nosso caso, legal?

**[02:25]** A gente está fazendo isso principalmente para fins didáticos, normalmente você vai utilizar um Kafka Connect da vida quando você tiver muita volumetria mesmo, que não é o nosso caso, mas eu acho que vai ser uma experiência bem bacana aí para você, legal? De uma forma ou de outra, nesse projeto você vai ter a oportunidade de trabalhar tanto com o RabbitMQ para as filas, para as comunicações assíncronas, quanto com o Kafka Connect para replicar os dados que estão na administração do nosso catálogo para o nosso catálogo de vídeos onde o nosso usuário vai navegar, legal? Um outro ponto também interessante de a gente poder trabalhar com o RabbitMQ aí nesse nosso caso, é que a gente evita ao máximo o lock-in nos cloud providers, por exemplo, se eu trabalho com um SQS da vida, um Amazon, eu vou estar mais ali preso com um lock-in maior nessa ferramenta desse meu cloud provider, legal?

**[03:20]** E novamente, galera, não existe uma única ferramenta que faz tudo isso, não existe uma única ferramenta que é a salvadora da pátria, depende muito, depende de quanto você está disposto a gastar, depende da sua volumetria, depende de diversos fatores. Então a gente tomou essas decisões porque a gente acredita que tanto o RabbitMQ quanto o Kafka vai ser uma ótima experiência para você trabalhar e eu quero deixar cada vez mais claro a diferença entre Kafka e RabbitMQ. Para isso sempre a consulta e esses módulos que vão te ajudar bastante. Maravilha então? Então esses são aí os nossos principais pontos que a gente queria falar sobre mensageria de forma geral.

**[04:05]** Bacana? Então é isso aí.

---

← [Consistência eventual](../m01-visao-geral/f329-m01-a06-consistencia-eventual.md) · [Resiliência e self healing](../m01-visao-geral/f329-m01-a08-resiliencia-e-self-healing.md) →
