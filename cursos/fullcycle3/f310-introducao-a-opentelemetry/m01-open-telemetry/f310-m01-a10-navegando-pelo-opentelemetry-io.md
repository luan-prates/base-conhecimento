---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Introdução a OpenTelemetry"
modulo: "Open Telemetry"
aula: 10
titulo: "Navegando pelo opentelemetry.io"
duracao: "08:25"
status: transcrita
conteudo_id: 9814
video_id: "59cf9e1c-648e-4140-94ee-08f4a90a5b08"
temas: []
---

# Navegando pelo opentelemetry.io

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Introdução a OpenTelemetry](../f310-introducao-a-opentelemetry.md) › [Open Telemetry](f310-m01-open-telemetry.md)

← [Componentes principais do OTEL](../m01-open-telemetry/f310-m01-a09-componentes-principais-do-otel.md) · [Tipos de Collector](../m01-open-telemetry/f310-m01-a11-tipos-de-collector.md) →

## Transcrição

**[00:00]** Bom pessoal, estamos aqui no site do OpenTelemetry. O endereço dele é opentelemetry.io, legal? Se você olhar aqui no site de cara, você vai ver aqui que é de alta qualidade, universal, porta bom, telemetry, para ativar efetivamente a observabilidade. Então isso aqui é bem bacana para você entender. Aqui ele mostra, inclusive, para você começar com um projeto baseado no seu papel, na sua função que você exerce, ou se você é desenvolvedor ou se você é uma pessoa de operação, legal? E aqui, se você perceber, ele traz aquilo que eu falei um pouco nos slides anteriores, que o OpenTelemetry é uma coleção de tools, de ferramentas, que incluem APIs e SDKs. Ela usa para a parte de instrumentação, geração, coleção e exportação de dados de telemetria, que são métricas, logs e traces, para ajudar a gente a analisar a performance do nosso software e o seu comportamento. Se você olhar aqui, a OpenTelemetry faz parte da Cloud Native Computing Foundation, legal? E o grande ponto interessante para você visualizar da OpenTelemetry é que ele sempre vai focar nos itens principais dos fundamentos da observabilidade. Por isso que é muito importante, galera, você fazer nosso módulo e tudo mais de observabilidade

**[01:40]** para você não ficar boiando, legal? Vou clicar agora aqui em Dev, somente para você saber. Vou aumentar aqui um pouco a fonte para ficar melhor para todo mundo conseguir enxergar. Recomendo, eu mais do que recomendo, é uma prescrição, vamos dizer, que você leia esse site. Se você não souber inglês, eu recomendo, primeira coisa, aprenda inglês. Se você vai demorar para aprender inglês, bote isso no translator para te ajudar um pouquinho aqui, legal? Então, o que acontece? Para a parte do desenvolvedor, ele fala, olha só, o seu grande objetivo como desenvolvedor é você conseguir escrever código que seja observável. E daqui ele fala um pouco de muitas das coisas que eu já falei, de uma forma, às vezes, até um pouco mais densa até agora. Mas uma das coisas que você vai perceber aqui vai ser o seguinte, OpenTelemetry, até agora, ele elencou todas essas linguagens aqui para você conseguir utilizar. Então, a gente tem C++, .NET, Erlang com Elixir, Go, Java, JavaScript com TypeScript, PHP, Python, Ruby, Rust e Swift.

**[02:54]** O grande ponto é que, como a OpenTelemetry é um projeto que, se você pensar bem, utiliza as principais linguagens de programação do momento, é muito difícil você sincronizar os SDKs e etc, com todas as linguagens ao mesmo tempo. Como assim? Vamos lá, se eu clicar aqui em Go, você vai perceber aqui que, nesse momento, trabalhar com Tracing está estável. Então, se eu desenvolver meu software em Go e quiser trabalhar com Tracing, eu posso chegar aqui e eu sei que o SDK que vai me ajudar está estável e eu estou tranquilo para trabalhar com Tracing. Se eu quiser trabalhar com Métricas, opa, talvez uma aplicação com muita escala eu possa ter alguns problemas, porque está em Alpha ainda aqui, não chegou nem em Beta e nem no Release Candidate. E Logs nem está implementado, então eu não consigo, nesse momento, pelo menos que eu estou gravando esse vídeo, trabalhar com Logs no OpenTelemetry. Eu já vou falar sobre esse link aqui somente para você saber. Agora, se eu for aqui para Java, por exemplo, olha só que interessante.

