---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Domain category"
aula: 12
titulo: "Tdd e validar a entidade"
duracao: "08:19"
status: transcrita
conteudo_id: 10820
video_id: "d07a7d9c-4b0b-4dd4-ac8e-b4da55b9a947"
temas: []
---

# Tdd e validar a entidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Domain category](f339-m05-domain-category.md)

← [Tdd e domain validation com validação de string](../m05-domain-category/f339-m05-a11-tdd-e-domain-validation-com-validacao-de-string.md) · [Tdd ativar e desativar a entidade](../m05-domain-category/f339-m05-a13-tdd-ativar-e-desativar-a-entidade.md) →

## Transcrição

**[00:00]** A forma como o nosso projeto é implementado até o momento, se eu crio, por exemplo, uma entidade de categoria com uma quantidade inválida de nome, por exemplo, de descrição e etc, ele vai aceitar. Então, pensando no conceito de Domain Drive Design, essa entidade jamais poderia ser criada de forma inválida. Então, ela tem a autorresponsabilidade de se validar, para justamente isso que deixa ela não ser anêmica, então isso é um ponto extremamente importante que o nosso projeto ainda não tem. Então, nós já criamos a nossa Clash Validator, que eu posso utilizar ela, não só posso, mas eu vou, e agora a gente tem que validar esses cenários. Então, deixa eu pegar aqui o nosso teste para a nossa entidade, inspeçor alguns cenários aqui, e agora eu vou testar um outro cenário, ele é bem importante, é o que nós vamos trabalhar agora.

**[00:49]** O nosso teste, show exception, ele precisa lançar uma excepção, if name is invalid. Então, se o nome for inválido, ela precisa lançar uma exceção, ou seja, o que é um nome inválido? Então, eu quero que tenha no mínimo 255 caracteres, aliás, eu quero que tenha no mínimo 2 caracteres, no máximo 255, enfim.

**[01:39]** Então, eu quero essas validações. Isso daqui deveria lançar uma excepção, porque o estado dessa entidade está inválido, essa entidade não está correta. Então, o que eu espero? Eu espero um close e lanço a excepção, essa excepção tem que ser justamente do tipo, a gente já tem essa excepção, enter validation exception, eu nem preciso validar a mensagem, porque a gente já tem os testes específicos da validação que já garantem essas mensagens também. Então, é uma mensagem que pra mim, nesse momento, tanto faz. Se eu boto aqui, não vai passar, e não tem que passar mesmo, porque não lançou a excepção que a gente precisa, significa que o estado desse cara aqui está inválido, então não lançou a excepção que eu precisava, que é essa daqui. Então, eu venho aqui nessa nossa categoria e vamos trabalhar, finalmente, a validação, que é o conceito mais importante até então.

**[02:31]** Então, a gente quer esse cara como privado, private, cuidado, tem que ser privado, porque se não depois ele falha outros testes, quando eu for marcar essa class, tudo mais, então tem que ser privado, private function, vamos criar aqui o nosso validator, validate, tanto faz. O que é o objetivo dela? A validação tem que passar por esse cara aqui, no nosso construtor, talvez seja um objeto da nossa class, então o nosso validate, mod validate, que é o melhor, a gente quer que eu estou validando a própria class, então validate, e como que a gente valida então? Nós já criamos uma estrutura de validação, que é o nosso domain validation, e aqui nós temos algumas opções de validação, por exemplo, a quantidade mínima, máxima, a quantidade mínima do nosso name, aqui eu passo o value, então qual que é o value?

