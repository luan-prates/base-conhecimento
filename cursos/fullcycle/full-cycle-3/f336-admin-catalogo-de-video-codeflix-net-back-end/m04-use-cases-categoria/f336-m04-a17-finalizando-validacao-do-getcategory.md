---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases - Categoria"
aula: 17
titulo: "Finalizando Validação do GetCategory"
duracao: "05:13"
status: transcrita
conteudo_id: 7764
video_id: "10760b50-30fa-4495-aca4-b6e7857c52a2"
temas: []
---

# Finalizando Validação do GetCategory

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases - Categoria](f336-m04-use-cases-categoria.md)

← [Validando input](../m04-use-cases-categoria/f336-m04-a16-validando-input.md) · [Testes do Use Case DeleteCategory](../m04-use-cases-categoria/f336-m04-a18-testes-do-use-case-deletecategory.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vinda a mais uma aula. E bom, vamos finalizar o nosso teste, né? A gente fez o teste aqui do quê? Quando for ok, né? Quando o validar é ok. Tá belezinha o nosso teste aqui. Tudo passou, né? A validação é ok. Agora a gente vai fazer o teste aqui da erro, né? Quando... Quando não for um id válido, né? Quando for um id vazio. Na verdade, um did-entity, né? Como id. Então eu vou pôr aqui a... Not Validate, né? Na verdade, Invalid. Invalid when empty id. Empty id, porque o did é o nosso id, né? Empty id. Então, agora dá uma ideia mais legal.

**[00:48]** Então, aqui, eu sigo igual, né? Eu coloco o Valid Input. Na verdade, Invalid Input, agora pra ficar mais... fazer mais sentido. Invalid Input. Tá aí o nosso Invalid Input. E aqui, pra ele ser inválido, eu pegaria um... Did-entity. Beleza, então agora ele já é um inválido. Aqui não vai validar, né? O Validation Result. Ele realmente não pode ser nulo, né? O Invalid tem que ser falso agora. Should be false. O Errors, ele na verdade vai conter o mesmo sin agora. E o Errors, se eu pego aqui... como ele vai ter um erro? Se eu pego esse erro que veio, eu coloco aqui .message.

**[01:37]** Error Message, na verdade, né? Error Message. E essa Error Message, eu coloco should be. E coloco a mensagem aqui que deve vir. Eu vou quebrar só pra ficar um pouquinho mais... mais vertical no nosso código. Should be. Ele sempre traz, né? Aí já trazendo um pouco da própria... Seu Invalidation, né? Vai trazer o nome do campo. Must not be empty. Se eu não estou enganado, essa é a mensagem que ele traz, né? Nesse caso, da validação do Empty. id must not be empty. A id não pode ser... não deve ser vazio.

**[02:23]** Ok, então, vamos rodar aqui o nosso teste. E agora é pra ele passar. Inclusive, na verdade, não passou, né? expect validation error message id must not be empty. E a mensagem que veio foi id must not be empty. Ah tá, tem um ponto ao final. Ok, colocamos o ponto. Vamos tentar rodar novamente. Ok, tudo passando agora. Belezinha. Ah, na verdade, né? Acabou que o... no Empty ali, né? De usar o Exempt Validation aí e mostrar, dar o exemplo do Exempt Validation, eu acabei já implementando algo, né? Até quebrei uma regra aí do TDD do Robert Martin, que foi escrever um código de produção a mais do que o necessário pra passar no teste.

**[03:14]** Porque quando a gente havia escrito somente o primeiro teste, se eu for aqui no Validation, eu não precisava ter já a validação, né? Porque o primeiro teste ali não esperava que fosse validado nada, eu só esperava retornar isso aqui. Então, se eu não tivesse feito esse carinha, já ia retornar ok. Então, eu nem precisaria ter feito esse cara naquele momento, né? Eu faria esse carinha agora, né? Seguindo o TDD certinho. Mas, ali, foi por questão de idade fazer isso, pra mostrar aí o Rule For, né? E acabou que no Empty eu tive que fazer. Eu já coloquei esse carinha e não apaguei ele depois pra demonstrar, né? Mas, enfim. O importante é que deu certo. Os dois testes passaram belezinha. E tá tudo certo, então. Tá sendo validado o nosso input. Então, como eu falei, no Mediator a gente vai colocar um middleware que vai validar esse input ali.

**[03:59]** E na hora que a gente chegar na parte que a gente vai colocar o Mediator pra rodar realmente, o controller, conversar com o Mediator, aí a gente vai fazer essa configuração pra injetar ali o Validation no meio desses dois carinhas. E aí ele vai validar os Use Cases que tiver em Validators, né? E espero que tenha ficado claro aí pra você essa questão, né? A validação da entidade, né? A validação que vai estar presente em todos os Use Cases é uma validação mais global ali. Ela tem que ficar na entidade, de fato. Na nossa agregação, né? É uma validação que não diz respeito ao Use Case, é uma validação que diz respeito à agregação. Agora, validações do Use Case, né? Tipo, esse Use Case recebe um ID pra procurar um agregado com aquele ID. Então, eu não vou instanciar, eu não vou usar muita regra de domínio. Essa validação realmente é desse Use Case, não é da própria agregação.

**[04:47]** Se eu fosse instanciar, até que beleza, né? Se eu passasse uma ID que não fosse válida ali, ela aceitaria esse ID, aí ela ficaria Accept. Mas como era pra buscar, a gente realmente usa essa validação pro Use Case. Beleza? Bom, essa aula é isso. Espero que tenha ficado claro essa parte de validação. Espero que vocês tenham gostado. E até a próxima aula que vai ser onde a gente vai começar com o nosso próximo Use Case. Beleza? Abração. Até lá.

---

← [Validando input](../m04-use-cases-categoria/f336-m04-a16-validando-input.md) · [Testes do Use Case DeleteCategory](../m04-use-cases-categoria/f336-m04-a18-testes-do-use-case-deletecategory.md) →
