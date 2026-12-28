---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes integração Usecases Genres"
aula: 5
titulo: "Testes integrados do caso de uso de delete de gênero"
duracao: "02:26"
status: transcrita
conteudo_id: 8809
video_id: "346d46c4-9825-4a35-9860-ccd3c43c7fd5"
temas: []
---

# Testes integrados do caso de uso de delete de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes integração Usecases Genres](f330-m13-testes-integracao-usecases-genres.md)

← [Testes integrados do caso de uso de get de gênero por id](../m13-testes-integracao-usecases-genres/f330-m13-a04-testes-integrados-do-caso-de-uso-de-get-de-genero.md) · [Testes integrados do caso de uso de atualização de genero](../m13-testes-integracao-usecases-genres/f330-m13-a06-testes-integrados-do-caso-de-uso-de-atualizacao.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o teste integrado do caso de uso de deletar um gênero por ID. Então sente-se na cadeira e bora pro código. Vamos fazer igual a gente fez pros outros. Então copiar aqui o nome da classe que a gente vai fazer o teste do caso de uso, trazer aqui e mudar o sufixo pra IT. Vamos colocar aqui também a notation e já estamos quase prontos. Eu vou copiar os dois primeiros métodos aqui porque esse último é meio que testando uma exceção, então não vai fazer muita diferença aqui no integrado. Vamos limpar isso aqui que não é usado. Esse cara aqui a gente vai injetar abstração e utilizar auto-aliasing.

**[00:47]** Esse aqui a gente vai usar auto-aliasing também e a gente vai precisar de um terceiro cara que é o próprio general repository. Beleza, então no primeiro cenário aqui na given a valid general id, general id, delete, beleza, você deveria deletar. Então vamos criar aqui, general-gate.create, beleza, criou o gênero, nada de mocs. E a gente também pode fazer o seguinte, assertions.assert="0", general-repository.count, e aí depois a gente verifica aqui, na verdade é 1 e 0, bacana. Nesse de baixo, tiro o moc, a gente simplesmente vai contabilizar 0 e depois vai continuar contabilizando 0 aqui.

**[01:37]** Só que eu vou fazer o seguinte, pra ficar um teste mais assertivo, eu vou criar sim um gênero no banco, vamos contabilizar o 1, vou passar um id falso, e aí na hora que voltar ele vai continuar tendo 1, pra simular que ele não deletou nada de errado. Então vamos rodar o nosso teste. Quase lá, quase lá, tá meio lentinho. E bacana, os dois testes passaram, tava um pouco lentinho pra subir o contexto aqui, mas os dois testes passaram.

**[02:22]** Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do caso de uso de get de gênero por id](../m13-testes-integracao-usecases-genres/f330-m13-a04-testes-integrados-do-caso-de-uso-de-get-de-genero.md) · [Testes integrados do caso de uso de atualização de genero](../m13-testes-integracao-usecases-genres/f330-m13-a06-testes-integrados-do-caso-de-uso-de-atualizacao.md) →
