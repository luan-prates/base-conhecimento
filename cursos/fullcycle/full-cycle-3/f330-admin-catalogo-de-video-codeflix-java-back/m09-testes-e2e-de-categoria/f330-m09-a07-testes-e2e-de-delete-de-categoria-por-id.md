---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de categoria"
aula: 7
titulo: "Testes e2e de delete de categoria por id"
duracao: "04:21"
status: transcrita
conteudo_id: 8595
video_id: "8b6b3308-8458-475b-8287-e093df7006b3"
temas: []
---

# Testes e2e de delete de categoria por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de categoria](f330-m09-testes-e2e-de-categoria.md)

← [Testes e2e de atualização de categoria por id](../m09-testes-e2e-de-categoria/f330-m09-a06-testes-e2e-de-atualizacao-de-categoria-por-id.md) · [Testes de regressão manual com postman](../m09-testes-e2e-de-categoria/f330-m09-a08-testes-de-regressao-manual-com-postman.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais um vídeo. E na aula de hoje a gente vai criar o último método que está faltando aqui para o nosso teste end-to-end, que é o teste de deletar por id, né? Então, bora lá. Eu basicamente, o que que eu vou fazer? Eu vou vir aqui no métodozinho, no teste de retrieve, vou copiar ele, vou trazer aqui para baixo, beleza? E vou mudar o nome. Então, as a category mean, I should be able to delete a category by its identifier. Então, aqui eu vou passar tudo para cá mesmo, vai ser nulo e vai ser true. Eu não preciso mais desses caras. Então, given a category, ok. Não preciso desses caras também.

**[00:48]** A gente vai construir o delete do zero daqui. Então, delete categories barra mais actualid ponto get value. Então, beleza. A gente não precisa colocar nada aqui. A gente pode passar direto dis.mvc.perform o delete unexpected status is no content. Show de bola. Então, aqui a gente já está fazendo o delete. E aí, quais assertions a gente pode fazer? A gente pode utilizar o dis category repository ponto exists by id ponto get value e aí assertions ponto false.

**[01:44]** E aí, garantir que esse cara não existe mais lá no nosso banco de dados. Então, vamos verificar. A gente também poderia fazer um get, tá? É que assim é mais rápido, dá menos trabalho, mas poderíamos fazer um get e garantir que retornou um is not found. Também funciona do mesmo jeito. Então, vamos deixar passar o nosso testezinho. Ele está reclamando aqui, né? Porque o nosso delete está sem o content type application.json. Beleza. Vamos executar.

**[02:44]** Show de bola. Então, o nosso testezinho end-to-end passou. Eu não vou fazer um teste do tipo, ah, tenta deletar um id que não existe. Porque isso é um caso muito específico, né? Que a gente já pegou, na verdade, fazendo um teste integrado do nosso API, do nosso controller. E não faz sentido, né? Aqui, a ideia do end-to-end é para ter cenários, casos de uso reais que podem acontecer, né?

**[03:29]** Então, o admissor do catalo não vai ficar tentando deletar um id que não existe. Ele não vai nem conseguir listar esse cara, porque ele não existe mais. Então, a gente vai deixar apenas os testezinhos reais, né? Até o get, o not found aqui, beleza. Deixei, porque se ela vai que estava aberto na aba do cara e deu refresh, né? Então, ok. Mas nesse cenário aqui, não vamos fazer um teste do delete um id que não existe, porque não faz muito sentido, né? A gente já fez esse teste várias vezes em várias outras camadas. Então, aqui é só mais uma que não faz muito sentido. Então, é isso. Espero que vocês tenham gostado, né? A gente já cobriu com todos os testes end-to-end aqui na nossa API de categoria. Na próxima aula, a gente vai fazer um teste regressivo, né? Usando postman manual para garantir que está tudo funcionando conforme o esperado.

**[04:17]** Então, é isso. Vejo vocês na próxima aula.

---

← [Testes e2e de atualização de categoria por id](../m09-testes-e2e-de-categoria/f330-m09-a06-testes-e2e-de-atualizacao-de-categoria-por-id.md) · [Testes de regressão manual com postman](../m09-testes-e2e-de-categoria/f330-m09-a08-testes-de-regressao-manual-com-postman.md) →
