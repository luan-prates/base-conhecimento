---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entidade vídeo"
aula: 6
titulo: "Testar e adicionar id dos genres na entidade de vídeo"
duracao: "03:42"
status: transcrita
conteudo_id: 8206
video_id: "18f2cb2c-cf74-4a27-b749-f66bbb399fd5"
temas: []
---

# Testar e adicionar id dos genres na entidade de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entidade vídeo](f338-m20-entidade-video.md)

← [Testar e adicionar id das categorias na entidade de vídeo](../m20-entidade-video/f338-m20-a05-testar-e-adicionar-id-das-categorias-na-entidade.md) · [Testar e adicionar id dos cast members na entidade de vídeo](../m20-entidade-video/f338-m20-a07-testar-e-adicionar-id-dos-cast-members-na.md) →

## Transcrição

**[00:00]** O que a gente tem que fazer agora? Tem que adicionar também os Cast Members e os Generals. Basicamente é copy and paste. Então o que eu vou fazer? Eu copiei aqui esses dois testes, o que adiciona a categoria pelo ID e o que remove a categoria pelo ID. Então ctrl-c, ctrl-v, vou mudar os nomes, vou chamar agora de Matriona General. Vou criar aqui um General, só mudar os nomes para ficar bem coerentes. Vou criar um General ID. Aí não vai ter mais nenhum atributo de General ID.

**[00:48]** Vai dar errado na mente porque esse atributo não existe, tem que falhar mesmo. Então eu estou adicionando um novo General ID ao método addGeneral. De maneira que, obviamente, esse método não existe. Então adiciono aqui uma vez, adiciono duas vezes, logo tem que ter 3 Generals. E o mesmo vale para o remove. Então no remove, crio um General ID, passo ele aqui no método addGeneral, que ainda não existe. Como eu já expliquei isso, por isso agora eu estou indo mais direto ao ponto. Adiciono um, adiciono dois, o nome do parâmetro é GeneralID.

**[01:44]** E o nome que vai remover vai chamar removeGeneral, para receber o ID do General. Ok, se eu rodo os testes, novamente tem que falhar esses dois testes, vai falhar mesmo. Vou dar um CTRL T F para passar todos os testes desse arquivo. Falhou. Tem alguns outros erros aqui. Erro na linha 123. Se eu botar um ponto e virgo vai criar um erro bem primário. Aqui, está repetido. Então removeGeneral. CTRL T F de novo, falhou. Duas falhas, perfeito, tem que falhar mesmo. E aqui no vídeo ficou bem simples.

**[02:30]** Então basta simplesmente vir aqui, duplico esse atributo, mando ele de General. GeneralID. Duplico esses dois. Apenas mudo o nome dos métodos, então addGeneral. O nome do parâmetro tem que ser GeneralID. E vou adicionar ele em GeneralsID. Essa é uma vantagem também de teste, porque se eu fizer algo errado aqui, valendo básico até agora, o nosso teste vai garantir que está errado. Adicionei no atributo errado. Tem que ter o nosso removeGeneral, onde eu vou receber também o GeneralID. E vou mudá-lo de Generals.

**[03:20]** Implementação feita. Vamos ver por que o teste ainda está chegando aqui, talvez é porque ainda não atualizou. GeneralID. GeneralsID. Assim. E vamos rodar. Passou. E primeira, é isso aí, e bora para a nossa próxima aula.

---

← [Testar e adicionar id das categorias na entidade de vídeo](../m20-entidade-video/f338-m20-a05-testar-e-adicionar-id-das-categorias-na-entidade.md) · [Testar e adicionar id dos cast members na entidade de vídeo](../m20-entidade-video/f338-m20-a07-testar-e-adicionar-id-dos-cast-members-na.md) →
