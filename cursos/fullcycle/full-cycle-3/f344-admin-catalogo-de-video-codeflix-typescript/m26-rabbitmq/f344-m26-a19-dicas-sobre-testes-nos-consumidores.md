---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 19
titulo: "Dicas sobre testes nos consumidores"
duracao: "04:52"
status: transcrita
conteudo_id: 12192
video_id: "1004ba9a-b94b-4203-8c2f-25b35424eeaa"
temas: []
---

# Dicas sobre testes nos consumidores

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Consertando erro no use case de processar o video](../m26-rabbitmq/f344-m26-a18-consertando-erro-no-use-case-de-processar-o-video.md) · [Entendendo estratégias de reprocessamento de mensagens](../m26-rabbitmq/f344-m26-a20-entendendo-estrategias-de-reprocessamento-de.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Conte na nossa sala aqui o nosso CodeFix, a gente vem do catálogo. Nessa aula, eu quero discutir com vocês possíveis testes que nós podemos fazer ali nos consumidores. Eu vou cobrar isso também na fase de projeto para poder encerrar aqui o módulo. Então, nós temos ali o consumidor, nós podemos fazer testes de unidade, podemos fazer testes de integração. Então, eu vou passar algumas dicas aí para vocês. Vamos discutir aqui, começando pelos testes de unidade no Video Consumers. Ele não tem muitas dependências, então, seria bem simples de testar, porque no caso aí de um teste de unidade que eu nem quisesse montar nada do NERF, eu poderia fazer um mock aqui desse módulo REF, que vai acabar, poderia criar um mock ali que vai resultar numa promessa, que vai ter a instância do meu use case, que poderia ser o use case com dependências tudo em memória, ou até mesmo um mock para ver exatamente se está sendo passado aqui o input.

**[00:59]** O mock seria suficiente, uma vez que esse use case já estaria testado. Então, seria bem simples também, porque a mensagem que está chegando aqui, ela é sempre um objeto comum, posso passar qualquer coisa. Importante avaliar principalmente essas duas linhas, passar várias opções para ver se não tem nenhuma surpresa. E a gente consegue também avaliar aqui se ele está lançando uma exceção. A gente ainda não fez um tratamento de erro mais apurado. Nós vamos acabar fazendo isso. Inclusive, ele vai acabar estourando um erro aqui. A gente poderia avaliar o erro que está sendo estourado, enfim. Já num teste de integração, a gente estaria vendo ali para valer, aí seria interessante usar aquela estratégia lá do teste em módulo, porque eu tenho que montar um módulo, e aí eu teria duas opções para poder fazer a montagem do módulo.

**[01:56]** Eu poderia fazer a montagem passando vídeos-módulos, que aí ele puxa todo mundo ali. Eu estou testando uma integração bem mais completa. Ou eu poderia fazer a montagem de um módulo passando o meu consumidor. A gente não tem nenhuma dependência que é não ser o módulo ref. Eu poderia fazer assim. Vamos tentar deixar isso aqui um pouco mais claro. Vou pegar um método de teste que eu tenho aqui. Vou pegar aqui esse cara. A gente não tem esse teste em módulo aqui. Eu poderia apenas passar. Teste, create, teste em módulo.

**[02:46]** Em providers, eu tenho que ter o meu consumidor. Então, vídeos-consumers. Aí eu poderia colocar como dependência ele precisa ali do caso de uso. Poderia fazer um fake do caso de uso e registrar ele. Quero prover lá o process, audio, vídeo, mídias, use case. Poderia colocar um valor já direto com o mock ou o que eu quisesse. Mas aí no caso aqui para esse carinha funcionar, no mínimo, a gente teria que ter o ReptMQ. Então, a gente teria que ter aqui o importes com o ReptMQ. A gente tem o nosso ReptMQ for root.

**[03:33]** O nosso ReptMQ for root. Não precisaria lá do for feature porque a gente não está usando o serviço de publicação, aquele imessage broker, enfim. Então, daria para poder fazer essa montagem. E aí a gente conseguiria ver, no final das contas, o que chegou aqui nesse use case. E aí o teste já estaria legal. Se eu quiser colocar um use case completo também, eu consigo gerar aí um vídeo e depois avaliar se ele está com completed ou fail, que eu quiser testar, enfim. Deixa eu até tirar o que está aqui presente na minha aplicação.

**[04:25]** Mas é tudo o que a gente já viu aqui, claro, com determinados desafios, que é bom para vocês poderem quebrar um pouquinho a cabeça de vocês. Show de bola, pessoal. Então, dado aqui algumas dicas de como a gente poderia fazer bons testes, até mesmo para servir como referência para as aplicações de vocês, vamos avançando aqui que a gente ainda tem algumas coisas do ReptMQ para poder trabalhar. Então, é isso aí e até a próxima.

---

← [Consertando erro no use case de processar o video](../m26-rabbitmq/f344-m26-a18-consertando-erro-no-use-case-de-processar-o-video.md) · [Entendendo estratégias de reprocessamento de mensagens](../m26-rabbitmq/f344-m26-a20-entendendo-estrategias-de-reprocessamento-de.md) →
