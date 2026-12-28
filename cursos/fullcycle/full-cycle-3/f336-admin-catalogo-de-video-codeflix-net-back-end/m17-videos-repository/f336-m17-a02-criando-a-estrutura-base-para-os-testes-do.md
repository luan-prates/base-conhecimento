---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 2
titulo: "Criando a estrutura base para os testes do VideoRepository"
duracao: "06:48"
status: transcrita
conteudo_id: 10287
video_id: "e8672275-a9a3-46d8-80a9-1d9a78988b4b"
temas: []
---

# Criando a estrutura base para os testes do VideoRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Abertura do capítulo](../m17-videos-repository/f336-m17-a01-abertura-do-capitulo.md) · [Criando o teste básico do Insert](../m17-videos-repository/f336-m17-a03-criando-o-teste-basico-do-insert.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E bom, nessa aula aqui a gente vai dar o start para a parte de infra ali e iniciar o repositório. Então a gente vai estar iniciando o repositório da nossa entidade e raiz de agregação do vídeo. Belezinha? E vamos lá então. Vamos pegar aqui. A gente já tem alguns repositórios aqui no infra, data, entity framework, repositórios. A gente tem o cache-membro, category, também tem o genre e agora a gente vai criar um novo. Como a gente vem fazendo, a gente vai utilizar o integration. Então eu vou vir aqui no nosso infra, data, entity framework. E também é só passar uma apanhada, né? Essa primeira aula vai ser mais só ali a parte do setup mesmo e aí na próxima aula a gente já estarta codando.

**[00:46]** Essa aula vai ser mais sobre aquela estrutura inicial que a gente sempre faz. Vou vir aqui nos repositórios, criar um novo aqui. Add class, né? VideoRepository. VideoRepository, ok. Belezinha? Seguir como a gente vem fazendo, né? Tem um genreRepositoryTest. Então vai ter um VideoRepositoryTest. VideoRepositoryTest. Beleza. E também o genreRepositoryTestFixer. Então, na verdade o VideoRepositoryTestFixer. Esse carinha aqui. E vamos lá também.

**[01:41]** VideoRepositoryTestFixer, que vai ser a nossa fixer ali. Belezinha? Posso arrancar esse carinha daqui. Também vou puxar esse carinha. E vamos lá então. A nossa fixer, né? A gente já pode... Na verdade a gente precisa herdar ela. Vamos só ver se a gente tem uma fixerBase aqui. É, tem a BaseFixer, né? A gente vai herdar a BaseFixer que a gente fez aqui. Ok, a gente herda aqui de uma BaseFixer. Vamos só trazer aqui da usingBaseFixer. Beleza. E aí também a gente cria a nossa FixerCollection.

**[02:26]** Então, vou ver aqui. Pode ser public mesmo, public class. VideoRepositoryFixerCollection. Vai herdar isso aqui. FixerCollection, né? CollectionFixer na verdade. E aí vai receber esse cara aqui. E aí a gente simplesmente... Só... Abre e fecha. Só quebrar aqui pra ficar um pouco mais fácil, né gente? Conferir o código. Ok, então aqui também vai ser public. Herdar a nossa BaseFixer. Acho que a gente pode deixar aqui.

**[03:12]** E até então a gente não vai ter nenhuma implementação aqui por enquanto. Vai ser só mesmo pra deixar aqui. Aqui também a gente precisa avisar que é uma FixerDefinition, né? Definition, CollectionDefinition na verdade. E aí a gente passa aqui. NameOf esse cara. Nosso Copilot aqui já conseguiu preencher pra gente. Vamos então voltar lá no nosso teste. E aqui a gente precisa colocar esse cara. Primeiramente aqui tem que ser public, né? Public. Vamos ver essa galerinha toda aqui. Beleza. Vou quebrar aqui. E esse cara aqui a gente tem que colocar na Collection. Collection.

**[03:57]** E aí a gente faz a mesma coisa. NameOf. Na nossa Fixer. Perfeito. Bom, por hora é isso aqui. E a gente vai criar a estrutura base aqui pro nosso primeiro teste. Então vamos lá. Nosso primeiro teste a gente vai começar com Fact. Fact. E aí aqui a gente pode na verdade também, né? Colocar aqui o DisplayName. E a gente vai começar com um... Com um Insert mesmo, né? E aqui então a gente vai chamar de Insert. NameOf. Insert.

**[04:44]** Beleza, não tem, né? Então a gente vai criar o Insert aqui. Vai ser um public, por enquanto dois. Insert. E aí a gente trabalha com ele aqui. Então até aqui tudo certo. Aqui também a gente vai fazer um Trade. Trade. Aqui é Integration, né? Integration. Barra. Infra. Data. E aqui a gente põe o nosso vídeo repositório. Repositório. Acho que é isso, né? Vamos só confirmar aqui no Genera. Se foi isso mesmo. Na verdade não é aqui, né? Deixa eu só confirmar. Nosso GeneraTest.

**[05:31]** Integration, né? Infra.Data. GeneraRepositório. Repositório. Exatamente isso. DisplayName. NameOf. Integration. Infra.Data. Ok. Esse carinha aqui já está pegando, né? Lá. Aí vamos fazer só aqui um ponto. Should. E um, né? Só pra gente ver se está rolando belezinha. Eu venho aqui no teste. Pegar o nosso teste. Na verdade todos aqui, né? A gente pode pegar. Mas vamos tentar achar o nosso... O nosso cara aqui que é o vídeo repositório. ApplicationUseCases. UseCases. Na, na. Tref. Ok. VídeoRepositório. Esse cara aqui mesmo. Venho aqui no Insert.

**[06:16]** Senta a roda esse cara. E está lá. Está passando, né? Esperava que um fosse um. Um é um. Então, belezinha. Bom. Quanto à estrutura base aqui do nosso repositório, né? Que era a estrutura inicial que a gente ia fazer. Está belezinha. Esses dois carinhas, né? O vídeo repositório e teste. O vídeo teste e fixture também. Herdando já da fixtureBase. Na próxima aula a gente parte então para de fato implementar. Belezinha? Muito obrigado por estar comigo mais uma aula. E até a próxima. Abração.

---

← [Abertura do capítulo](../m17-videos-repository/f336-m17-a01-abertura-do-capitulo.md) · [Criando o teste básico do Insert](../m17-videos-repository/f336-m17-a03-criando-o-teste-basico-do-insert.md) →
