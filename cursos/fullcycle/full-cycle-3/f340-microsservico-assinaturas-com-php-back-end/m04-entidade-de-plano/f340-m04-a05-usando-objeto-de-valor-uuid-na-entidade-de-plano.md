---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Entidade de Plano"
aula: 5
titulo: "Usando objeto de valor uuid na entidade de plano"
duracao: "05:47"
status: parcial
conteudo_id: 12767
video_id: "5c66d61b-da35-4faf-94ba-baf2d259918a"
temas: []
---

# Usando objeto de valor uuid na entidade de plano

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Entidade de Plano](f340-m04-entidade-de-plano.md)

← [Testando o objeto de valor uuid](../m04-entidade-de-plano/f340-m04-a04-testando-o-objeto-de-valor-uuid.md) · [Validando uuid na entidade de plano](../m04-entidade-de-plano/f340-m04-a06-validando-uuid-na-entidade-de-plano.md) →

## Transcrição

> A legenda da plataforma termina em 04:26 de 05:47. O restante está pendente.

**[00:00]** Então agora que a gente criou nosso objeto de valor UUID, nosso próximo passo é obviamente utilizá-lo. Então a gente vai vir aqui na nossa entidade de plano aqui em vez de agora ser simplesmente uma string, que um objeto de valor não é string, agora ele vai ser no tipo UUID, justamente que é do nosso objeto de valor. Beleza. O ponto importante nesse UUID aqui é que eu vou deixar ele ser opcional, pode ou não formar ele, vou deixar que o valor de for de NULL. Por que isso que é importante? Por exemplo, acabei de criar um objeto dessa nossa entidade, ele vai lá e cria um novo UUID, essa é a ideia. Mas eventualmente se eu tenho essa entidade, que eu já peguei ela do banco de dados, não é o que a gente peça agora, mas enfim, eu já tenho os dados dessa entidade, eu vou simplesmente criar o objeto dela com dados existentes, então eu já vou ter esse UUID.

**[00:49]** Então nesse caso eu vou passar o UUID pra ela. Então essa dinâmica a gente tem que trabalhar. Então o que a gente pode fazer aqui? Se, vou fazer aqui, a disID recebe. Se isso passa um valor, então disID, no caso se passa um valor, o valor já vai ser o UUID, então esse valor já vai ser validado, ele só aceita o UUID. Se for receber o próprio UUID, beleza. Se não receber o valor é NULL, se o valor for NULL, aí eu posso criar um novo UUID. Então faço o UUID random. Então basicamente essa é a dinâmica. Só isso daqui já resolve pra gente. Nossos testes já vai quebrar. Vamos ver aqui, que vai quebrar. Maravilha. E tem que quebrar mesmo, porque a gente passou um string.

**[01:37]** Mas, ali agora espera um UUID, a gente já marrou aqui o tipo. Vamos trabalhar essa dinâmica. Vamos lá no nosso teste. Vamos lá, teste. Beleza, vejo que aqui já está dando erro, tem que dar erro mesmo. Pra isso daqui funcionar, eu posso utilizar o meu objeto de valor. Vai gerar esse valor aqui, o id. Vou gerar ele aqui em cima. id recebe o id. Vendo? Já converto aqui pra string, pegar apenas o valor. E que eu passe ele.

**[02:25]** Beleza, nesse primeiro caso aqui, deu erro. Ah tá, porque ele espera um objeto de valor, não precisa converter pra string. Posso passar assim direto. E já vai dar certo então. Se eu rodo aqui agora, já volta a passar. Assim eu espero. Opa! Falhou. Vamos ver por que. Deixa eu ver se eu passei mais algum lugar com... Ah tá, porque aqui eu estou esperando que seja... No meu caso aqui, eu estou esperando que isso seja justamente um idValue. Mas o valor aqui, vai ser coerente com esse daqui. Passar um cache aqui, string. Me expect que foi errado. Agora sim. Eu espero que ele retorne o próprio id.

**[03:12]** Olha, ainda está dando erro. Vou ver que é justamente neste. Ah, ainda tem um outro aqui. Esse aqui também. Então nesse daqui, eu espero que ele me retorne isso. Esse é o valor string, ele retorna o próprio objeto de id. Tem uma falha ainda, deixa eu ver em qual. Me expect que aqui tem que ser string. Já não é string mais. Agora ele tem que ser instanceOf. O id tem que ser instanceOf de id. O nosso objeto de valor. Esse aqui tem que ser string, tá certo? Agora sim. Veja que conforme a gente trabalha com TDE, a gente tem que refatorar muita coisa conforme vai mudando.

**[04:00]** Classe ou interface não existe. Neste aqui. Beleza, porque aqui nesse plan id, ele me retorna justamente o new id. Aqui eu nem preciso, na verdade, nem validar. Se eu pego o id, a gente pode até debugar isso aqui, para verificar o que tem. Aqui já tem o novo id.

---

← [Testando o objeto de valor uuid](../m04-entidade-de-plano/f340-m04-a04-testando-o-objeto-de-valor-uuid.md) · [Validando uuid na entidade de plano](../m04-entidade-de-plano/f340-m04-a06-validando-uuid-na-entidade-de-plano.md) →
