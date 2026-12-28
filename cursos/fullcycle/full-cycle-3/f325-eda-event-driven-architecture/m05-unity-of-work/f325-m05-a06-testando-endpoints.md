---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Unity of Work"
aula: 6
titulo: "Testando endpoints"
duracao: "06:24"
status: transcrita
conteudo_id: 10621
video_id: "2bfc1783-38d5-44db-8dd5-cd9547b9c35e"
temas: []
---

# Testando endpoints

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Unity of Work](f325-m05-unity-of-work.md)

← [Aplicando Uow nas dependências](../m05-unity-of-work/f325-m05-a05-aplicando-uow-nas-dependencias.md) · [Configurando ambiente com Kafka](../m06-eventos-via-kafka/f325-m06-a01-configurando-ambiente-com-kafka.md) →

## Transcrição

**[00:00]** Bom pessoal, seguinte, agora a gente tem que testar toda essa parada, tá? Então eu já comecei o nosso processo de novo, eu apaguei o nosso banco de dados e criei a nossa Jane aqui, legal? E agora que eu já criei a nossa Jane, o que eu quero fazer? Eu quero criar uma conta para a nossa Jane, então eu vou pegar o ID da nossa Jane querida aqui e vou simplesmente adicionar aqui, né? Olha só, e vou criar uma conta para a nossa Jane, vamos lá, pum, criei a nossa conta para a Jane que tá o ID da nossa conta aqui pra gente e aqui eu vou colocar o ID from aqui pra gente na nossa conta da Jane.

**[00:48]** Agora eu vou fazer a mesma coisa com o John, tá? Eu vou colocar aqui ó, o nosso John aqui, eu vou criar um novo cara aqui pra gente, então vamos lá, pum, criei o ID dele, é esse cara, vou criar uma conta pra ele, pum, bonitona, criei uma conta e vou chegar agora aqui e vou colocar pra Jane mandar uma transação de 50 reais pro nosso John. Quando eu rodar isso aqui, em tese não é pra funcionar, por quê? Porque essas duas contas foram criadas e ela não tem fundo suficiente, vamos ver, beleza, ele retornou aqui pra gente um internal server error, estava esperando realmente esse cara acontecer.

**[01:44]** Vamos olhar no banco de dados aqui pessoal, vamos lá, porque inclusive esse internal server error não tá legal, né? Vamos dar uma olhada aqui ó, select asterisco from clients, eu tenho que ter dois, a Jane e o John, beleza, eu vou dar um select asterisco from accounts e eu tenho essas duas com balance zero e eu vou dar um select asterisco from transactions que eu não tenho nenhuma transação, ótimo aqui. O que eu vou fazer agora aqui pra gente é, eu vou pegar essa conta aqui, eu vou colocar um saldo de mil dela, eu vou forçar tá, update accounts set balance é igual a mil where id é igual a tal, opa, tem que ter aspas nesse id né, então vamos lá e rodei.

**[02:44]** E agora, se eu ver minhas contas, esse cara tem um balance, né? Então eu tô transferindo, cadê a minha transferência aqui ó, dessa conta pra essa conta aqui, vamos ver o que tá acontecendo agora aqui, eu vou enviar e agora aqui eu tenho um código 200 falando que foi feita essa transferência. Agora como é que eu sei que isso aqui deu certo? Eu vou dar um atualizar nas minhas contas e o balance agora foi transferido e se eu olhar as minhas transactions você vai ver que tem uma transaction aqui de 50, legal?

**[03:31]** Então de forma geral a gente conseguiu trazer esse tipo de informação aqui pra gente, depois a gente pode melhorar aquele endpoint pra ele falar saldo inválido, alguma coisa assim pra ao invés de só retornar um erro 500 aqui pra gente né, a gente tem esse cara aqui, transaction handler, provavelmente quando tem algum erro aqui, aqui ele tá dando um internal server error, eu posso pedir pra ele colocar também o write e nesse, o write aqui, eu posso pedir pra ele trabalhar com qual foi o erro que ele trouxe aqui pra gente né, então write, byte, o erro já é um byte, vamos ver aqui, é o erro que tá com um string, eu só não sei porque que ele tá dando esse erro aqui, write rather, deixa eu só olhar, acaso tenha acontecido um erro, não tá certo, eu posso trazer um erro aqui qualquer e aqui ele que tá bravo comigo, esse cara aqui né, então é isso mesmo, vou colocar error ponto, esse erro aqui, então agora quando dá alguma coisa ruim a gente consegue avisar né,

**[05:18]** vamos ver o que que acontece agora aqui, vou subir o meu servidor, vou chegar aqui e vou colocar um valor absurdo pra ele tentar dar esse erro aqui pra gente, então vamos ver, beleza, agora além de ter um erro 500 né, eu poderia colocar um 400 alguma coisa, a gente tem aqui esse fundos insuficientes aqui pra gente né, na realidade seria um bad request né, na realidade seria um bad request, http bad request, eu vou jogar um bad request aqui ao invés de ele dar um erro aqui pra gente, beleza, então galera agora a gente já concluiu essa parte, a gente consegue tirar de uma conta, botar para outra, trabalha com unit of work e tudo mais, no próximo capítulo a gente tem que mandar essas mensagens né, o nosso evento principal ele tem que ser enviado e a gente vai começar a trabalhar com isso agora, um grande abraço e até o nosso próximo vídeo.

---

← [Aplicando Uow nas dependências](../m05-unity-of-work/f325-m05-a05-aplicando-uow-nas-dependencias.md) · [Configurando ambiente com Kafka](../m06-eventos-via-kafka/f325-m06-a01-configurando-ambiente-com-kafka.md) →
