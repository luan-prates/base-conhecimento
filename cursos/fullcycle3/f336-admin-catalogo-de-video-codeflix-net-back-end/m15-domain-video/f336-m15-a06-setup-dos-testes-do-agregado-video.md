---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 6
titulo: "Setup dos testes do Agregado Video"
duracao: "05:17"
status: transcrita
conteudo_id: 9497
video_id: "a6b9371b-1218-4a36-8482-424d7cef5071"
temas: []
---

# Setup dos testes do Agregado Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Sobre o storage dos arquivos](../m15-domain-video/f336-m15-a05-sobre-o-storage-dos-arquivos.md) · [Primeiro teste do agregado Video](../m15-domain-video/f336-m15-a07-primeiro-teste-do-agregado-video.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. E nessa aula a gente vai dar start na parte prática da nossa raiz de agregação do vídeo, beleza? Vai ser bem, bem massa, vai ser uma raiz de agregação bem complexa, vai ser a maior até aqui. Então vamos passo a passo, a gente vai fazer de pouquinho em pouquinho. E bora lá, a gente vai seguir o TDD como sempre. Então vamos aqui no teste, a gente vem aqui nos testes unitários. Pego o domínio, Entity. A gente já tem várias outras, a gente cria aqui então a nossa estrutura. Essa aula aqui vai ser fazendo o start-up dos testes, e aí na próxima aula a gente estarta realmente fazendo os testes. Vamos lá, vídeo, beleza. Opa, acho que eu saí aqui da... Era pra ser aqui dentro do Entity, né? Vamos lá.

**[00:45]** Beleza, agora a gente vem fazendo, né? Um gênero é teste e um gênero é teste fixo, a gente vai criar um vídeo-teste e um vídeo-teste fixo. TDD, class. Vamos lá, class, vídeo-teste. Vídeo-teste. E um vídeo-teste fixo. Aqui, adicionar uma class. Ok. Vídeo-teste fixo. Ok, um vídeo-teste e um vídeo-teste fixo. Belezinha? Aqui na fixo primeiro, né?

**[01:30]** A gente remove toda essa galerinha aqui. Beleza. Bom, eu vou colocar como public. E aí a gente vai ter aqui... Esse cara, na verdade, ele vai herdar do BaseFixer. BaseFixer, ok. Eu vou trazer aqui esse cara. Belezinha, já trouxe ele. E eu vou também, aqui, criar a classe do nosso VideoTestFixerCollection. VideoTestFixerCollection. Que vai herdar do nosso ECollectionFixer, né? Sendo vídeo aqui, na verdade. VideoTest. Minto, na verdade, VideoTestFixer mesmo aqui.

**[02:16]** Ok. Vou importar. Bom, belezinha, esse cara aqui eu não preciso implementar nada. Só deixar aqui. E aqui, beleza, também, a BaseFixer está aqui. Eu vou apenas colocar aqui, então, o nosso Collection, né? NameOfVideo. Na verdade, aqui é o CollectionDefinition, né? E aqui é VideoTestFixer, na verdade. NameOfVideoTestFixer. Ok. E aqui nesse carinha, bom, por enquanto, a gente não vai ter nada. Conforme a gente for evoluindo, a gente vai trazendo aqui o que a gente for precisando, ok? Ok, então, vamos aqui no nosso teste. Vou remover também toda essa parte que a gente não precisa. E colocar aqui como público também, né?

**[03:02]** Que é a classe de teste, então vai precisar. Esse cara aqui, ele vai ter o Collection aqui em cima, né? Collection. BlackUnit. Collection. Esse Collection aqui vai ter o NameOf do nosso VideoTestFixer, ok? Collection, VideoTestFixer, belezinha. E, bom, aqui então eu sei que eu vou receber, né? É um VideoTestFixer. Vamos ver se o Copilot aqui entendeu certo o que eu ia fazer. Ok, VideoTestFixer eu vou receber aqui. Beleza, ele realmente entendeu. Eu vou deixar aqui no jeito. Bom, o nosso primeiro teste, né? Vai ser ali a extensão de uma classe de vídeo normalzinha. Então, eu vou criar um Fact aqui, também já vou criar um Trait.

**[03:51]** Trait. Aqui ele acabou criando algo muito louco, né? CategoryVideo. Se eu não me engano, é Domain. E aí a gente tem vídeo aqui. Mas eu vou acabar tendo que olhar na outra só pra confirmar. E aqui a gente tem um DisplayName também. DisplayName. Igual. NameOf. E aqui é o Instantiate. Instantiate. Só o Instantiate já tá ok, já passa, né? Porque é o teste de vídeo. Então Instantiate vai ser o vídeo. Instantiate. Que vai ser aqui então o nosso Public. Public void Instantiate. E aí aqui a gente traz o nosso método, ok?

**[04:37]** Deixa eu só confirmar aqui em outro... Um Genre, por exemplo. Como que a gente tá fazendo aqui? Domain. Genre. Traço. Aggregate. Ok? Então vai ser Domain. Vídeo. Traço. Aggregate. Ok. Beleza. Bom, essa aula aqui é mais só pra gente fazer o setup mesmo. Foi esse setup aí que a gente fez, né? Criando aqui a nossa VideoTest. VideoTest Fixer Collection. VideoTest Fixer. E na próxima aula a gente parte pra escrever o nosso primeiro teste então. Beleza? Bom, muito obrigado por estar comigo nessa aula. E até a próxima. Abração. Valeu.

---

← [Sobre o storage dos arquivos](../m15-domain-video/f336-m15-a05-sobre-o-storage-dos-arquivos.md) · [Primeiro teste do agregado Video](../m15-domain-video/f336-m15-a07-primeiro-teste-do-agregado-video.md) →
