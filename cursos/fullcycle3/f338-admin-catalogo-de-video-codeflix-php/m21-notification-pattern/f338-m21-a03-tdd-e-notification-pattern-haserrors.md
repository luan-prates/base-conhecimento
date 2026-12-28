---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Notification Pattern"
aula: 3
titulo: "TDD e notification pattern haserrors"
duracao: "03:47"
status: transcrita
conteudo_id: 8358
video_id: "08bf8d00-b9c2-4d4d-b95b-be64e5cf1aa5"
temas: []
---

# TDD e notification pattern haserrors

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Notification Pattern](f338-m21-notification-pattern.md)

← [TDD e notification pattern](../m21-notification-pattern/f338-m21-a02-tdd-e-notification-pattern.md) · [TDD e notification pattern get messages](../m21-notification-pattern/f338-m21-a04-tdd-e-notification-pattern-get-messages.md) →

## Transcrição

**[00:00]** Continuando o trabalho no nosso Notificator ou Partner, qual que é a próxima coisa que a gente tem que fazer aqui? É justamente verificar se existem erros. Eu até poderia fazer essa verificação através do nosso GetErrors, mas é interessante como a gente tem o Partner lá certinho, bonitinho, que retorna e que empilha todos os erros pra gente, eu posso ter um método nele que já verifica se tem erros ou não. Porque se tiver isso aí eu pego os erros e faço o que tiver que fazer. Inclusive a gente vai fazer isso. Então, vou criar um novo teste aqui, antes de fazer essa implementação, que é justamente pra fazer isso. Então public function testSError, pra verificar se existe um erro, os SErrors, se existem erros lá, um ou mais erros.

**[00:45]** Então eu crio novamente a instância desse class, e aqui eu faço Notification, vou chamar o método SErrors, que era pra dar erro, mas enfim. Então esse SErrors basicamente vai retornar um boolean, true ou false. Então por exemplo, aqui nesse caso, como eu não tornei nenhum erro, ele vai retornar a falsa. Nesse caso eu até valeria trabalhar com o DataProviders, mas enfim, dificultaria de entender e explicar isso. Então eu vou dar uma variável pra imaginar isso, SErrors, então nesse caso ele vai retornar a falsa, porque não tem erros. Então, this.assec.false, que passa aqui o SErrors, e retorna a falsa.

**[01:35]** Se eu rodo aqui, obviamente vai falhar, e tem que falhar mesmo, porque a gente não tem nossos SErrors. E é bem simples fazer isso. Eu já terminei de retornar um boolean, então eu faço um bool, vou deixar bem definido, e pra verificar se tem erro ou não, bastante simples eu enxergo nossos erros, e eu verifico a quantidade. A quantidade de true era igual a zero, então se for igual a zero, vai retornar a falsa. Só isso. Volto aqui, rodo de novo, ainda tá falhando, retornei o true, vou ver depois o que é. Vou ver de erro aqui, count, tem que ser igual a zero, count aqui, vou dar um dump aqui pra ver, o dado tem que ser lá no test, eu vou dar um dd mesmo, só pra gente ver se tem erro, count errors.

**[02:33]** Rodo aqui de novo, e tá zero, tá certo. Eu fiz três iguais, já tá verificando o tipo também. Na verdade maior do que zero, se for maior do que zero, aí sim, erro de lógica, erro primário. E agora sim, se tiver mais erros do que zero, ou seja, é porque tem erro, a gente respondeu o método. Aqui de novo, maravilha. Agora eu vou usar um novo cenário, posso ver o próprio método aqui mesmo, agora vou criar um novo erro, vou copiar aqui onde a gente criou o novo erro, e agora eu faço um assertTrue, porque tem erros agora.

**[03:20]** De novo aqui, errors, vamos verificar de novo se tem erros, se tiver retornado é true, ou seja, vai retornar direto. Eu faço um assertTrue, perfeito. Rodo de novo, e continuo passando da mesma forma, então veja que esse método aqui que a gente acabou de definir está certinho.

---

← [TDD e notification pattern](../m21-notification-pattern/f338-m21-a02-tdd-e-notification-pattern.md) · [TDD e notification pattern get messages](../m21-notification-pattern/f338-m21-a04-tdd-e-notification-pattern-get-messages.md) →
