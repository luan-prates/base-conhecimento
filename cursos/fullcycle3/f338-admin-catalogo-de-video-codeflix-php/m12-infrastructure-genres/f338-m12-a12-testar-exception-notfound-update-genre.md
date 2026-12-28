---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infrastructure genres"
aula: 12
titulo: "Testar exception notfound update genre"
duracao: "02:30"
status: transcrita
conteudo_id: 8031
video_id: "8b40f906-bcc1-46d7-854b-47e813303824"
temas: []
---

# Testar exception notfound update genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infrastructure genres](f338-m12-infrastructure-genres.md)

← [Testar e implementar o update genre](../m12-infrastructure-genres/f338-m12-a11-testar-e-implementar-o-update-genre.md) · [Testar e implementar o delete genre](../m12-infrastructure-genres/f338-m12-a13-testar-e-implementar-o-delete-genre.md) →

## Transcrição

**[00:00]** E como extra também, o que a gente pode fazer aqui? Embora é opcional, porque a gente vai considerar que lá no nosso UZK a gente faz a verificação primeiro que utilizou o findById e tem teste de unidade para garantir isso, eu vou garantir que, por exemplo, eu passar um ID que não existe, ou seja, um gênero que não existe ele vai instalar um exception para mim. Então, o que a gente vai fazer? Vou pegar esse método aqui, vou duplicar ele, faço mais teste vou chamar aqui de testeUpdateNotFound, nesse caso aqui a gente vai instalar um exception, então eu faço um disso testeUpdateNotFoundException, e esse aqui está lá no nosso domínio, então é esperado que estoure esse exception aí eu poderia verificar se a mensagem foi estourada, mas para mim isso é mais genérico, então eu não preciso de um gênero, mas eu vou precisar desse ID desse gênero então o que eu vou fazer? Vou criar um ID fake, um ID, eu vou pegar esse próprio package, vou arranhar o meu lá em cima, porque ele importou de uma forma muito feia aqui em Hasmar, o ID, como é que vai? Vou gerar aqui um ID, na versão 4, que é um ID válido, convertê-lo aqui para string, beleza?

**[01:38]** agora a gente tem um ID fake, que não existe no banco, vamos criar uma entidade com esse valor que não existe, um name que eu posso passar qualquer coisa o executive qualquer coisa, o dateTime qualquer coisa, só um ano, mês, dia, hora, minutos, segundos, atualiza o nome aqui, beleza? e nesse momento aqui, ele vai estourar o nosso exception, eu nem preciso fazer esse acerte aqui para baixo, porque se for estourar o exception vai estar errado, então aqui no nosso update ele vai estourar o exception, ele tem que estourar o mesmo bota de novo, e passou, então beleza, quando eu passo um ID que não existe, um ID que não está persistido no banco, está estourando o exception

---

← [Testar e implementar o update genre](../m12-infrastructure-genres/f338-m12-a11-testar-e-implementar-o-update-genre.md) · [Testar e implementar o delete genre](../m12-infrastructure-genres/f338-m12-a13-testar-e-implementar-o-delete-genre.md) →
