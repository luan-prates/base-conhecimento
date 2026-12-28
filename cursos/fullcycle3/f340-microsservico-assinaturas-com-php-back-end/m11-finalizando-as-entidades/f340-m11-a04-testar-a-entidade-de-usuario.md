---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 4
titulo: "Testar a entidade de usuário"
duracao: "03:08"
status: transcrita
conteudo_id: 13454
video_id: "f184764e-e1fd-4694-ac9a-f27367b586f4"
temas: []
---

# Testar a entidade de usuário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Validar a entidade de usuário](../m11-finalizando-as-entidades/f340-m11-a03-validar-a-entidade-de-usuario.md) · [Testar a nova validação de domínio para idade](../m11-finalizando-as-entidades/f340-m11-a05-testar-a-nova-validacao-de-dominio-para-idade.md) →

## Transcrição

**[00:00]** Último então, vamos continuar com os nossos testes, esse próximo tem que ser um exception quando tentar atualizar com um nome errado, certo, então aqui a gente coloca o nome, lastname em realidade, ok, e quando eu tentar atualizar, usando apenas dois caracteres, por exemplo, eu tenho que instalar um exception, embora a gente já evoluiu isso lá em cima, mas, perfeito, vamos ver se já funcionou, no caso aqui é para agora não description, mas para o lastname, então criou um objeto de forma correta, se eu tentar atualizar, no caso aqui eu estou validando o update, para verificar se o update realmente está funcionando, eu vou tentar aqui, atualizar, deixando apenas dois caracteres, seja dois ou muitos caracteres, tanto faz, agora se eu não passar a dar todos os testes, aqui a gente corrigiu o último teste, vamos ver, acredita em passar todos, passou todos, perfeito, é isso que a gente precisa, então com isso a gente resolveu e validou a nossa entidade, última coisa que eu posso falar aqui, como a gente fez esse de propriedades aqui, eu vou criar na nossa entidade, por enquanto

**[01:43]** eu vou passar para ele dar um erro, é importante esse erro, se eu tentar fazer expect, aqui em baixo, aqui mesmo, eu faço um expect, eu vou pegar aqui um user, a gente tem que ele virtual property, então temos no last o fullname, então se eu pegar aqui um fullname, eu poderia ter uma propriedade, poderia criar um getter, um setter para isso, poderia pegar um getter para pegar esse cara, mas vou fazer aqui um método chamado fullname, ele tem que retornar a junção do nome e do sobrenome, aqui estou dando erro obviamente, porque esse método não existe, se eu rodar vai falhar, tem que falhar mesmo, o método não existe, aí falhou, e agora a gente vai lá no nosso domain, ou seja, na nossa entity, e a gente cria agora esse método, que retorna esse virtualnome, posso criar aqui em baixo, tanto faz o lugar aqui, public function fullname, retorna um string, para poder verificar se retorna um string, e retorna um nome, espaço, ou lastname, eu rodo novamente, passou, então veja que retorna certinho o nosso nome e o lastname, é isso aí, e bora continuar.

---

← [Validar a entidade de usuário](../m11-finalizando-as-entidades/f340-m11-a03-validar-a-entidade-de-usuario.md) · [Testar a nova validação de domínio para idade](../m11-finalizando-as-entidades/f340-m11-a05-testar-a-nova-validacao-de-dominio-para-idade.md) →
