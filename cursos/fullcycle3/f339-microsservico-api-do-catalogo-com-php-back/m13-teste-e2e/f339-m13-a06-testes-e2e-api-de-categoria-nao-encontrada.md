---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Teste E2E"
aula: 6
titulo: "Testes e2e api de categoria nao encontrada"
duracao: "02:17"
status: transcrita
conteudo_id: 11407
video_id: "7e777be0-c2c8-4c60-8cc5-572843bc48fc"
temas: []
---

# Testes e2e api de categoria nao encontrada

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Teste E2E](f339-m13-teste-e2e.md)

← [Testes e2e api de listar única categoria](../m13-teste-e2e/f339-m13-a05-testes-e2e-api-de-listar-unica-categoria.md) · [Testes e2e com graphql](../m13-teste-e2e/f339-m13-a07-testes-e2e-com-graphql.md) →

## Transcrição

**[00:00]** Agora a gente fez um teste bem importante também, que é o seguinte, quando eu tento recuperar uma categoria e ela, por exemplo, não existe, o importante é validar a estrutura a ver se não está dando nenhum erro, se o tipo de exceção está ok, enfim, se o status code está ok, porque a gente fez todas essas validações para gerar um exception, a gente interceptou esse exception para gerar um status code ok, enfim, então vamos criar esse novo teste, vamos criar o teste aqui, vou chamar de, vou pegar aqui a mesma estrutura que estou fazendo, vou pegar o API end-to-end not found, beleza, então aqui a gente vai fazer esse teste, então aqui eu pego o nosso response, eu faço this, get, exception, nosso url, e aqui eu vou passar um id fake, eu não posso passar esse id aqui, porque o próprio Elasticsearch ele consegue pegar partes desse id e de forma inteligente ele consegue retornar esse dado, então eu vou passar aqui um fake id, bem escravamente mesmo, beleza, então esse response ele tem que ser 404, ok, faço um response, aí eu poderia fazer aqui um assert, json, assert, status, 404, eu rodo, passou, então já está funcionando, já está ok, ou eu

**[01:42]** posso fazer assim, vou comentar isso aqui para ficar documentado, um not found, aqui no final você conta a mesma coisa, rodo aqui, está passando, então veja que ele está realmente como tem que ser, então quando eu passo um id que não existe, ele vai estar em um status de 404, porque é assim que a nossa API tem que trabalhar, então enfim, deu certo aqui e o teste garante justamente esse retorno, a gente dá um teste amarrando o comportamento esperado da nossa aplicação, é isso aí e bora para a nossa próxima aula.

---

← [Testes e2e api de listar única categoria](../m13-teste-e2e/f339-m13-a05-testes-e2e-api-de-listar-unica-categoria.md) · [Testes e2e com graphql](../m13-teste-e2e/f339-m13-a07-testes-e2e-com-graphql.md) →
