---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de Genre"
aula: 11
titulo: "Implementando o endpoint de listagem de gênero"
duracao: "02:26"
status: transcrita
conteudo_id: 8875
video_id: "ed7e52fd-fcb7-493e-8dcf-6500d370e275"
temas: []
---

# Implementando o endpoint de listagem de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de Genre](f330-m14-api-de-genre.md)

← [Testes integrados do endpoint de listagem de gênero](../m14-api-de-genre/f330-m14-a10-testes-integrados-do-endpoint-de-listagem-de.md) · [Testes de serialização da classe genreresponse](../m14-api-de-genre/f330-m14-a12-testes-de-serializacao-da-classe-genreresponse.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E agora a gente vai implementar o último método que falta aqui na nossa interface, que é o nosso querido listar. Então, vamos trazer aqui o nosso private final list, general use case, vamos usar IDE para adicionar ele aqui. Então, final, beleza. Agora vamos lá no nosso list, então a gente vai chamar dis.list.execute new search query e vamos passar. Primeiro, page, per page, search, sort e direction. Depois disso a gente vai mapear esses caras com o nosso general API presenter para o nosso response.

**[00:58]** Então, chamando o present como o método dele para o nosso map. Então, vamos executar aqui todos os nossos testes. E, opa, alguma coisa quebrou aqui. Is ok, deu 404. Ah, tem um type aqui, generous. Vamos executar todos os nossos testes de novo. Beleza, agora o name, pô, esqueci de mudar o name, assim não vai, então get name. Agora vai, ou melhor, aqui precisa do toString e esse cara aqui, a gente criou ele como falso lá em cima, vamos ver.

**[01:55]** Criou como falso, beleza, então agora vai. Excelente, passou também. Então, implementamos todos os métodos do nosso general API, agora faltam fazer os testes do nosso querido Marshall, Ian Marshall, dos models. A gente também tem que testar isso para garantir que está tudo bonitinho. Mas vamos deixar isso para as próximas aulas, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de listagem de gênero](../m14-api-de-genre/f330-m14-a10-testes-integrados-do-endpoint-de-listagem-de.md) · [Testes de serialização da classe genreresponse](../m14-api-de-genre/f330-m14-a12-testes-de-serializacao-da-classe-genreresponse.md) →
