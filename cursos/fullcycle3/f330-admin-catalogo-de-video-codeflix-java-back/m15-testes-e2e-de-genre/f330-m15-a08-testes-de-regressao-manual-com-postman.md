---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de genre"
aula: 8
titulo: "Testes de regressão manual com postman"
duracao: "05:10"
status: transcrita
conteudo_id: 8953
video_id: "2d326ad6-ac87-435c-b8cb-c9eda93ace3f"
temas: []
---

# Testes de regressão manual com postman

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de genre](f330-m15-testes-e2e-de-genre.md)

← [Testes e2e de delete de genero por id](../m15-testes-e2e-de-genre/f330-m15-a07-testes-e2e-de-delete-de-genero-por-id.md) · [Boas vindas ao modulo de agregado de castmember](../m16-entidade-cast-member/f330-m16-a01-boas-vindas-ao-modulo-de-agregado-de-castmember.md) →

## Transcrição

**[00:00]** Olá! Sejam todos muito bem-vindos a mais uma aula. E na aula de hoje é um jogo mais rápido, né? A gente vai fazer um teste de regressão via Postman, né? Porque assim, a gente testou toda a aplicação, vimos via Engine, né? Está tudo funcionando. Agora a gente pode também utilizar o Postman, né? Para fazer os testes, criar, ver as respostas bonitinho, né? Ter algo mais visual. E também aproveitar para dar uma olhada no Swagger, né? Porque a gente definiu lá as APIs na camada de infraestrutura e nem olhamos o Swagger, não que eu me lembre. Então, vamos lá! Primeiro de tudo, o que eu vou fazer? Eu estou com o Docker já ativo aqui, então eu vou vir aqui no terminal e docker compose up-d, né? Para subir a imagem do nosso MySQL. Então vocês devem ter esse cara aqui. Beleza! Eu tenho aqui no meu computador o DataGrip, tá?

**[00:52]** É esse carinha aqui, ó. Ele é o WorkBank da JetBrains, né? Então eu vou utilizá-lo, vocês podem utilizar o que vocês quiserem, inclusive até o terminal, mas ele eu já tenho mais familiaridade. Então, ó, estou conectado aqui no nosso schema, né? Ele está de pé, temos algumas tabelinhas aqui, né? Categoria, Generous, Generous Categories. Se a gente vier em categoria... Ó, no meu banco de dados até já tinha uma criada, acho que da última vez que a gente fez esse cara. Vamos ver o gênero, não tem nada. Relacionamento também está vazio. E aqui a gente tem as duas migrations aplicadas. Bacana! Vamos ver como é que está o nosso Swagger. Então, localhost 8080 barra API, né? Porque a gente colocou esse perfil de API em tudo, barra Swagger. Vamos entrar nesse cara.

**[01:43]** Ah, tá. A gente tem que subir a aplicação antes, né? Claramente. Então vamos subir a aplicaçãozinha aqui. Eu já tinha esse meu main salvo, mas é basicamente vocês virem até aqui, ó. infrastructure.src.java.main aqui, vir no método main e rodar como runMain ou debug aqui. E aí pra salvar, né? Vocês podem aqui, ó, clicar em Edit Configurations. Aí vai tá esse cara, você vai clicar aqui em... Cadê? É que aqui no caso ele já está salvo, né? Ele não apareceu, mas ele aparece esse memory cardzinho aqui, né? Esse disk. Beleza, então a aplicação já subiu. 8080, 5 segundos. Vamos até o nosso querido browser e show de bola. Categorias e gêneros aqui, hein?

**[02:32]** Nosso Swagger tá ficando bonitaço, não está? Tá ficando bonitaço. Já temos dois agregados aqui, né? Duas APIs. Tá bacana, ó. Show de bola. Vamos lá pro Postman, então. Vamos ver como é que tá. Então aqui eu já tenho uma pastinha de gêneros, né? Vamos chamar o listar aqui pra ver o que acontece. E, bom, ele retornou vazio porque a gente não tem nada, né? A gente tem aqui do categoria. No banco tinha. Ah, beleza. A gente tem uma categoria aqui, ó. Vamos copiar esse identificador da categoria aqui e vamos criar um gênero, então. Deixa eu mudar esse identificador pra esse aqui. Vamos nomeá-lo como Ação e API Gêneros.

**[03:20]** Beleza, então vamos enviar esse post e ele retornou esse ID aqui. Se eu vier aqui agora na listagem de gênero, ó, retornou um já. Beleza. Se a gente for lá no banco, vamos ver o banco. Gênero, show, tem esse cara. E aqui na tabela de relacionamento tem o relacionamento entre os dois aqui. Bacana. Vamos fazer um put nesse cara? Então, beleza. O update, vamos mudar pra Drama e vamos limpar as categorias. Beleza, então atualizado. Vamos fazer a listagem. E já na listagem já dá pra ver que mudou, né? Mas se a gente chamar por ID aqui também.

**[04:07]** Opa, coloquei o cara errado. Drama, sem categoria. Vamos ver lá no banco, ó, tabela foi limpada e esse cara virou Drama. Bacana. Vamos testar o último, que é o Delete. Deixa eu copiar o ID aqui então. Delete, passar esse cara. Beleza, no content. Se a gente vier aqui no get, not found e na listagem, zerou. A listagem de categoria ainda tá aqui intacta com a nossa categoria. Bom, show de bola, né? Parece que tá tudo funcionando aqui. Mesmo testando via post, né? Mais um teste diferente somado aí pra nossa pipe. Espero que vocês tenham gostado e ansiosos para começar o Cast Member.

**[04:55]** Mais um agregado vindo aí. Então é isso, espero que vocês tenham gostado desse módulo. Fizemos uma DSL muito bacana, que a gente vai poder reutilizar pros próximos end-to-end testes. E bora pro próximo módulo, que é o do Cast Member. Abraço!

---

← [Testes e2e de delete de genero por id](../m15-testes-e2e-de-genre/f330-m15-a07-testes-e2e-de-delete-de-genero-por-id.md) · [Boas vindas ao modulo de agregado de castmember](../m16-entidade-cast-member/f330-m16-a01-boas-vindas-ao-modulo-de-agregado-de-castmember.md) →