**[04:09]** Quando a gente vai para Java, eu já tenho tanto Traces quanto Métricas e o Logs já está em fase experimental. Então, se você perceber, o Java está na frente do Go em relação à implementação do OpenTelemetry. Então, isso aqui para a gente é extremamente importante a gente saber. Vamos aqui para Python. Tracing e Métricas já está estável. Se eu for aqui para JavaScript, Tracing está estável e Métricas está aqui no nosso Release Candidate e Logs está em development ainda, não gerou nenhuma Alpha Release aqui. Então, como dá para você perceber, o que acontece?

**[04:54]** Tudo que a gente for trabalhar de instrumentação, ou seja, você ter a capacidade de ter uma biblioteca que vai ajudar o seu código a gerar esses dados de telemetria, cada linguagem está num status diferente aqui no nosso processo do OpenTelemetry. Então, obviamente, já dá para você perceber que se você, por exemplo, trabalha, sei lá, com .NET, os Logs ainda não são as coisas que você provavelmente vai querer trabalhar com OpenTelemetry, mas com Traces e Métricas, talvez você fale, opa, bacana, já dá para eu utilizar esse camarada aqui. Legal? Então, isso, pessoal, é muito, mas muito importante você conseguir entender.

**[05:40]** Então, a dica que eu dou para você é a seguinte, chegue aqui, veja se a sua linguagem está aqui nessa lista. Se ela estiver, veja em qual momento essa linguagem está no desenvolvimento da OpenTelemetry aqui para você. Legal? Outra coisa importantíssima, quando a gente está falando em instrumentação, a gente vai falar daqui a pouco, inclusive, voltando nos nossos slides, você vai ver que a gente tem uma instrumentação automática e uma instrumentação manual. Mas a gente já vai falar sobre isso também. Você vai ver que, por exemplo, linguagem, como Java, já tem instrumentação automática. Isso vai facilitar muito na geração de todos os dados de telemetria que são mais básicos que a sua aplicação tem. Então, você não vai ter que ficar manualmente escolhendo o que você vai mandar para o seu collector. Legal?

**[06:39]** E, depois disso, nós temos esse camarada aqui, que é o collector. O collector, ele é o nosso cara que vai ajudar a receber os dados, a processar os dados e a exportar os dados de acordo com o vendor. Lembrando que nós temos, de forma geral, três padrões. A gente tem um padrão do OpenTelemetry, na exportação. A gente tem o padrão do Jaeger, que é um sistema de recebimento de tracing. E também a gente tem o padrão aqui do Prometheus, que também tem outro padrão de data com exporters. Então, isso para a gente é importante você entender. Galera, de forma geral, eu sei que muitas pessoas podem estar falando Poxa, estou pagando o curso, estou fazendo o curso, para não ter que ficar lendo o manual.

**[07:29]** Mas, pessoal, entenda. Eu mais do que recomendo que você, sim, veja manual, estude isso com calma. O que a gente está vendo no módulo de OpenTelemetry é um overview para abrir a sua mente, para você entender as opções que você tem no momento aqui para você. Legal? Pessoal, esse é o site do OpenTelemetry. Você vai começar a perceber que o nome, o apelido do OpenTelemetry, sempre quando você for olhar, é Hotel, que é de OpenTelemetry. Então, fique ligado com isso aqui para a gente. Nosso próximo vídeo, o que eu quero falar? Eu quero falar com você sobre o Collector, que é algo extremamente importante que você, de alguma forma, vai ter que trabalhar com esse camarada.

**[08:20]** Beleza? Então, vamos nessa no nosso próximo vídeo.

---

← [Componentes principais do OTEL](../m01-open-telemetry/f310-m01-a09-componentes-principais-do-otel.md) · [Tipos de Collector](../m01-open-telemetry/f310-m01-a11-tipos-de-collector.md) →
