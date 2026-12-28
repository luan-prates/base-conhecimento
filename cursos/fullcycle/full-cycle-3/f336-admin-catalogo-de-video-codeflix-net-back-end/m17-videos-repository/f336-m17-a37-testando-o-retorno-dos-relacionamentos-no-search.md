---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 37
titulo: "Testando o retorno dos relacionamentos no search do VideoRepository"
duracao: "10:14"
status: transcrita
conteudo_id: 10400
video_id: "c9fbeeb8-eb42-4917-8552-565a4b2f90ac"
temas: []
---

# Testando o retorno dos relacionamentos no search do VideoRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Implementando a ordenação no search do VideoRepository](../m17-videos-repository/f336-m17-a36-implementando-a-ordenacao-no-search-do.md) · [Implementando o retorno dos relacionamentos na busca](../m17-videos-repository/f336-m17-a38-implementando-o-retorno-dos-relacionamentos-na.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. E nessa aula aqui a gente vai continuar, então, né? Na verdade, o nosso vídeo repositório de teste... Minto, né? Na verdade, o nosso vídeo repositório e o teste, consequentemente, falta apenas a gente testar a questão dos relacionamentos, né? A questão aí da ordinação tá ok, a questão também da paginação tá ok, a questão da busca pessoal tá ok. Então, bora testar o relacionamento. E pra isso a gente vai pegar aquele primeiro search que a gente tem, getWithAllProperties, na verdade é o search, a gente tem um search aqui, né? E a gente vai fazer ele, só que agora com as propriedades. Então, vamos vir aqui. Na verdade, relacionamentos, né? Perdão, propriedades não, vamos usar relacionamentos.

**[00:45]** E aí a gente vem, search, returns, all, relations, ok? E, belezinha, a gente tem aqui o nosso getExamplesVideoList, ok? Que a gente vai gerar 10, né? Aí a gente vai vir aqui, vai salvar esses caras. Porém, vamos também gerar alguns carinhas. Eu acho que aqui pra cima a gente tem um getWithRelations, né? Deixa eu só ver aqui onde ele tá. Get, getWithAllProperties, deixa eu pôr no getWithAllProperties que a gente botou os relacionamentos também, né? Isso, a gente cadastrou aqui, CacheMembers, cadastrou alguns CacheMembers, alguns categories, alguns gêneros.

**[01:31]** E aí, logo na sequência, a gente foi lá e adicionou essa galerinha, né? Vou comprar esse cara aqui. Esse carinha aqui, só pra gente ver como que tá aqui. E vamos usar o nosso search, returns, all, relations, ok? E eu vou só colocar aqui também, search, returns, all, relations, belezinha. A gente pegou o vídeo, aqui ele já vai direto ali cadastrar o vídeo, mas aqui a gente vai fazer algumas coisinhas antes. Então, vamos voltar nesse cara. De context, né? Peguei o vídeo, ali eu posso... Na verdade, eu vou ter vários vídeos, né? Então, eu posso até fazer um for each aqui nesse cara.

**[02:16]** Vamos lá, var actionableVideo, ok. E aí, a gente criou o contexto aqui. E aí, lá no final, eu vou dar um save no vídeo, belezinha, no actionableVideo. Só que aqui, na verdade, a gente vai ter vários, né? Então, lá no final... E aí, eu vou deixar até pra fora desse cara. Esse carinha... Na verdade, a gente pode deixar aqui, não precisa ser fora, não. Mas é que esse cara, ele vai ter os relacionamentos com o ID, né? Todos os carinhas dentro dele vai ter relacionamentos com os IDs. Então, aqui dentro, na verdade, eu vou fazer um for each. E aí, pra cada vídeo que eu tiver, né? For each video in... Vou aqui, var videos.

**[03:03]** E aí, igual pra embaixo, exampleVideo, var exampleVideo in exampleVideoDist. Aí, a gente vai executar... Opa, o que eu fiz aqui? Aí, a gente vai executar esse cara. E aí, a gente vai trazer esses caras pra dentro. Esses carinhas aqui, por enquanto, acho que a gente... A gente pode trazer, né? Só deixa o save changes fora. Beleza. Ok, e também a gente não vai precisar do vídeo, por enquanto, né? O vídeo a gente adiciona ao final. Eu acho que ficou dois vídeos, né? Acho que ficou algo sobrando. Opa. E aí, ao final, a gente faz esses dois carinhas aqui.

**[03:53]** Beleza, porque o que eu vou fazer, né? Pra todo vídeo que eu passar, eu vou passar aqui colocando novos itens nele. Então, eu vou gerar alguns Cache Members, vou gerar algumas categorias, vou gerar alguns Gems. E aí, pra cada Cache Member, eu vou lá... Criar um New Cache Member. E esse ID aqui, na verdade, vai ser o examplevideo.id. Aqui vai ser a mesma coisa, examplevideo.id. Aqui também, mesma coisa, examplevideo.id. E perfeito. E aqui, ao final, a gente tem esse cara, né? ArrangeDBContext, mas na verdade a gente criou só um DBContext aqui. Vou renomear ele pra esse carinha aqui.

