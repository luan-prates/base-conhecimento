---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 1
titulo: "Sobre a integração do RabbitMQ com o projeto"
duracao: "07:00"
status: transcrita
conteudo_id: 12174
video_id: "12b5d9cd-d28c-4410-9424-24cfdfe6da95"
temas: []
---

# Sobre a integração do RabbitMQ com o projeto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Sobre a dinâmica dos eventos de domínios e handlers](../m25-integracao-dos-eventos-com-nest/f344-m25-a05-sobre-a-dinamica-dos-eventos-de-dominios-e.md) · [Criando container para o RabbitMQ](../m26-rabbitmq/f344-m26-a02-criando-container-para-o-rabbitmq.md) →

## Transcrição

**[00:00]** Salve das belezas, conte nossa, saiba que o nosso CodeFlix está subindo o catálogo. Agora chegou a hora de trabalhar com o Revit MQ aqui na nossa aplicação para fechar aquele arco ali dos eventos, na verdade, do evento quando o upload dos vídeos é feito. Porque as imagens a gente vai fazer o deploy, ou melhor, publicar lá no Google Cloud Storage, inclusive essas imagens são públicas. Então, nessa aula, eu quero conversar sobre esse ecossistema do Revit MQ dentro do Nest, o que nós vamos aplicar aqui durante esse capítulo, para que você já saiba como vai ser a dinâmica das coisas. Então, bora aqui para o VS Code. No capítulo anterior, nós criamos um listener que vai ser responsável por publicar o evento que é o vídeo-áudio-mídia-replaced.

**[01:00]** Vamos refrescar a memória que esse evento aqui vai ser lançado aqui no replace-trailer ou no replace-vídeo. Então, nós declaramos ali, posso fazer quantos uploads novos eu quiser, sempre vai disparar esse evento, ou seja, nós vamos ter que informar ao Revit MQ que esse evento aconteceu, para que o outro microserviço que codifica esses MP4s se ative lá, faça o processamento, depois ele vai jogar de volta. Então, nesse capítulo aqui, nós vamos tanto publicar no Revit MQ e consumir as mensagens desse outro microserviço.

**[01:46]** A gente não precisa rodar esse microserviço, independente se ele é construído com uma linguagem de programação ou poderia ser construído com qualquer coisa. O que interessa é que a gente saiba o formato da mensagem que vem de volta, até mesmo para a gente poder simplificar a execução aqui do Nest e não ficar se preocupando com outros microserviços. Então, a gente vai acabar acessando aqui um serviço de publicação para poder fazer esse processo. Nós vamos criar também o consumidor. Vamos ter muitas coisas legais para aprender como manusear essa questão do Revit MQ aqui nesse capítulo. Então, acho que isso aqui ficou claro.

**[02:32]** Agora, vamos para a questão do suporte ao Revit MQ pelo Nest. Provavelmente, você já deva ter acessado a documentação do Nest e notado que ele já tem ali um suporte para o Revit MQ. Eu faço a instalação dessa lib aqui, a configuração lá no main.ts e depois nós vamos ter um serviço para poder publicar, que é esse aqui que está sendo criado. E através de um decorator message pattern, eu consigo ouvir a mensagem de uma fila. Então, basicamente, esse aqui é o suporte bem simples aí do Nest ES que já atende ao que a gente precisa. Eu não vou usar esse suporte.

**[03:19]** Eu quero explicar o porquê aqui nessa aula. Porque quando a gente trabalha com o Revit MQ, normalmente a gente tende a trabalhar com as exchanges. Espero que você tenha visto o nosso módulo de Revit MQ para entender a base de como ele funciona. Nós temos as exchanges, as filas e as exchanges e as filas são ligadas através de um routing key. E a gente não tem como descrever essa estrutura dentro do Nest. A estrutura que ele dá aqui é que você ouve uma fila, publica, pode até publicar numa exchange, mas pode publicar na fila também e é isso. Mas é interessante que a gente tem ali na nossa aplicação uma estrutura para já poder criar essas filas de forma automática, fazer esses binds.

**[04:13]** Normalmente, a gente tem vários frameworks que ajudam nesse processo. Então, a gente vai acabar utilizando uma outra lib que está aqui no GitHub do Go Level Up. Eles têm várias libs para poder ajudar ali a desenvolver aplicações no NestJS. É até interessante que você veja aqui. Tem um common deles que tem mais coisas além do common do Nest. Um discovery para poder trabalhar com os providers, prover decorators personalizados. Essa aqui que é a do Revit MQ, tem um para poder trabalhar com módulos e outras coisas também. Depois dê uma olhadinha que é bem legal. Então, essa lib aqui vai dar um suporte bem mais avançado do Revit MQ dentro do Nest, tem toda a documentação e tudo mais, mas basicamente nós vamos ter um módulo for root declarando qual é a URI de comunicação com o Revit MQ.

**[05:19]** Tem outras opções também que é possível fazer, mas nós vamos ter esse decorator aqui que é... Deixa eu passar esse aqui. Para poder gerar um consumidor, porque a publicação vai ser a mesma coisa do padrão que o Nest tem, mas é aqui que está a diferença. Quando declaro um decorator em um serviço qualquer, eu passo a exchange, a routing key e a fila. Então, ele faz o assert. Ele vai tentar criar a fila, se ela já existir não vai fazer nada, obviamente, mas ele já faz o byte com a exchange, então, isso aqui já vai facilitar a nossa vida demais. Tem muitas possibilidades com essa lib aqui, questão de tratamento de erros e outras coisas.

**[06:09]** Então, você já sabe o que vai ser usado. Então, pessoal, o nosso desafio é esse, integrar com essa lib, fazer com que o nosso core use ela e publicar esses eventos lá para o outro microserviço através do Revit MQ e quando esse microserviço tiver codificado lá o vídeo, ele vai publicar isso no bucket, essa codificação toda, e aí nós vamos utilizar aquele caso de uso que já está pronto, já há eras atrás, que é o processamento aqui para poder terminar e, claro, a gente sempre espera que o processamento foi feito, mas ele pode ter vindo com falha. Então, maravilha.

**[06:56]** Então, vamos seguindo aqui mais uma mini saga, é isso aí, e até a próxima.

---

← [Sobre a dinâmica dos eventos de domínios e handlers](../m25-integracao-dos-eventos-com-nest/f344-m25-a05-sobre-a-dinamica-dos-eventos-de-dominios-e.md) · [Criando container para o RabbitMQ](../m26-rabbitmq/f344-m26-a02-criando-container-para-o-rabbitmq.md) →
