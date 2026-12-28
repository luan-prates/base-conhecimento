---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Validando a Entidade de Plano + TDD"
aula: 2
titulo: "Garantir que a entidade esteja validada"
duracao: "05:34"
status: transcrita
conteudo_id: 12777
video_id: "ef05208d-6c29-46b4-83c7-564504fcb6a3"
temas: []
---

# Garantir que a entidade esteja validada

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Validando a Entidade de Plano + TDD](f340-m06-validando-a-entidade-de-plano-tdd.md)

← [Criando teste para garantir que a entidade esteja validada](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a01-criando-teste-para-garantir-que-a-entidade-esteja.md) · [TDD validando a description da entidade](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a03-tdd-validando-a-description-da-entidade.md) →

## Transcrição

**[00:00]** Beleza, então a gente está na nossa etapa read, onde o nosso teste falha, seguindo aqui o nosso ciclo do TDD, e agora a gente vai fazer então passar. Aqui no passar, eu poderia simplesmente instalar a exception por qualquer motivo, já faria passar, mas não funcionaria da forma correta, então a gente já vai fazer a implementação real. Para isso, aqui no construtor, eu vou chamar um método que eu vou criar aqui, é importante que esse método seja privado, chamado por exemplo, validate, validator, tanto faz o nome. Eu vou retornar void, aqui no construtor, ou toda vez que tiver uma operação do nosso domínio, ele tem que chamar esse validator, então diz, validate, tanto faz o nome que você quiser chamar.

**[00:47]** Beleza, ele vai validar, e basicamente esse cara aqui, esse validate, o objetivo dele é justamente, vou colocar um function, é justamente validar essa entidade, então para isso a gente tem aqui o nosso domain validator, e ele tem várias validações, por exemplo, uma classe que não pode ser nulo, um strMaxLength, então por exemplo, eu ia ficar se o valor informado para nome é nulo, no caso nunca vai ser nulo, porque a gente definiu que tem que ser string, então no momento de utilizar a própria classe, já daria uma excepção, então o que a gente pode fazer aqui, utilizar aquela strMaxLength, por enquanto vamos utilizar aquela minLength, que é o que a gente passou ali, então a quantidade de minuas de caractere, que é o que eu vou validar, então eu pego o nosso name, aí eu posso mudar aqui os valores, o length de full é 3, poderia mudar, e eu poderia passar uma mensagem de exception personalizada, só isso aqui já está o suficiente para a gente, lembrando que a gente pode personalizar tudo isso.

**[01:57]** Beleza, então isso aqui agora já tem que passar o nosso teste, a gente fez tudo certo aqui, vamos ver, olha só, já estourou a exception, exatamente como eu queria, e aqui na exception a gente poderia inclusive validar a mensagem, para verificar se realmente está validando o name, então aqui por exemplo, qual é a excepção que ele retorna aqui quando utiliza esse minLength, no caso ele retorna uma excepção de full, que é essa daqui, eu posso até copiar essa mensagem aqui, só para ser certinho, e aqui eu passo a mensagem que a gente espera, aqui é a quantidade, entre pelo menos 3 caracteres, a mensagem eu não vejo tanta necessidade assim de validar, porque diretamente isso aqui já é validado justamente lá no nosso Domain Validator teste, que a gente fez uma validação para o próprio validator, um teste para o próprio validator, beleza, então veja que esse aqui já funcionou, muito bem.

**[02:55]** Então agora, vamos validar um segundo cenário, vou duplicar esse teste aqui, nesse segundo eu não vou validar a mensagem, não vejo necessidade assim, certo, esse cara tem que retornar uma excepção quando o name is wrong, não for mais que 2, 5 caracteres, acho que essa é a quantidade que a gente definiu ali, então agora no name aqui, a gente vai pegar aqui o nosso faker, a gente já fez isso, o que a gente fez aqui ó, então teste, onde nós fizemos isso, a gente tem um faker, vou copiar aqui da nossa vector, só para adiantar, importar o nosso vector, aqui do faker, beleza, create, ele vai criar aqui um conjunto de palavras com mais de 2, 5 caracteres, ou seja, vai ultrapassar bastante o que a gente precisa ali, vou chamar esse cara de name, eu passo o nosso name, e ele tem que retornar uma excepção, aí poderia até verificar a mensagem também, se a mensagem está certinha, então por exemplo vamos pegar a mensagem aqui ó, eu pego lá o nosso domain validator, a gente poderia fazer um bump ali também, do que que retorna, no caso aqui do maxlength, aí vai retornar essa mensagem, o zoom aqui ficou bem grande, deixa eu diminuir um pouco o zoom, eu passo

**[04:42]** 2, 5, 5, lembrando que tudo isso é personalizado, então isso aqui não vai estourar a excepção, porque a gente não validou para maxlength, então se eu venho aqui ó, ele tem que falhar, assim eu espero, ó falhou, muito bem, falhou, e agora eu vou fazer passar, para passar, aí eu venho aqui ó, e utilizo o nosso str.min.length, opa, maxlength, deixando aqui os valores de full, lembrando que tudo isso posso personalizar, a quantidade de caracteres, a mensagem de excepção e etc, se eu volto de novo, agora tem que passar, é isso aí, então veja que a gente já conseguiu agora que é uma entidade que não é tua anêmica, ou seja, ela já está validando.

---

← [Criando teste para garantir que a entidade esteja validada](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a01-criando-teste-para-garantir-que-a-entidade-esteja.md) · [TDD validando a description da entidade](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a03-tdd-validando-a-description-da-entidade.md) →
