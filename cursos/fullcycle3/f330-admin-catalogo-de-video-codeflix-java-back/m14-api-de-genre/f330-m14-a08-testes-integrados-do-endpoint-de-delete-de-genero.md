---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de Genre"
aula: 8
titulo: "Testes integrados do endpoint de delete de gênero por id"
duracao: "03:39"
status: transcrita
conteudo_id: 8872
video_id: "c1c57afc-31e3-4016-bcb1-d5bded73552b"
temas: []
---

# Testes integrados do endpoint de delete de gênero por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de Genre](f330-m14-api-de-genre.md)

← [Implementando o endpoint de atualização de gênero](../m14-api-de-genre/f330-m14-a07-implementando-o-endpoint-de-atualizacao-de-genero.md) · [Implementando o endpoint de delete de gênero por id](../m14-api-de-genre/f330-m14-a09-implementando-o-endpoint-de-delete-de-genero-por.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o teste, o teste integrado do delete de general por id. Então vamos lá. Vamos lá pra cima. Vamos trazer o nosso caso de uso como um mock. Então private delete general use case. Ele é um mockbin. Beleza, agora vamos lá pra baixo e vamos criar o nosso método de teste. Então, given a valid id, when calls delete general should return OK.

**[00:49]** Esse should return OK, porque ele não vai retornar nada, ele é um no-content. Então vamos lá. Então final var expected id, vamos colocar um id mock mesmo, 1, 2, 3, do nothing when delete general execute any. Beleza, agora a gente vai simular a nossa request então. Delete para general, para id com esse cara.

**[01:47]** A gente pode passar a accept media type.application.json e já é suficiente. Final var a request, agora dis.mvc.perform a request, throws exception e final var result igual a isso aqui. Legal, agora result.unexpected status is no-content. Beleza, e aí por último verify delete by id.execute eq expected id.

**[02:40]** O delete é muito simples. Vamos fazer agora o inválido, a invalid id should be OK também. Então eu vou colocar aqui inválido, 1, 2, 3. Esse teste é meio inútil na verdade, porque ele é simplesmente um mock e eu vou simplesmente estar retornando o mesmo que o anterior, só estou mudando o id. Ele acaba que não representa nada, então nem vamos fazer, vamos deixar apenas só esse cara. Vamos executar todos os testes, garantir que ele está quebrando. Excelente, ele está quebrando porque ele retornou 200, a gente ainda não está implementando ele.

**[03:31]** E na próxima aula a gente vai fazer a implementação do nosso querido dígito cujo delete por id. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o endpoint de atualização de gênero](../m14-api-de-genre/f330-m14-a07-implementando-o-endpoint-de-atualizacao-de-genero.md) · [Implementando o endpoint de delete de gênero por id](../m14-api-de-genre/f330-m14-a09-implementando-o-endpoint-de-delete-de-genero-por.md) →
