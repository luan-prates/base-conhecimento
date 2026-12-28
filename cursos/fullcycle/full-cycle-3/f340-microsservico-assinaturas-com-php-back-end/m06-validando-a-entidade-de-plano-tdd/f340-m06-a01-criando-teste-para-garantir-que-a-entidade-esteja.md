---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Validando a Entidade de Plano + TDD"
aula: 1
titulo: "Criando teste para garantir que a entidade esteja validada"
duracao: "05:08"
status: transcrita
conteudo_id: 12776
video_id: "689a35a3-eed1-480b-a5be-498a23ec709c"
temas: []
---

# Criando teste para garantir que a entidade esteja validada

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Validando a Entidade de Plano + TDD](f340-m06-validando-a-entidade-de-plano-tdd.md)

← [Validar string nula ou quantidade máxima](../m05-validacao-do-dominio/f340-m05-a07-validar-string-nula-ou-quantidade-maxima.md) · [Garantir que a entidade esteja validada](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a02-garantir-que-a-entidade-esteja-validada.md) →

## Transcrição

**[00:00]** Então vamos lá, nossa próxima etapa nesse módulo aqui, nesse capítulo, é justamente agora é fazer nossa entidade se auto-validar, isso é algo bem importante, depois a gente vai adicionar comportamento para deixar ela menos anêmica possível, mas basicamente o que a gente tem que fazer? Toda vez que a gente criar essa entidade, alterar, fazer qualquer operação com a entidade, ela precisa estar sempre com o estado válido, ou seja, no caso aqui da nossa entidade plano, o nome tem que ter a quantidade de caracteres, a descrição e eventuais outras validações que precisa, isso é um ponto bem importante que precisa ser validado, existem várias estratégias de validação, existe aquela de left, right, onde left está certo e right está errado, aliás, ao contrário, enfim, tem esse tipo de validação, tem outros padrões também e aqui a gente vai utilizar um padrão mais simples, pelo menos por enquanto vai atender muito bem, então vamos lá trabalhar nisso, então a primeira coisa que a gente vai fazer é começar, obviamente, pelos testes, então aqui nos testes, o que que a gente vai fazer?

**[01:05]** Vou achar aqui o nosso teste do nosso domenio, aqui a gente pode começar um novo teste, pode chamar de teste, de it, tanto faz, como nesse arquivo a gente utilizou teste, it, vamos manter o mesmo padrão, e aqui a gente vai falar, show, shows, exception, quando, name, errado, ou seja, o nome for menos que dois caracteres, aqui a gente passa a nossa pausa, beleza, então vamos validar aqui, então o que que eu vou fazer?

**[01:53]** Vamos criar aqui, a gente já criou uma entidade aqui em cima, dessa forma aqui, aqui eu vou criar uma nova entidade, new plan, a nossa entidade, o que que eu vou informar? Eu vou informar aqui, deixar bem declarativo, para o parâmetro name, um nome com um caractere chamado a, a description eu vou informar corretamente, description, só para passar, vamos fazer aqui o valor que eu coloco, beleza, o que que acontece? Isso aqui não vai gerar uma exception, deveria, então se eu rodo aqui, não tendo uma acertão, não estourou uma exception, e não vai acontecer nada, vai falar simplesmente que vai dar um warning falando que a gente não colocou um teste, ok, agora a gente vai fazer aqui, shows, e aqui a gente fala que tipo de exception que a gente espera, então eu espero que você tenha aquele it validation exception, então eu espero que você estoure aquela exception, e eu poderia inclusive passar qual a mensagem que eu espero que ele estoure, certo, essa é uma das formas de validar, acho super válido, acho até melhor, por ora eu vou comentar aqui só para mostrar outra alternativa, embora não seja a melhor, você faz um try catch, vamos fazer aqui um try, se a gente fazer isso, se estourar uma exception, aqui a gente pega uma exception, e aqui eu espero que é a exceção, então faço aqui um expect, pega o que que a gente deu de retorno, a nossa exception, sub instance, uma instância de, aí eu farei

**[03:43]** isso aqui, isso aqui seria um caminho possível de validação, porém particularmente prefiro utilizar, óbvio, o que o patch nos entrega aqui, fica muito mais enxuto, convenhamos, maravilha, então isso aqui vai falhar, porque não a gente vai estourar essa exception, então se eu venho aqui ó, passar meu container, meu container não está rodando, deixa eu subir aqui meus containers, docker compose up, agora sim, pronto, eu rodo então nosso composer test, veja que falhou, justamente porque não estourou a nossa exception, a gente está esperando a exception não estourou, e porque que não estourou essa exception?

**[04:44]** justamente porque a gente não validou, então o que que a gente tem que fazer, vou deixar isso para a próxima aula, só para ficar bem diversificado, bem separadinho aqui os pontos, mas o que que a gente tem que fazer na próxima aula? Justamente estourar essa exception, utilizar nossa validação, para estourar a exception quando não atender os critérios que a gente precisa, é isso aí, e bora continuar.

---

← [Validar string nula ou quantidade máxima](../m05-validacao-do-dominio/f340-m05-a07-validar-string-nula-ou-quantidade-maxima.md) · [Garantir que a entidade esteja validada](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a02-garantir-que-a-entidade-esteja-validada.md) →