**[03:26]** Então eu pego, diz, name, e eu deixo a quantidade mínima, então no caso eu vou deixar o default, 3, está ótimo. Qual é a nossa validação? Vou pegar aqui, o exterm, max, então vou falar que a quantidade máxima de caracteres do nome tem que ser, eu passo o value, do name, aí, então eu estou garantindo a quantidade mínima, a quantidade máxima, e por último, eu vou validar também a nossa descrição, a nossa description, vou utilizar aquela outra validação, que é o nosso exterm can, no, ou seja, ela pode ser no, mas se formar, tem a quantidade máxima, então eu pego aqui a nossa description, eu passo no, beleza, tem que dar certo, mas se eu passo a quantidade de caracteres, aí eu vou falar que a quantidade máxima de caracteres vai ser 1000 caracteres, está ótimo para a minha descrição, ou 10.000, quanto você quiser.

**[04:23]** Então, beleza, isso aqui eu já estou validando a minha entidade, já não é uma entidade anêmica ou mais, porque agora a gente adicionou uma validação. Rodei? Passou. Por quê? Porque, obviamente, estourou a nossa exception, e é assim que tem que ser, porque agora a gente não cria mais uma entidade em um estado inválido. Passo um passo agora, vamos validar aqui, a nossa, aí eu poderia ficar só testando a quantidade mínima, máxima, então, Validation Is Name Invalid, vamos chamar aqui de Invalid Mean. Veja aqui, na verdade, primeiro a gente testou a quantidade mínima, agora que eu vou testar a quantidade máxima, vamos para o máximo aqui, a gente pode pegar aquela factor, vamos chamar aqui de Name, e vai receber a nossa factor, vamos pegar lá a nossa figure, create, vamos ver se importa essa factor, create, eu vou criar uma sentença, com, por exemplo, 400 caracteres, a quantidade máxima é 255, ele já não pode aceitar, porque o nome aqui está com uma quantidade de caracteres realmente abusiva.

**[05:46]** Então, apenas um, posso deixar assim, beleza, vamos rodar isso aqui, passou também, legal. Então, próximo cenário, agora vamos acessar a nossa description, onde a gente testou o nome com o mínimo e o máximo, ambos estouraram, poderia testar a mensagem também, mas não entra em critério aqui. Agora vamos testar Description Invalid, então aqui é Description, se eu passo NULL, está funcionando normal, beleza, está funcionando certinho, mas agora, eu vou passar aqui, Description com uma quantidade de caracteres inválida, vou passar aqui, vou gerar um, o nome eu vou passar Valid, o nome vai ter que ser ValidName, e aqui eu vou criar uma Description, a quantidade que a gente deixou lá, a quantidade máxima de caracteres, foi 1000, então aqui eu vou passar 4000 caracteres, e ele tem que estourar uma exception, porque o nosso nome aqui está correto, então se eu fizer isso aqui, ele vai falhar, porque não vai estourar a exception, porque meu name está ok, o nome aqui está ok, veja que vai falhar, tem que falhar mesmo, porque não estourou a exception, porque o nome está ok, e agora se eu passo uma Description Invalid, ele vai estourar a exception, maravilha, então todos os nossos testes aqui passaram com sucesso.

**[07:27]** Então, com isso, a gente conseguiu fechar também, e garantir que a nossa entidade está sim sendo validada, e se eventualmente eu passar algum valor que está incorreto, ela vai estourar uma exception, assim que tem que ser. Os outros aqui eu não preciso testar, por exemplo, o boolean, boolean é true ou false, então não tem o que validar, eu posso validar o comportamento, a gente vai fazer isso também, o dateTime, a mesma coisa, o id, a própria tipagem que a gente trabalhou aqui, a tipagem bem rica inclusive, aqui com o ValueObject e tudo mais, já garante os demais comportamentos, no geral então, o que a gente precisava validar, que pode ter quantidade de caracteres, que pode quebrar e criar a entidade num estado inválido, era o name e a description, e com isso a gente já fez essa garantia e essa amarração também, então é isso aí, e bora para a nossa próxima aula.

---

← [Tdd e domain validation com validação de string](../m05-domain-category/f339-m05-a11-tdd-e-domain-validation-com-validacao-de-string.md) · [Tdd ativar e desativar a entidade](../m05-domain-category/f339-m05-a13-tdd-ativar-e-desativar-a-entidade.md) →
