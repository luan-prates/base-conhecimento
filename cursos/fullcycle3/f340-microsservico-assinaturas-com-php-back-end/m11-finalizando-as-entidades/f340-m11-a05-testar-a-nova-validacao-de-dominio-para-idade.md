---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 5
titulo: "Testar a nova validação de domínio para idade"
duracao: "04:39"
status: transcrita
conteudo_id: 13455
video_id: "c9ba03fb-d452-40fa-908a-a248c98c38eb"
temas: []
---

# Testar a nova validação de domínio para idade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Testar a entidade de usuário](../m11-finalizando-as-entidades/f340-m11-a04-testar-a-entidade-de-usuario.md) · [Criar objeto de valor de endereço](../m11-finalizando-as-entidades/f340-m11-a06-criar-objeto-de-valor-de-endereco.md) →

## Transcrição

**[00:00]** Agora, o que a gente precisa fazer? A gente implementou um novo método aqui, esse ageIsValid Então, a gente precisa validar se ele realmente está pegando os valores corretos, ou seja, se ele realmente está estourando exception quando eu passo o valor em válido. Vou usar aqui o nosso domênio ValidatorTest, vamos criar aqui um novo teste, vou ter que copiar aqui de algum outro para adiantar para a gente. O teste tem que estourar um exception quando a idade for menor do que zero.

**[00:49]** Então, eu passo o ageIsValid, no age eu vou passar aqui um valor de menos um, eu não vou validar por enquanto a mensagem. Aí eu tenho que trazer a mensagem de full, que é justamente essa daqui, the ageIsInvalid Beleza? Vamos testar esse cara aqui, e se eu quiser testar apenas ele, eu passo ali um pref desse cara, peguei o pref de um teste, e o pref desse art-test que passou. Agora eu vou fazer o mesmo caso, só que, eu vejo que por uma mesma validação, a gente tem vários cenários que eu posso testar. Nesse caso aqui, eu vou testar com um CustomMessage, aí aqui, a gente passa o nosso parâmetro exceptionMessage, age, need, be, create, aí eu copio a mesma mensagem que eu copiei, e passo essa mensagem aqui, volta aqui, provavelmente deve passar. Passou? Muito bom.

**[02:20]** Então eu copiei isso aqui de cima, e agora no nosso caso, a idade não pode ser maior, age is greater 150, que é o nosso limite que a gente definiu ali. Então agora eu vou passar aqui um 151. Certo? Nesse caso, tem age is valid, que é a mensagem de full, e beleza, tem que instalar essa seção. Vamos ver. Passou 81 agora. Agora no nosso próximo, a gente vai personalizar a mensagem. Certo? Então aqui eu passo um CustomMessage, é o nosso parâmetro, age, need, be less, é menor do que 150. Aí eu passo aqui, para verificar se está retornando a mensagem certinho.

**[03:35]** E a gente pode usar um cenário também para passar, se eu quiser. Vai passar? Passou bonitinho. Por exemplo, agora eu vou fazer aqui, para verificar se a idade é válida. Vou criar um novo teste. Então o que esse cara aqui vai fazer? Não vai instalar no exception, não espera esse tipo de seção, só que eu vou passar uma idade válida. Por exemplo, a idade de 50. Aí aqui vai dar um warning, porque não tem nenhum tipo de seção. Eu posso usar um expect true, be true. E vamos ver.

**[04:23]** Então com isso a gente validou, que se eu passo uma idade menor do que 0, ele não aceita. Se eu passo maior do que 150, ele não aceita, mas se eu passo nesse range, entre 1 e 150, ele aceitou com sucesso. É isso aí e bora continuar.

---

← [Testar a entidade de usuário](../m11-finalizando-as-entidades/f340-m11-a04-testar-a-entidade-de-usuario.md) · [Criar objeto de valor de endereço](../m11-finalizando-as-entidades/f340-m11-a06-criar-objeto-de-valor-de-endereco.md) →
