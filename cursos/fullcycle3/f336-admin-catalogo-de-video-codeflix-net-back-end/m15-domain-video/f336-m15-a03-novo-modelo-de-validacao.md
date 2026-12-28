---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 3
titulo: "Novo modelo de validação"
duracao: "04:39"
status: transcrita
conteudo_id: 9206
video_id: "806e9419-4411-44b6-bb85-0ec1a00ced8f"
temas: []
---

# Novo modelo de validação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Sobre a entidade e raiz de agregação Video](../m15-domain-video/f336-m15-a02-sobre-a-entidade-e-raiz-de-agregacao-video.md) · [Sobre os eventos e o RabbitMQ](../m15-domain-video/f336-m15-a04-sobre-os-eventos-e-o-rabbitmq.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na taula que a gente vai falar um pouquinho aí sobre a nossa validação, né? Até então, as nossas validações ali têm sido bem simples, até. E aí a gente está conseguindo fazê-las na própria entidade, né? Que é, conforme a gente já vem falando, né? A própria entidade ali, a raiz de agregação. Na verdade, o agregado, né? Ele tem que saber se validar, validar suas constraints, suas invariantes. Saber manter o seu estado válido, né? E a gente vai falando bastante. E aí, para a gente mostrar várias maneiras de fazer essa validação, né? A gente vai trazer, nesse capítulo, uma outra maneira de fazer a validação também, né? Do estado da entidade em raiz de agregação ali. Que é a Deferred Validation, né? Que, Deferred Validation ali, que o Val Varno, que ele traz no livro dele aqui, implementando o DDB da capa vermelha, né?

**[00:50]** Ele fala bastante, esse conceito veio do Ward Cunningham, que tem um artigo ou livro ali que referente a checagem de estado de entidades e atributos, né? De entidades. E aí, ele traz esse carinha, Deferred Validation. E o que é o Deferred Validation? A gente já sabe aqui que a nossa entidade tem que sempre estar em um estado válido, né? Isso aí a gente vai seguir assim. Porém, o próprio Val Varno, ele traz aqui falando que, poxa, mas às vezes a validação é tão complexa e ela muda tanto que ela muda em ritmo diferente da própria entidade. E ela acaba tendo uma lógica muito forte, né? Ela acaba, às vezes a entidade acaba que, a entidade fica sobrecarregada de responsabilidade, pela responsabilidade de ter que validar toda aquela lógica e saber todo aquele processo.

**[01:38]** Por mais que seja a lógica de validação da própria entidade. Então, o que ele propõe aqui, o que é proposto pelo Ward Cunningham, é criar uma classe de validação daquela entidade. Por exemplo, a gente vai ter um vídeo e a gente vai ter uma classe ali que vai validar o vídeo. E, além disso, a gente vai falar um pouco mais na hora que chegar na parte da validação. A gente vai ter também uma outra classe ali, que é o Validation Handler, pra gente lidar. A gente vai trazer também o conceito de Notification também. Então, a gente não vai acabar não dando uma exception por cada erro. A gente vai acabar trazendo ali e dando um erro aonde ele carrega a notificação de todos os erros que ocorreram, né? Através de um Validation Handler. Enfim, falando aqui mais, pra gente se preparar, porque vai ser bem bacana. A gente vai trazer esse novo conceito, nova maneira de validar as suas entidades de raiz de agregação, que é essa Deferred Validation, onde eu tenho uma classe, né?

**[02:29]** Uma classe diferente da minha entidade, que dentro da minha entidade eu vou acabar estanciando essa classe. Aí você pode falar, poxa, mas eu vou estanciar, então eu vou ter um acoplamento. E sim, vai acabar acontecendo um acoplamento, porque a minha entidade tem um acoplamento com a validação dela, né? Então, não é um acoplamento ruim aqui. É um acoplamento que realmente tem que existir, né? Ela realmente precisa se validar ali, então ela precisa saber quem valida ela. E a não ser que a gente sempre separasse esse cara, aí eu conseguiria criar entidades com valor estado inválido. Então, acabaria que aí eu perderia o meu Always Valid domain, que é um conceito que a gente segue de nunca ter uma entidade inválida trafegando ali no meu processo, né? Por exemplo, se uma entidade ficar inválida, automaticamente vai ser gerado um erro.

**[03:17]** Então, eu tenho certeza que se uma entidade está ali, é porque ela é válida, né? Isso já foi validado antes, eu não preciso ficar validando em todo o processo que eu for fazer. Então, a gente vai trazer esse novo conceito aí, esse novo jeito de validar a entidade, fazer Forward Validation, onde eu quebro, né, eu vou ter a minha entidade, que ela vai carregar ali o seu estado, porém eu vou ter a validação em uma classe que é a classe de validação, né? E eu também vou trazer um Validation Handle aí pra gente fazer toda a parte de Notifications ali também. Vai ser bem legal, só trazendo uma apanhada aqui pra gente já falando aí, pra gente já se preparando aí que a validação vai ser um pouco diferente. E esse é o objetivo aqui, né? É mostrar N maneiras de fazer. Então, a gente vai trazer essa validação diferente do que a gente já tem feito até agora. O que a gente já tem feito até agora tá dando super certo também. Então, cabe a você verificar esse novo modelo de fazer a validação, o modelo que a gente já tem feito, e pra cada domínio ali, pra cada entidade você decidir, né?

**[04:07]** Entre um e outro. Um é mais simples, o outro é um pouco mais complexo, porém o outro desacopla ali um pouco a entidade, a gente não precisa mais saber como ela se valida, isso em alguns cenários pode ser muito bom. Beleza? Mas bom, queria trazer isso aí pra vocês, que a gente vai seguir, e vai seguir bem, bem especificamente o que o Valgar não traz ali no Deferred Validation, inclusive aconselho vocês a lerem esse capítulo aí. E bom, é isso nessa aula, só pra trazer um pouco aí do que a gente vai fazer diferente nesse capítulo, e até a próxima aula então. Abração. Valeu!

---

← [Sobre a entidade e raiz de agregação Video](../m15-domain-video/f336-m15-a02-sobre-a-entidade-e-raiz-de-agregacao-video.md) · [Sobre os eventos e o RabbitMQ](../m15-domain-video/f336-m15-a04-sobre-os-eventos-e-o-rabbitmq.md) →
