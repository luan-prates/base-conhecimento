---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de Genre"
aula: 15
titulo: "Testes de desserialização da classe creategenrerequest"
duracao: "02:05"
status: transcrita
conteudo_id: 8879
video_id: "495b2a6e-48a1-4356-8ea1-083c35ffb9dd"
temas: []
---

# Testes de desserialização da classe creategenrerequest

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de Genre](f330-m14-api-de-genre.md)

← [Testes de desserialização da classe genrelistresponse](../m14-api-de-genre/f330-m14-a14-testes-de-desserializacao-da-classe.md) · [Testes e2e da criação de gênero](../m15-testes-e2e-de-genre/f330-m15-a01-testes-e2e-da-criacao-de-genero.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai testar, finalmente, o último módulo aqui do nosso módulo de API de Genera. Então, o módulo restante é o do Create. Vamos copiar aqui o da categoria, vamos passar aqui pra baixo, e vamos mudá-lo pra Create Genera Request Test. Aqui ele tem a parte de Marshall e Unmarshall, então vamos selecionar esse cara aqui, Create Genera Request, opa, não tem o teste. Legal, então vamos mudar o nome pra Ação, o Description pra Categories, que vai ser uma lista de categorias. Então vamos pôr duas aqui. Vamos pôr aqui Categories, beleza, então é Categories ID, e vai ser este cara.

**[00:56]** Aqui a parte de Unmarshall, a gente nem precisaria ter a parte de cima do Marshall, mas ok, vamos deixar, vamos pôr aqui esse cara também, só que esse cara vai ser no singular, e ele vai ter apenas um único cara pra gente pôr aqui, como um Array, bacana. E agora aqui a propriedade, que é ListOfExpectedCategory. Belezinha, então vamos rodar a nossa classe, convertemos pra JSON e depois voltamos pra Objeto, e opa, Unmarshall, Categories, opa, esqueci de mudar aqui, Categories ID, legal.

**[01:48]** Agora vai, excelente, então os testes de serialização e deserialização do último model também estão finalizados. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes de desserialização da classe genrelistresponse](../m14-api-de-genre/f330-m14-a14-testes-de-desserializacao-da-classe.md) · [Testes e2e da criação de gênero](../m15-testes-e2e-de-genre/f330-m15-a01-testes-e2e-da-criacao-de-genero.md) →