**[04:38]** Deixa eu vir aqui. E a gente renomeia pra seu ArrangeDBContext, que é o que ele é de fato. Beleza, então usem. E aí, a gente vai em todos os vídeos, cadastrando os vários carinhas. Adiciona esses Cache Members, Categories, Gems ali no nosso banco. E, na verdade, a gente também vai ter que adicionar os relacionamentos. Ah, mas já tá aqui, né? Vídeo Categories, Vídeo Cache Members, Vídeo Gems. É, os relacionamentos já estão sendo cadastrados, então a gente... No fim, a gente vai salvar esses carinhas também. Ah, ok. Vídeo Usar de Range e Save Changes. Perfeito. Então, acho que aqui a gente já criou tudo, salvou, e já saiu adicionando também, né?

**[05:25]** A gente passou em todos os itens e passou adicionando carinhas no nosso Example Video List. Então, aqui é o final. Eu vou até colocar pra debulgar, só pra eu ver como que tá o nosso Example Video List. Vamos lá. Vou vir aqui no Test Explorer. E o nosso novo teste é esse aqui. Vou dar um debug só pra ver como que vai chegar aqui. Se ele vai chegar com os relacionamentos, ok. Vamos lá. E... Foi, vai parar ali. A gente pode tirar esse cara daqui, pode tirar esse cara ali também.

**[06:26]** Eles juravam que eu tinha criado aqui o Breakpoint. Acho que eu não criei, acho que eu passei direto. É, ele tá dando que deu certo porque a gente não tá testando nenhum relacionamento, né? Então, ele acabou passando o teste porque ainda tá com o teste sem o relacionamento. Cadê o debug? Vamos ver de novo. É, é pra ele parar aqui. Que boa, parou aqui. Aí a gente consegue vir aqui nos nossos vídeos, Example Video. Vamos pegar o primeiro aqui, ver como que ele tá, se ele tá com relacionamentos. A gente tem aqui, Categories, beleza, 4 Categories, 2 Cash Member, tá com relacionamento, belezinha.

**[07:15]** Vamos voltar ali, pegar o segundo. Ver se também tá com relacionamentos. Ok, Cash Member 2, Categories 4. Cadê o nosso Generous? Aqui, Generous 3. Então, beleza, tá bonitinho. Realmente tá criando e inserindo os relacionamentos nele. E aí, por fim, a gente vai ver se os relacionamentos vieram certinhos, né? E aí, pra testar os relacionamentos, a gente já não precisa mais dessa galera toda aqui, não. A gente pode testar só os relacionamentos. Vamos ver, aqui ele tinha o Generous, Categories, Cash Member. Esses caras são os caras que a gente vai testar. Que boa! Ele vai dar aqui o Items to List e passar em cada item do resultado, né? Então, Result Item. E aí, ele vai lá no Example Videos List, vai pegar o First Order Full, trazer esse cara.

**[08:02]** E aí, vai ver se vai bater o Generous, o Categories e o Cash Member. Então, como que é? Pra gente ver se vai bater, a gente vai precisar primeiro pegar eles, né? Lá do nosso Example Items, né? E a gente já pegou aqui o Examples. Então, a gente já tem o Example Video. Generous, que vai ser um Region List de IDs. Generous should be Equivalent to. E aí, eu posso vir aqui nesse Example Video e pegar o Generous. Generous. Ok. Que ele tem que ser equivalente, né? Eu posso falar aqui, como eu testei ali se era no em cima. Na verdade, eu acabei testando o cara errado. Na verdade, eu deveria testar esse cara aqui.

**[08:48]** E boa. Então, Certificate não vai ser Null. E a mesma coisa que eu faço por debaixo aqui também. Eu testo o Categories. Mas já não precisa ver esse cara. E aqui embaixo também, eu testo o nosso Cash Member. Cash Member. E aqui embaixo também, eu testo o nosso Cash Member. Cash Member. Belezinha. Deixa eu ver esse cara aqui. O que ele está reclamando aqui? Vamos ver. Canals Convert System Collection to Next Region with B2 String. Opa. Should be Equivalent to, né? Should be Equivalent to. Entende agora para dar certo.

**[09:34]** Vamos voltar aqui. Entende agora para dar certo. Vamos voltar esse cara para ver agora o que ele vai dar. Vamos ver aqui nos testes. Faldo ele. É para ele reclamar, né? Falar, poxa, eu esperava que o retorno aqui da listagem tivesse tantas categorias, tantos Cash Members. E não veio, né? Expected Result Items Generated to be a Collection with 4 Items. 4 Itens. But found an empty collection. Ok. Ele não trouxe nada. E é isso mesmo que a gente precisava para o teste. Então o teste está feito. E agora na próxima aula a gente parte para implementar para ele de fato trazer esses relacionamentos. Belezinha? Muito obrigado por estar comigo mais uma aula e até a próxima. Abraço. Valeu.

---

← [Implementando a ordenação no search do VideoRepository](../m17-videos-repository/f336-m17-a36-implementando-a-ordenacao-no-search-do.md) · [Implementando o retorno dos relacionamentos na busca](../m17-videos-repository/f336-m17-a38-implementando-o-retorno-dos-relacionamentos-na.md) →
