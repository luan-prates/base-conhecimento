---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Introdução a OpenTelemetry"
modulo: "Open Telemetry"
aula: 11
titulo: "Tipos de Collector"
duracao: "05:59"
status: transcrita
conteudo_id: 9815
video_id: "435c4144-2e89-4864-b089-f1d010d62c5b"
temas: []
---

# Tipos de Collector

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Introdução a OpenTelemetry](../f310-introducao-a-opentelemetry.md) › [Open Telemetry](f310-m01-open-telemetry.md)

← [Navegando pelo opentelemetry.io](../m01-open-telemetry/f310-m01-a10-navegando-pelo-opentelemetry-io.md) · [Instrumentação manual vs automática](../m01-open-telemetry/f310-m01-a12-instrumentacao-manual-vs-automatica.md) →

## Transcrição

**[00:00]** Bom pessoal, o lance é o seguinte, quando nós estamos trabalhando com OpenTelemetry, a gente tem algumas opções para enviar e para gerar os dados de telemetria. A nossa primeira opção é não utilizar um colector, que é aquilo que eu falei, o collector tem o receiver, o processor e também tem o nosso exporter, que é o cara que vai enviar os dados para os nossos vendores. Mas não necessariamente você é obrigado a utilizar um collector, então eu posso trabalhar sem um collector e ainda assim conseguir enviar meus dados de telemetria. Olha só que interessante, imagina que eu tenho o meu servidor, no meu servidor eu tenho a minha aplicação rodando, e aí o que acontece?

**[00:50]** Eu tenho o meu vendor, vamos imaginar que é o Elastic, o Elastic Stack que eu estou rodando aqui. Então eu tenho o vendor 1, o que vai acontecer? Tenho o vendor 2, sei lá, o Datadog, e aí o que vai acontecer? Eu tenho as minhas libs do OpenTelemetry aqui comigo, ou seja, eu tenho os SDKs que vão me ajudar a gerar os dados no padrão que eu estou precisando. Então nesse momento o que vai acontecer? Vamos imaginar que eu estou mandando métricas e tracing para o vendor número 1, e eu estou mandando, por exemplo, logs para o vendor número 2. É totalmente possível a gente fazer isso sem usar nenhum collector. A gente consegue configurando o nosso sistema para trabalhar dessa forma.

**[01:37]** Beleza? Então, olha só que interessante pessoal, nós não precisamos obrigatoriamente a trabalhar com collector. O grande ponto, e que é importante eu falar aqui para você, é que a sua aplicação, além de fazer tudo o que ela faz, ela vai ter que fazer requisições externas para um vendor, e esse vendor, às vezes, ele pode estar um pouco lento para receber essas requisições, e aí você tem que tomar cuidado para não afetar a qualidade, a velocidade, a performance da sua aplicação. Legal? Mas você, sim, tem essa opção de trabalhar sem collector. Agora, a gente tem uma opção também para a gente trabalhar com o collector como se ele fosse um agente que vai utilizar, vai fazer parte da nossa aplicação.

**[02:31]** Como assim? Olha só que interessante. Eu tenho minha app e eu tenho o meu server, e o que vai acontecer? Eu tenho o meu vendor 1, tenho o meu vendor 2, o que eu já tinha feito agora há pouco, mas eu tenho as minhas libs do OpenTelemetry, mas aqui no meio eu tenho um collector agent, ou seja, esse cara ele funciona como um sidecar, ou seja, eu tenho a minha aplicação e eu tenho uma aplicaçãozinha do lado que vai me auxiliar. Essa aplicação, ela vai estar na mesma rede, ela vai receber as informações mais rapidamente, vai ter menos latência, e ela foi feita exatamente para isso, eu tenho opções de processamento e tratamento desses dados que estão sendo enviados para o nosso collector.

**[03:18]** Então aí, nesse nosso caso, galera, olha só que interessante, ao invés de eu fazer as minhas conexões direto com os meus vendores, o que eu faço? Eu mando a informação para o collector, o collector recebe, processa e exporta. E eu posso escolher para quais vendores eu vou exportar através do collector. Então se você perceber, eu vou ter menos latência, eu vou ter uma velocidade mais rápida e mais opções se eu conseguir trabalhar com o collector como agente. E isso a gente está colocando aqui em uma aplicação, eu poderia ter 20, 30, 50 aplicações e ter um sidecar collector para me ajudar com todo esse ponto dos logs.

**[04:05]** Essa é uma outra opção, coletor como agente. E por último, a gente tem o coletor no modo server, o que isso significa? Eu vou ter a minha aplicação com as minhas bibliotecas, com as minhas bibliotecas de OpenTelemetry, eu vou ter o meu vendor 1, meu vendor 2, mas agora perceba que eu não tenho o meu coletor como sidecar, ele não está mais do lado aqui da minha aplicação. O meu coletor ele fica como um serviço mesmo, é um servidor de coletor, ou seja, você vai subir uma aplicação, uma máquina à parte, um container à parte, aí depende como você quer chamar, depende da sua infraestrutura.

**[04:53]** E aí ao invés de você mandar as informações direto para o vendor, você vai mandar todas as informações que você tem para o coletor server. E aí o coletor server, ele vai ter um pipeline, ele vai ter todas as regras que ele vai ter ali e daí o que ele vai fazer? Ele vai sair e vai distribuir as informações ali para a gente, bacana? Então essa que é a nossa principal ideia quando nós estamos falando de coletor. Então eu posso ter nenhum coletor, eu posso ter um sidecar coletor e eu posso ter um coletor server para receber todas as informações. Então ao invés de eu ter vários sidecars do lado de todas as informações, todas as minhas aplicações mandam tudo para o meu coletor e o meu coletor é o cara responsável para enviar as aplicações para os meus vendores, beleza?

**[05:47]** Nosso próximo vídeo, meu povo, vamos falar um pouquinho mais sobre instrumentação porque esse assunto ele é bem interessante e eu não tenho dúvidas que você vai querer entender um pouquinho mais sobre ele. Então, vamos lá!

---

← [Navegando pelo opentelemetry.io](../m01-open-telemetry/f310-m01-a10-navegando-pelo-opentelemetry-io.md) · [Instrumentação manual vs automática](../m01-open-telemetry/f310-m01-a12-instrumentacao-manual-vs-automatica.md) →
