---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Manipulando evento"
aula: 1
titulo: "Elementos táticos de um contexto de eventos"
duracao: "03:31"
status: transcrita
conteudo_id: 10339
video_id: "3f0f8354-1781-4cc9-9590-d0fae666dbd3"
temas: []
---

# Elementos táticos de um contexto de eventos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Manipulando evento](f325-m03-manipulando-evento.md)

← [Código-fonte](../m02-codigo-fonte/f325-m02-a01-codigo-fonte.md) · [Criando Interfaces da solução](../m03-manipulando-evento/f325-m03-a02-criando-interfaces-da-solucao.md) →

## Transcrição

**[00:00]** Bom, meu povo, no vídeo anterior a gente falou sobre a ideia geral dos eventos. Agora eu quero ir para o ponto um pouco mais tático aqui, para que a gente consiga pensar como que nós poderíamos desenvolver um sistema que faça exatamente isso, para que nós possamos utilizar isso aí no dia a dia. Legal? Como que a gente pode fazer? Vamos pensar na seguinte situação. Eu tenho alguns elementos nesse ponto. Quais são os elementos? Eu tenho que ter um evento, meu elemento principal aqui é o evento, legal? E esse evento, eventualmente, vai carregar dados.

**[00:48]** Show de bola? A gente já fala quais são esses dados. Outra coisa que a gente vai ter, as operações que serão executadas quando um evento é chamado. Legal? E a gente tem mais um cara aqui que é o gerenciador dos nossos eventos barra operações, que vai ficar responsável por registrar os eventos e suas operações e despachar ou dar um fire no evento para que suas operações sejam executadas.

**[01:52]** Legal? Executadas. Essa que é a nossa ideia principal, pessoal. Então eu vou ter um evento, esse evento pode ter o nome do evento, eu posso ter os dados que foram passados, por exemplo, isso seria um dado de cliente, né? Então eu posso ter os dados do cliente que rolaram nesse evento, eu posso ter, por exemplo, a data que isso aconteceu, então isso são dados do evento. Então é, envio o e-mail com os dados que foram passados para o evento falando, bem-vindo cliente, seja bem-vindo ao nosso sistema, por exemplo. E o gerenciador de eventos é, eu quero registrar o evento, quando o cliente é criado, envio o e-mail. Quando o cliente é criado, eu quero publicar numa fila. Cliente é criado, notificação no Slack.

**[02:40]** Então esse cara aqui faz isso. E além disso, ele é o cara que a gente dá um despatch, fire, quando a gente fala assim fire no evento tal, vai começar a rodar o processo de disparar aquele evento com aquelas ações. Então esse gerenciador aqui, no final das contas, é o coração do negócio, porque ele recebe o cadastro dos nossos eventos e as operações, e ele também dispara o nosso evento e, consequentemente, executa cada uma das operações, legal? Essa que é a ideia principal. Então, o que eu vou fazer no nosso próximo vídeo? Eu vou montar isso no formato de uma interface, para que você consiga entender um pouco melhor, e depois a gente vai começar a desenvolver esse programa.

**[03:29]** Fechou? Então vamos nessa.

---

← [Código-fonte](../m02-codigo-fonte/f325-m02-a01-codigo-fonte.md) · [Criando Interfaces da solução](../m03-manipulando-evento/f325-m03-a02-criando-interfaces-da-solucao.md) →
