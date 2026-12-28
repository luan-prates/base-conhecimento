---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 13
titulo: "Testes integrados do endpoint de delete de categoria por id"
duracao: "03:26"
status: transcrita
conteudo_id: 8563
video_id: "75d690b6-5de5-4d9c-bb58-0a11031a5962"
temas: []
---

# Testes integrados do endpoint de delete de categoria por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Implementando o endpoint de atualização de categoria](../m08-api-de-categoria/f330-m08-a12-implementando-o-endpoint-de-atualizacao-de.md) · [Implementando o endpoint de delete de categoria por id](../m08-api-de-categoria/f330-m08-a14-implementando-o-endpoint-de-delete-de-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na hora de hoje a gente vai fazer os testes, o TDD, do Delete By ID. Que a gente já está quase acabando os nossos controllers. Então, bora lá. Eu já estou aqui no meu Category API Test, onde a gente está fazendo os testes de Entry Points. E vamos lá até pra baixo. A gente fez os últimos três aqui de Update. Então, nas infelizes, agora a gente vai fazer o do Delete. Então, eu vou fazer o seguinte. Eu vou copiar o Get By ID aqui. Cenarinho Feliz. Vou copiar ele. Vamos colar lá embaixo. E aí, beleza. Então, ele vai estar aqui reclamando.

**[00:46]** Vamos até o Delete By ID pra pegar o nome do primeiro teste. Que é o Cenarinho Feliz. Vamos lá em cima. Inventar. Criar o Private. Delete By ID. Delete. Category Use Case. Mock Bean. Show de bola. Agora vamos lá embaixo de novo. Então, vamos ver aqui o que a gente tem. Expected Name. Filmes. Expected Description. Beleza. Vamos fazer o seguinte. Vamos até o IT aqui de novo. Opa, cadê ele? Vamos ver o que a gente tá fazendo aqui. Ele pega o ID e aí chama. Beleza. Simples assim. Então, esse cara a gente nem precisa. O que a gente precisa é direto isso aqui.

**[01:39]** Delete Use Case. Aí, como ele é um void, a gente precisa do Nothing. When Execute.1n. Show de bola. Vamos criar aqui o nosso ID. Expected ID igual a 123. Beleza. Então, quando vier aqui, vamos mudar de Get pra Delete. Então, o Delete pra essa rota. And Do Print. And Is No Content. O resto a gente apaga, porque não é interessante pra gente. E aqui a gente faz o Assert do ID, que é o mesmo que a gente passou.

**[02:25]** Beleza. Simples assim. Esse cara a gente nem precisa, né? Verdade. Então, esse é o teste com o ID válido. Vamos aproveitar. Como foi muito rápido, vamos fazer também o teste cenarinho feliz. Infeliz, né? Cenarinho feliz a gente já fez. Então, Invalid ID. É, se bem que esse cenário é meio dummy, né? Porque simplesmente retornar um... ele vai ser o mesmo que o anterior. Que vai mudar só o do Nothing ali, então nem precisa. Esse Delete por ID vai ser apenas cenário feliz mesmo. Então, beleza. Vamos executar o nosso teste aqui. Tcharam!

**[03:13]** Beleza. O teste falhou, porque a gente ainda não implementou. E na próxima aula a gente vai implementar o nosso Endpoint, a nossa rota de Delete por ID. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Implementando o endpoint de atualização de categoria](../m08-api-de-categoria/f330-m08-a12-implementando-o-endpoint-de-atualizacao-de.md) · [Implementando o endpoint de delete de categoria por id](../m08-api-de-categoria/f330-m08-a14-implementando-o-endpoint-de-delete-de-categoria.md) →
