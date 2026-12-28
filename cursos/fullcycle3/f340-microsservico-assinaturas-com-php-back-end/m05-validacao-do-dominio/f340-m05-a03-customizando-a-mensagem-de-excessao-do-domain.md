---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Validação do Domínio"
aula: 3
titulo: "Customizando a mensagem de excessão do domain validator"
duracao: "04:27"
status: transcrita
conteudo_id: 12771
video_id: "6a93d52a-e149-41ff-a05c-ac4fa32b0c99"
temas: []
---

# Customizando a mensagem de excessão do domain validator

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Validação do Domínio](f340-m05-validacao-do-dominio.md)

← [Criando um domain exception com tdd](../m05-validacao-do-dominio/f340-m05-a02-criando-um-domain-exception-com-tdd.md) · [Customizando a quantidade de caracteres de excessão do domain validator](../m05-validacao-do-dominio/f340-m05-a04-customizando-a-quantidade-de-caracteres-de.md) →

## Transcrição

**[00:00]** Então continuando aqui, o que a gente tem que fazer agora? Corrigir aquele ponto de problema que deu justamente na mensagem aqui. Por exemplo, se eu passo aqui, a mensagem é indiferente. Eu espero, então quero validar a mensagem também. Perceba que eu posso validar a mensagem, ou seja, a exception, eu posso validar a mensagem e eu posso validar inclusive o code que foi lançado. É possível a gente validar tudo isso aqui no teste. Simplesmente isso e restringir com a mensagem está ok. Escritoricamente deveria dar erro. Vamos ver isso aqui. Está passando. Por que está passando? Perceba que o nome dessa classe que a gente tem fechado ela com EntityValidation, está aqui também com EntityValidation, porém aqui o nome do arquivo é EntityValidationException. Então, está errado. Se a gente investe um trycatch aqui, por exemplo, eu conseguiria pegar qual que é esse erro. Ia falar justamente que essa classe que a gente tentou utilizar não foi encontrada. Realmente não foi e o erro nem é esse. Está dando uma exception não especificamente esse, mas está dando uma exception. Quebrou aqui meus testes e aqui também. Então, EntityValidationException.

**[01:13]** Vou corrigir a implementação. Vou corrigir aqui o teste também. Perfeito. Agora eu espero que falhe. E falhou. Falhou. O que está esperando e o que veio. Ou seja, o que está esperando e o que veio. Perfeito. Então já está falhando. Agora eu vou deixar passar, porque agora a gente tem a certeza que realmente está pegando.

**[01:59]** Por isso que essa maneira de fazer o teste para falhar primeiramente é uma estratégia realmente muito válida. Beleza? Então pegou esse. Segundo caso agora, vou criar um outro teste onde a gente vai poder também passar uma mensagem. Ou seja, uma custom, posso até chamar esse mesmo nome de var que tem aqui. Aqui nos throws, ele tem uma exception message. Eu vou chamar esse mesmo nome. Pode ser o nome que você quiser. Inclusive aqui no teste a gente poderia validar isso. Vou remover aqui. Vou fazer o teste primeiro, para a gente seguir bem o TDD. Eu duplico essa linha, esse teste aqui. E aqui a gente insona anCustomMessageException de forma que eu posso passar qual mensagem de exceção que eu espero. Aqui, vou passar uma NotBeNull. Perfeito. Aí eu posso passar o nome do parâmetro aqui, não só posso, porque eu vou chamar esse parâmetro de exception message. Perfeito, vejo que está dando erro porque esse cara não existe. E a mensagem que eu espero quando passar uma mensagem personalizada vai ser essa aqui. Por enquanto eu vou deixar falhar. Então vamos refatorar aqui a nossa recomendação para ter esse parâmetro, exception message. Passei string, essa string pode ser NULL, não obrigatório formar esse valor. O nome da nossa var é exception message e o valor de full é NULL. E agora aqui, bem fácil. Posso verificar se existe o valor para esse cara, se é diferente NULL ou coloca nossa mensagem de full. Só isso e nada mais.

**[03:42]** É simples, é possível. Isso aqui deve falhar porque a gente passou uma mensagem personalizada e a gente estava retornando essa mensagem, mas a gente passou uma mensagem personalizada. Tem que falhar. Vejo falhando. Só falhou. Beleza. Full de bola. E agora aqui eu passo a mensagem que eu realmente espero e tudo certo. Vamos lá. Perfeito. Então veja que passou. Com isso a gente conseguiu também personalizar a mensagem de erro. Então é isso aí e bora continuar.

---

← [Criando um domain exception com tdd](../m05-validacao-do-dominio/f340-m05-a02-criando-um-domain-exception-com-tdd.md) · [Customizando a quantidade de caracteres de excessão do domain validator](../m05-validacao-do-dominio/f340-m05-a04-customizando-a-quantidade-de-caracteres-de.md) →
