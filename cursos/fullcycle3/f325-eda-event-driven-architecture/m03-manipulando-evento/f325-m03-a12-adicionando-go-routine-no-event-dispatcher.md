---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Manipulando evento"
aula: 12
titulo: "Adicionando go routine no event dispatcher"
duracao: "04:14"
status: transcrita
conteudo_id: 10350
video_id: "5b22f15f-4c10-4ae1-b6b4-59f98f7a20c3"
temas: []
---

# Adicionando go routine no event dispatcher

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Manipulando evento](f325-m03-manipulando-evento.md)

← [Removendo handlers](../m03-manipulando-evento/f325-m03-a11-removendo-handlers.md) · [O que vamos fazer](../m04-ajustando-arquitetura/f325-m04-a01-o-que-vamos-fazer.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora a gente vai chegar num momento bem interessante e começar a ter vantagens do que a linguagem Go faz. Bom, eu acredito que você entendeu quando nós damos um dispatch em um evento nosso aqui. No final das contas, o que o dispatch faz? O dispatch percorre todos os nossos handlers de um evento registrado e executa handler por handler. Perfeito? Isso aqui eu acho que você conseguiu pegar essa ideia principal. Agora, uma coisa que talvez você não tenha se ligado é, vamos imaginar que esse handler para ele ser executado é um handler de auditoria, tem que gravar no banco de dados, demora um segundo.

**[00:56]** Aí, tem o segundo handler que vai executar, demora mais dois segundos, o terceiro demora mais três, o quarto demora mais um segundo. O que vai acontecer? Significa que esse nosso método dispatch vai demorar muito para ser executado, por quê? Porque cada evento, cada vez que eu executo um método handler aqui pra gente, a gente vai executar um método, daí ele vai terminar, aí vai executar o outro, vai executar o outro, vai executar o outro. Ou seja, ele vai enfileirar a execução dessas execuções. Por que isso vai acontecer? Porque isso aqui está rodando de forma síncrona, um após o outro, tudo exatamente na mesma thread.

**[01:50]** Legal? Agora, uma coisa que seria muito interessante, já que nós estamos utilizando a linguagem Go, seria o seguinte, já pensou se todos esses eventos fossem disparados ao mesmo tempo e rodassem em paralelo, a gente ia ter um dano de performance enorme aqui nesse momento. E essa que é a ideia que nós vamos fazer. Eu acredito que você até já se ligou o que poderia acontecer, talvez eu coloque a palavra Go aqui na frente, esses caras vão ser executados aqui. Porém, o que acontece, olha só, coloquei aqui o Go para que ele pudesse rodar em uma thread separada em cada um dos eventos registrados.

**[02:41]** Vamos ver o que acontece se eu coloco o Go aqui na frente? Vou chegar aqui, vamos procurar o nosso dispatch, vamos aqui, semi-handler, register, dispatch está para baixo, está aqui, o nosso evento, o nosso event dispatch. Eu vou dar um run aqui para a gente e ele já deu um falhar aqui. Por que ele falhou aqui para a gente? Porque logo de cara ele estava esperando um comportamento do nosso render e esse comportamento já ficou estranho ali para ele, pelo fato de a gente estar utilizando uma função assíncrona, vamos dizer assim.

**[03:27]** A gente colocou o Go na frente, aí o processo mudou inteiro, porque aqui não tem mais nada para segurar esse for, entende o que eu estou dizendo? Não tem mais nada para segurar esse for. Então a partir daí nós vamos ter uma mudança muito forte de comportamento, apenas tentando deixar isso aqui muito mais rápido. E como que a gente vai fazer isso? No próximo vídeo eu vou te mostrar e você vai ver que a gente já utilizou recursos para fazer isso, mas de uma forma ou de outra nós vamos começar a juntar as peças aqui nesse momento. Beleza? Então até o nosso próximo vídeo.

**[04:13]** Legendas pela comunidade Amara.org

---

← [Removendo handlers](../m03-manipulando-evento/f325-m03-a11-removendo-handlers.md) · [O que vamos fazer](../m04-ajustando-arquitetura/f325-m04-a01-o-que-vamos-fazer.md) →
