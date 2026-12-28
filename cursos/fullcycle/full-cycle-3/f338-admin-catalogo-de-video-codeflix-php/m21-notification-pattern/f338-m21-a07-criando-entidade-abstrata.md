---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Notification Pattern"
aula: 7
titulo: "Criando entidade abstrata"
duracao: "05:11"
status: transcrita
conteudo_id: 8362
video_id: "0de4bc6d-191f-4b14-995b-fb8f37a187cf"
temas: []
---

# Criando entidade abstrata

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Notification Pattern](f338-m21-notification-pattern.md)

← [Utilizando notification pattern na entidade de vídeos](../m21-notification-pattern/f338-m21-a06-utilizando-notification-pattern-na-entidade-de.md) · [Criando exception personalizada do notification pattern](../m21-notification-pattern/f338-m21-a08-criando-exception-personalizada-do-notification.md) →

## Transcrição

**[00:00]** Se a gente olhar a nossa validação aqui hoje, se você concorda comigo que não ficou legal a gente fazer esse nil aqui dentro, o que a gente pode fazer, e é interessante pra toda vez que você for trabalhar com Notification Pattern, a gente pode criar uma entidade genérica e fazer a nossa entidade, no caso a entidade de vídeo, estender essa entidade genérica, logo ela vai ser uma entidade genérica também, e no construtor dela, eu faço isso daqui, de forma que vai ficar automático esse processo, na prática como vai funcionar, vou abrir a nossa entidade, vou criar aqui uma entidade chamada Entity, .php, defini o name space dela, o nome dela vai ser Entity, e o que ela muda também, eu vou colocá-la como substrata, pra nunca criar um instance direto dela, e qual que é o ponto, agora bem aqui no nosso vídeo, ele vai estender a nossa substrata, Entity, não precisa importar porque tá no mesmo name space, beleza, feito isso, e no construtor eu faço esse processo, ou seja, eu crio este new Notification, vou criar aqui um construtor, construct, no construtor eu faço isso, uma vez que eu fiz isso, vou importar aqui o nosso Notification pra cá, cuidado

**[01:41]** pra importar sempre o nome space correto, o nosso Notification padrão é correto, então vou criar esse cara aqui como atributo, vou criar essa propriedade aqui, o text, pra ter acesso nas classes que eu estendei dela, chamado Notification, e o que eu faço disso, Notification recebe new Notification, beleza, por hora é isso que eu preciso, então aqui, o que que eu tenho que fazer, eu faço this Notification, mas eu tenho uns pontinhos que a gente tem que verificar ainda, se eu rodar vai dar erro, porque eu defini no construtor da parent, mas eu não chamei o construtor da nossa ClassPy, é justamente o nosso Entity, que estende, então quando tiver Notification dessa forma, eu coloco this Notification, beleza, vou rodar aqui o teste novo, falhou, obviamente porque não tem esse cara, ou seja, não tem acesso a esse Entity, então o que a gente faz, vou dar um erro aqui, vou lá no construtor, no construtor do vídeo, erro new Notification, o que que eu tenho que fazer, porque o meu construtor é da ClassParent, que cria justamente as instâncias de Notification, então, para o nosso Notification não ser vazio, por isso que eu estou dando erro aqui, porque é um valor NULL, que nunca a gente fez pra Notification, então pra ele não ser vazio, eu tenho que

**[03:22]** chamar o parent, no parent eu chamo o construtor da ClassPy, que é justamente a nossa Entity, beleza, deixa eu conferir aqui por que ainda continua dando erro, pelo próprio VS Code que fez zoado, vou rodar aqui o teste de novo, e está passando certinho, então, esse é o grande ponto, e a gente vai precisar dessa Entity aqui justamente para trabalhar com os próximos pontos que eu vou mostrar mais adiante, e como a gente criou também essa Entity genérica aqui, que as nossas outras Entities podem encender dela, logo, esse Crate aqui, esse Crate Magic Crate, eu posso pegar todo esse conteúdo dela aqui, CTRL C, trago pra cá, faz até mais sentido, são recursos genéricos, trouxe pra cá, e agora esse nosso vídeo aqui não precisa mais utilizar essa Crate, vou voltar aqui nos nossos testes, vou dar todos os nossos testes para o nosso Video Index Test, eu dei todos os testes, passando certinho, é exatamente o que a gente precisa, esse ponto de criar uma Entity genérica, ele vai ser extremamente importante para quando depois a gente for fazer uma validação mais avançada, porque essa mesma validação eu vou poder utilizar ela tanto para uma Entity de vídeo, para uma Entity de, por exemplo, de Cast Member, de categoria, e eventualmente

**[05:03]** outros domínios, ou seja, outros agregados que a gente tenha no nosso projeto. Então é isso aí, e bora para a nossa próxima aula.

---

← [Utilizando notification pattern na entidade de vídeos](../m21-notification-pattern/f338-m21-a06-utilizando-notification-pattern-na-entidade-de.md) · [Criando exception personalizada do notification pattern](../m21-notification-pattern/f338-m21-a08-criando-exception-personalizada-do-notification.md) →
