---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Introdução a OpenTelemetry"
modulo: "Open Telemetry"
aula: 12
titulo: "Instrumentação manual vs automática"
duracao: "08:48"
status: transcrita
conteudo_id: 9816
video_id: "5a106d5b-b816-4575-b3a1-8dc40e180767"
temas: []
---

# Instrumentação manual vs automática

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Introdução a OpenTelemetry](../f310-introducao-a-opentelemetry.md) › [Open Telemetry](f310-m01-open-telemetry.md)

← [Tipos de Collector](../m01-open-telemetry/f310-m01-a11-tipos-de-collector.md) · [Visitando nosso código em Go](../m01-open-telemetry/f310-m01-a13-visitando-nosso-codigo-em-go.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai falar um pouquinho mais sobre instrumentação. O nome é bonito, mas o conceito é fácil. O que é instrumentação? É a maneira que você tem de conseguir lidar com o que está na sua aplicação, para que a partir desse comportamento você consiga gerar dados para enviar para um collector ou para mandar diretamente para o seu vendor. O grande ponto é que instrumentar, vamos dizer, totalmente um software, é necessariamente complexo. Por quê? Porque o seu software está consumindo memória, está consumindo I.O., o seu software tem um tempo de startup, esse software tem um tempo que ele vai mandar mensagens pela rede, esse software vai ter funções que são mais lentas, mais devagar, esse seu software vai falar com um banco de dados, então a instrumentação pode envolver tudo isso.

**[00:57]** Legal? Agora, já deve dar para você imaginar que instrumentar tudo isso de forma manual eventualmente dê trabalho. Eu acho que o maior trabalho, inclusive, galera, é a gente saber o que você quer instrumentar. Bacana? Agora, o grande ponto é que quando você está trabalhando com OpenTelemetry, você tem uma instrumentação automática em alguns casos. O que significa? Você tem uma biblioteca que ela fica, entre aspas, sugando tudo que acontece na sua aplicação, pegando esses dados de forma padronizada e enviando para o seu collector. Então é mais ou menos, por exemplo, o Java, ele tem instrumentação automática quando a gente está falando de OpenTelemetry. Por quê?

**[01:43]** Na hora que você vai rodar a sua aplicação, você vai dar um Java, Jar, e você vai passar como parâmetro ali o Jar do OpenTelemetry. Então ele vai pegar tudo que está acontecendo na sua aplicação automaticamente e vai fazer essa auto-instrumentação para jogar os dados para o collector. E daí você vai ter a opção, ou não, se você quiser, de criar dados ou personalizar, personalizar dados que você quer, que também vão serem gerados para os vendors. Sei lá, poxa, eu quero ver se essa função está performando bem, deixa eu criar diversos spans aqui para você. Então você tem essa instrumentação automática. Essa instrumentação automática não está disponível em todas as linguagens.

**[02:35]** E eu acredito que em algumas linguagens nunca estará. Por outro lado, você tem a instrumentação manual, que é o quê? É você olhar o seu código, ver realmente o que você quer que vá como dado de telemetria, você codifica realmente essa parte, obviamente utilizando os padrões do OpenTelemetry, então você não vai ficar amarrado a nenhum vendor, por exemplo, e daí o que vai acontecer, independente do vendor, você vai conseguir pegar esses dados de telemetria conforme você for utilizando. Deixa eu, quer ver, colocar aqui para gente, galera, só para ficar um pouquinho melhor para você conseguir dar uma olhada, aqui.

**[03:26]** Se eu chegar aqui em instrumentation e você clicar aqui, por exemplo, em Java, você vai ver aqui que o Java tem uma observabilidade, dados de telemetria e essa documentação foi utilizada para conseguir te ajudar com a parte de telemetria com o Java, porém você vai ver que existe essa opção aqui, olha, ela foi criada no top, em cima do OpenTelemetry Java e provê um agente já que pode ser atachado em qualquer aplicação com Java 8+, para ser dinamicamente injetada como bytecode e capturar os dados de telemetria para um número popular de bibliotecas e frameworks.

**[04:23]** Então quando você cai aqui, deixa eu até abrir esse repositório aqui do GitHub, você vai perceber aqui que ele segue os dados de instrumentação de OpenTelemetry e você vai ver o seguinte, olha como é que você sobe a sua aplicação aqui, Java menos Java Agent, você vai passar o pass para o seu Java Agent do OpenTelemetry e vai passar o menujar e o nome da sua aplicação e aí por padrão ele já vai começar a capturar automaticamente todos os dados da sua aplicação, então realmente é bem bacana você conseguir ter informações como essa para conseguir trabalhar e aqui ele vai passar obviamente os dados de configuração do agente, se quer debug true e coisas desse tipo, qual o tipo de dado que é para ele exportar, olha aqui eu tô falando que eu quero exportar no tipo do Zipkin, a gente já vai falar sobre esse cara daqui a pouco e tudo mais, legal?

**[05:23]** Então é muito importante você chegar aqui e ver se a sua linguagem ela tem essa pegada de instrumentação, olha só, o Go, a OpenTelemetry observability, ele foi desenhado para log traces e se você olhar aqui no Go, a gente só tem o trace estável, legal? Ele mostra aqui para você usando as bibliotecas de instrumentação e ele vai aqui no final das contas ensinar você a baixar e ele dá um exemplo de como você pode trabalhar com o Go utilizando o OpenTelemetry, mas se você perceber a coisa aqui está mais simples, por quê? Porque ele não tem auto instrumentação, então isso é importante você saber aqui para você trabalhar, legal?

**[06:14]** Mas de uma forma ou de outra, pessoal, de uma forma ou de outra, é mais do que importante você independente da linguagem de programação que você está trabalhando, você entender que se a sua linguagem ela tem instrumentação automática ou se ela tem instrumentação manual, mas mesmo que ela tenha instrumentação automática, a dica que eu dou para você é a parte de telemetria, na maioria das vezes, você tem dados customizados, tá? Então isso aí vai fazer muita diferença para você garantir que a sua aplicação traga dados que vão ser interessantes para você, para fazer sentido para você.

**[06:59]** Somente para você saber, pessoal, a gente não vai ficar só na falação, eu vou mostrar depois um exemplo para vocês com duas aplicações, uma aplicação rodando em Go e uma aplicação rodando em Node, e a gente vai fazer a aplicação chamada em Go bater na de Node e a gente vai ter que ver esse tracing acontecendo para a gente acompanhar essa request, tá? Então isso aqui vai ser importante também para você se ligar. Então, assim pessoal, não adianta falar, manual é rei, porque é a partir do manual que você vai saber os maiores detalhes. Isso aqui vai mudar, já dá para perceber que tem muita coisa em andamento. Então não perca tempo, entre nesse site, navegue nesse site, tá?

**[07:46]** Leia esse cara inteiro, se possível, vai te ajudar muito. Eu sei que você está fazendo curso para economizar tempo, mas assim, se eu chegar e falar para você não leia o manual por conta que você fez um curso, galera, não existe, você tem que ter autonomia independente de curso. Se você clicar aqui em status, você vai ver aqui os principais componentes que fazem parte, os SDKs e os collectors e as especificações de tudo que a gente está trabalhando. Então se eu clico C Sharp, ele vai trabalhar e vai mostrar como é que está a especificação de tudo. Collector status, aqui ele vai mostrar para você o que está funcionando, o que está não e a especificação. Então como você deve perceber, a OpenTelemetry é baseada nos SDKs, nas especificações e nos collectors aqui para a gente.

**[08:40]** Maravilha, galera! Espero que você tenha entendido essa ideia principal. Um grande abraço e até o nosso próximo vídeo.

---

← [Tipos de Collector](../m01-open-telemetry/f310-m01-a11-tipos-de-collector.md) · [Visitando nosso código em Go](../m01-open-telemetry/f310-m01-a13-visitando-nosso-codigo-em-go.md) →
