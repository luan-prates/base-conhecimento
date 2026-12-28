---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 6
titulo: "Como habilitar o suporte aos streams no RabbitMQ"
duracao: "02:09"
status: transcrita
conteudo_id: 16100
video_id: "943e557e-70e6-4da8-bb74-774ad61abca5"
temas: []
---

# Como habilitar o suporte aos streams no RabbitMQ

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Compatibilidade com linguagens de programação](../m08-streams/f418-m08-a05-compatibilidade-com-linguagens-de-programacao.md) · [Preparando ambiente para Streams](../m08-streams/f418-m08-a07-preparando-ambiente-para-streams.md) →

## Transcrição

**[00:01]** Nesta aula nós vamos entender como habilitar o suporte aos streams do ReptMQ. Por padrão, até a versão 4.1.0 que é a que nós estamos utilizando, a parte de streams não vem habilitada por padrão. É necessário rodar um comando, que é exatamente esse comando que está aqui na tela. Aqui eu estou com o Dockerfile, então o comando vem depois do run. ReptMq plugins enabled. E aí eu passo os plugins. Plugins são extensões do Reptmq. Você pode criar um plugin, tem plugins providos pela própria equipe que mantém o Reptmq, para poder fazer adição de funcionalidades ou qualquer coisa que você queira. O próprio management é um plugin que roda a aplicação web. Então, esses dois aqui vão habilitar esse suporte.

**[00:50]** Ao rodar esse comando, por exemplo, se você tem a instância do Reptmeq rodando com docker ou sem docker, ao rodar o comando, ele vai fazer a habilitação no nó. Você tem que rodar esse comando em todos os nós. Tem que ter esse suporte para funcionar corretamente. Então, ele habilita aqui e pronto. Quando você já abrir, no caso do Management, ele já vai mostrar aqui o String Connections, que é o que ele dá em relação às conexões, então é separado da parte de Connections e Channels, nós vamos conseguir ver aqui os produtores, os consumidores, quais são os offsets dele e tudo mais. Na verdade, nem é necessário rodar com esses dois plugins, nós podemos rodar apenas com o Web Team Q Stream Management, que ele vai acabar habilitando o outro, mas nós podemos deixar os dois aqui apenas por formalidade.

**[01:46]** Depois nós vamos usar isso aqui como referência para poder ficar mais fácil, nós vamos já subir a imagem em Docker, o container já vai iniciar com esse suporte aos streams, mas se você não está usando o Docker, aí vai ter que rodar o comando depois. Então tem que ter esse comando para que a gente possa começar a trabalhar com essa funcionalidade.

---

← [Compatibilidade com linguagens de programação](../m08-streams/f418-m08-a05-compatibilidade-com-linguagens-de-programacao.md) · [Preparando ambiente para Streams](../m08-streams/f418-m08-a07-preparando-ambiente-para-streams.md) →
