---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 1
titulo: "Introdução aos streams"
duracao: "03:12"
status: transcrita
conteudo_id: 16095
video_id: "6cf55f87-2f12-4d6d-91ba-3a079fe41eb6"
temas: []
---

# Introdução aos streams

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Limitações das filas quorum](../m07-quorum-queue/f418-m07-a10-limitacoes-das-filas-quorum.md) · [Filas Tradicionais vs Streams](../m08-streams/f418-m08-a02-filas-tradicionais-vs-streams.md) →

## Transcrição

**[00:00]** Neste capítulo, nós vamos falar sobre um outro modelo de fila implementado pelo RabbitMQ, que são os streams. Nós podemos traduzir essa palavra de forma literal como fluxo ou transmissão. Talvez ela possa não significar muita coisa, mas não é uma palavra que nós não temos contato no dia a dia quando nós vamos nos referir a Netflix, a Amazon Prime, a essas empresas que fazem essas transmissões de conteúdos audiovisuais, nós chamamos aqui lá os streams. Na verdade, essa palavra é muito utilizada na computação de forma geral. Então, a gente vê em vários momentos com linguagens de programação, em arquiteturas e etc. Quando nós estamos falando, na verdade, disso, estamos falando de fazer uma transmissão de dados com uma grande velocidade e grande performance usando qualquer tipo de conteúdo, na verdade.

**[01:01]** Pode ser conteúdo audiovisual, pode ser conteúdo de texto, pode ser um JSON, enfim, mas nós estamos querendo fazer uma transmissão intensa e o outro lado também tem que conseguir capturar essas informações, então meio que nós já estamos jogando algumas informações para o nosso caso das filas, nós vamos ter gente produzindo mensagens com alta velocidade e também consumindo essas mensagens com alta velocidade, mas não é somente esse o benefício de se trabalhar com streams. Nós temos o principal case do mercado hoje que trabalha com esse modelo de filas, que é o Apache Kafka, que já tem muito tempo de mercado. que já tem muito tempo de mercado. Então, o RabbitMQ, querendo ser essa ferramenta coringa para que várias empresas usem-a, acabou implementando este modelo em 2021 na versão 3.9.

**[01:59]** Então, se a gente for olhar, que eu estou gravando o curso em 2025, não é tanto tempo assim é um recurso novo, na verdade do ReptMQ que já é muito bom e tende a ser melhorado ao longo do tempo, inclusive porque o Apache Kafka, que é uma ferramenta agora que a gente pode falar que é concorrente é uma ferramenta muito mais cara de você manter, de colocar dentro da sua infraestrutura, de ter alguém responsável por isso, que tende a custar bem mais caro. É uma ferramenta que é muito complexa para poder gerenciar, enquanto o RabbitMQ não. Então, com esse outro modelo, o RabbitMQ se torna ainda mais essa ferramenta que pode atender a vários casos de uso das empresas.

**[02:51]** Então, se você precisa de determinadas situações, você pode usar o ReptMQ ao invés do Apache Kafka. E isso se torna bem interessante. se torna bem interessante. Nós vamos, ao longo desse capítulo, conhecer mais sobre esse termo, ter muita prática e entender os fundamentos básicos.

---

← [Limitações das filas quorum](../m07-quorum-queue/f418-m07-a10-limitacoes-das-filas-quorum.md) · [Filas Tradicionais vs Streams](../m08-streams/f418-m08-a02-filas-tradicionais-vs-streams.md) →
