---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Introdução"
aula: 11
titulo: "Garantia de entregas parte 2"
duracao: "04:41"
status: transcrita
conteudo_id: 7191
video_id: "de46bcdb-23f3-436f-aceb-2938c5c19c35"
temas: []
---

# Garantia de entregas parte 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Introdução](f327-m01-introducao.md)

← [Garantia de entrega de mensagens](../m01-introducao/f327-m01-a10-garantia-de-entrega-de-mensagens.md) · [Produtor indepotente](../m01-introducao/f327-m01-a12-produtor-indepotente.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora eu quero continuar falando um pouquinho de garantia de entregas de mensagens, porém, são alguns outros detalhes que a gente acaba tendo, inclusive, para o Kafka conseguir se comportar da melhor forma que você quer e tendo também aquele custo-benefício em relação à performance versus garantias que o Kafka pode dar pra gente. Então vamos lá, vamos falar um pouco mais sobre algumas garantias que a gente pode ter aqui. Seguinte, um tipo de garantia que a gente pode trabalhar com o Kafka é chamada de At Most Once. O que significa isso? É uma melhor performance que ele vai ter, porém, ele pode perder no meio da história algumas mensagens. Então, o que acontece?

**[00:50]** Ele pode receber essa mensagem, mas pode ser que alguma ali pode se perder no meio, olha só que negócio estranho. Eu tenho o Kafka, eu tenho mensagem 1, 2, 3, 4, 5, as mensagens vão ser enviadas, aí eu recebo lá do outro lado a mensagem 1, 3, 4 e 5. Se você percebe, eu perdi uma mensagem no meio. Por quê? Porque eu escolhi essa forma de configuração, At Most Once. A gente quer melhor performance, mas ele pode perder algumas mensagens no meio dessa história. Por outro lado, novamente, o Kafka tem outros formatos para você trabalhar. Um outro formato para ele trabalhar é chamado de At Least Once. O At Least Once tem uma performance moderada e ele pode chegar a duplicar mensagens. Como assim?

**[01:45]** O At Least é pelo menos, né? Então, o Once é uma vez. Então, pelo menos uma vez eu garanto que eu vou entregar mensagem, mas é pelo menos. Isso significa, pode ser que vá mais que uma vez. Então, o que acontece? Eu tenho a mensagem aqui no Kafka e a mensagem vai lá. A mensagem 1, a mensagem 2, a 3, a 4, a 4 e a 5. Ou seja, a mensagem 4 duplicou aqui. Nesse caso, o que você tem que tomar cuidado, na realidade, é no seu sistema, principalmente ali no seu consumidor, você ter mecanismos de saber que a mensagem com aquele ID, com aquela situação, ela já foi processada. Se você lê ela novamente, você sabe, opa, já foi, deixa eu ignorar. Então, você consegue ganhar uma boa performance e você garante que você não vai perder mensagem. Por outro lado, se der mensagem a mais, você tem que garantir que você não vai processar duas vezes.

**[02:48]** Então, você vai receber e vai saber que o seu programa vai ter que excluir essa duplicação aí pra gente. E a gente tem uma outra situação que a gente chama de Exactly Once, que tem a pior performance e que significa exatamente uma vez. E quando a gente fala exatamente uma vez, é basicamente, eu mandei a mensagem de um lado, 1, 2, 3, 4, 5. Opa, era pra ser 5 ali, pessoal, tá? Eu juro pra vocês, tá? Então, era pra ser 1, 2, 3, 4 e 5. Mas, o grande ponto é que, com uma vez apenas enviado, o Kafka, ele fica meio que, não digo malucão, mas ele fica ali pensando, opa, será que não teve duplicação?

**[03:37]** Deixa eu garantir, a mensagem chegou, é igual a essa, tá na ordem certa? Então, ele tem que trabalhar com diversas formas pra garantir que eu, consumidor, nunca vou receber uma mensagem duplicada ou eu, consumidor, nunca vou receber, vou perder uma mensagem na hora que ela for trabalhar. Então, esse aí é o melhor dos mundos, mas já deve dar pra saber que é a nossa pior performance em relação a isso. Então, a gente tem essas situações ainda em relação à parte de entrega. Então, olha só quanta coisa que a gente não consegue customizar, parametrizar, e que a gente tem que ter conhecimento pra você conseguir tomar as melhores decisões na hora que você está trabalhando com um projeto.

**[04:22]** Afinal de contas, cada projeto é um projeto e eu espero que você tome a melhor decisão, mas, pra isso, você tem que entender esses principais fundamentos. Maravilha? Ainda no próximo vídeo a gente vai continuar falando sobre produtores, sobre producers. Vamos nessa!

---

← [Garantia de entrega de mensagens](../m01-introducao/f327-m01-a10-garantia-de-entrega-de-mensagens.md) · [Produtor indepotente](../m01-introducao/f327-m01-a12-produtor-indepotente.md) →
