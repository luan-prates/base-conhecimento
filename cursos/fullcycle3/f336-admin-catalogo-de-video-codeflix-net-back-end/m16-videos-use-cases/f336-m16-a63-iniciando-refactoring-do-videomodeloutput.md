---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 63
titulo: "Iniciando refactoring do VideoModelOutput"
duracao: "09:22"
status: transcrita
conteudo_id: 10120
video_id: "ffb46fe0-849c-48ea-824c-97709201f8c3"
temas: []
---

# Iniciando refactoring do VideoModelOutput

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Verificando os casos de resultado vazio no ListVideos](../m16-videos-use-cases/f336-m16-a62-verificando-os-casos-de-resultado-vazio-no.md) · [Finalizando o refactoring do VideoModelOutput](../m16-videos-use-cases/f336-m16-a64-finalizando-o-refactoring-do-videomodeloutput.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui, eu vou estar trazendo um ponto. Na última aula, a gente já testou tanto o ListVideos, né? Vamos lá. No caso feliz do ListVideos, a gente verificou se está passando tudo certinho. E no caso da lista vazia, a gente verificou se realmente ele estava trazendo vazio. Bom, são esses dois testes que a gente precisava, por enquanto, realmente. Cadê a visitagem? ListVideos, né? ListVideos. Tudo passando aqui, bonitinho. ListVideos e o ListVideos returns empty when there is no video, né? Quando não tiver vídeo, retorna vazio. É o que está acontecendo, né? Sem dar exception, sem dar you. Nesta aula, a gente vai abordar um outro ponto, que é o contrato ali estabelecido com o pessoal, com o front-end, foi esse contrato aqui.

**[00:48]** Depois de algumas conversas, a gente chegou nesse contrato que difere um pouquinho do que a gente fez ali, né? Na verdade foi por questão de simplificar e agora a gente trazer realmente essa mudança. Então, vou só aumentar aqui um pouquinho. Vamos ver as coisas só para mostrar. O contrato que a gente vai retornar para o nosso front vai ser isso. Vai ser o ID, Title, a Description, onde o lançamento está aberto, o Rating, a Duração, Created At, Categories, Genres, Categories na verdade, Categories, Genres, Cache Members e os Arquivinhos de Thumb, né? O nosso Thumb File URL, Banner File URL, Trailer File URL e Video File URL, né?

**[01:36]** Esse é o exemplo do que o nosso front espera. E se a gente vir aqui, ele espera que a gente não retorne apenas o ID. Isso daqui é da listagem, isso aqui é um carinha que vai ser retornado na listagem, ok? Ah, e também nos detalhes, né? Esse aqui é um carinha que vai ser retornado tanto nos detalhes quanto na listagem. Mas só na listagem que a gente vai precisar do nome mesmo. Nos detalhes, no restante, a gente vai retornar um nome vazio porque não vai ser usado ali na tela. Mas na listagem vai acabar sendo usado o nome da categoria, sim. Também o nome do gênero vai acabar sendo usado na listagem. Então, na listagem em específico a gente vai precisar retornar mais dados sobre o gênero, sobre o Cache Member. E pra gente manter um objeto só de retorno, a gente vai manter o mesmo objeto. Porém, naqueles Use Cases que a gente precisa retornar somente o ID, a gente não vai trazer esse cara.

**[02:25]** Nos Use Cases que a gente precisa retornar tudo, a gente traz esse cara. Então ele vai ser inalugou, ok? E bom, bora trabalhar assim, né? Bom, a diferença aqui, a diferença que a gente tem é a questão, esse restante aqui a gente já tá trazendo, belezinha? Aqui também a gente tá trazendo Thumb File URL, Banner File URL. Se a gente for ver, acho que somente os nomes que a gente vai precisar dar um pequeno ajuste. Deixa eu deixar aqui. Se a gente vir aqui o nosso Output, aqui da listagem, por exemplo, né? A gente tá com Thumb, com Banner, com Thumb Help, com Media, com Trailer. Porém, a gente vai precisar trazer, na verdade, né? A gente vai precisar somente mudar aqui Thumb File URL, Banner File URL, Trailer File URL, Video File URL. E também aqui, na verdade, faltou, mas também tem o nosso Thumb Help File URL.

**[03:17]** Então, a gente vai mudar, vai colocar esse sufixo aqui nos nossos Outputs. E o restante aqui em cima tá tudo ok, né? Opened Rating, etc, tá ok. Talvez a gente precise passar isso aqui pra String, mas aí a gente deixa pra gente ver mais na frente. Por enquanto, a gente só foca nessas duas alterações. A primeira é, além do que a gente estava trazendo até então, uma rede de IDs aqui. Na verdade, vai ter que ser uma rede de objetos, onde a gente vai ter o ID e o Name. Igual a gente já fez, eu acho, no Cache Member ou no Category, se eu não me lembro. Na verdade, eu acho que na relação Gênero com Category, a gente acabou tendo que fazer isso também. Ok? E aqui, essa questão aqui, a gente vai colocar o File URL. Então, primeiro, vamos só fazer esse aqui, é o mais simples, né? Adicionar o File URL ali na frente, Thumb File URL, Banner File URL, Trailer File URL.

**[04:06]** E Video File URL. E aí, a gente, na próxima aula, parte pra fazer um Refactoring desse cara aqui. Pra gente, realmente, trazer o Name também. E aí, a gente vai precisar alterar o Use Case, vai alterar algumas coisinhas aí. Mas vamos lá, vamos por partes, né? Então, aqui. Nosso Output, na verdade, vai ser Thumb. Aí, a gente pode mudar com R, né? Poderá mudar em outro lugar. Thumb, File, URL. Ok? Nosso Banner vai ser a mesma coisa. Banner, File, URL, ok. Esse cara aqui, mesma coisa, House. File, URL, ok.

**[04:56]** Mídia. Na verdade, Mídia, em vez de Mídia, vai ser Video File, né? Opa! Outro R, né? Pra ele mudar em outro lugar. Vídeo, File, URL, ok. Bom, o próximo carinha que a gente tem aí é o nosso Trailer, né? Então, o Trailer vai ser, realmente, Trailer, File, URL. Trailer, File, URL. Então, Thumb File URL, Banner File URL, Timeout File URL, ok. Ok, aqui a gente já mudou tudo o que a gente precisava. Bom, vamos trazer ele de novo. Colocar aqui lado a lado.

**[05:42]** Beleza, os carinhos aqui estão ok. Só dar uma olhada nos carinhos de cima, né? O ID, o Title, Created Edge está aqui. Description, Year Launched, ok. Opened, ok. Rating, Duration, ok. Created Edge, boa. Somente o Duration, perdão, né? O nosso Rating. Então, vamos já trocar ele pra String, né? Porque, pelo que a gente viu, apesar de que... É, o Return, vamos ver lá como seria. Acabaria sendo Return. É, acabaria que se a gente só converter pra String vai vir o Rate 10. Porém, a gente fez, né? A gente fez aqui o nosso... O nosso conversor, aqui.

**[06:29]** Que é o nosso Rating Extensions, né? Que ele pega o Rating e traz ele pra... Pra esse, né? Pra ToStringStyle, não. ToRating. É, na verdade ele é do ToStringStyle, né? Que ele pega o Rating e traz pra os nossos... As Strings correspondentes, aí. Então, a gente vai usar ele mesmo. Então, aqui, esse cara, eu já coloco ele como sendo String. String, ok. Rating. E aqui... Na verdade, ao invés de ele... Me retornar aqui, esse cara com o menu. Eu vou dar um ponto toStringStyle. Que tá o... Que tá o símbolo, né?

**[07:15]** Em formato de String. E aí ele vai trazer String. Porém, alguns dos nossos testes vão quebrar aqui. Se a gente olhar. Eu vou até botar todos. Bom, ok. Já começou aqui. Vamos rapidinho aqui, já. Resolvendo esses carinhas. Esse carinha aqui, tá esperando pro Rating, né? Se fosse o Rating aqui. Porém, a gente vai ter que fazer um ToStringStyle aqui também. ToStringStyle. Somente pra bater eles. Agora eles vão conseguir bater. Só ver se vai sair esse erro aqui. Beleza. O próximo cara. Bom, no fim vai ser exatamente igual. Esse carinha aqui também. ToStringStyle. Opa.

**[08:00]** Style. Beleza. I'm sorry. This does not contain a definition for me. Na verdade, né? Também vai ter essas outras questõezinhas do mídia. Enfim. Esses outros pontos aqui. Eles terão apenas a questão dos nomes. E já sabem aqui. Por eu ter renomeado com Ctrl-R-R lá. Ele deveria ter renomeado em todos os lugares. Mas, enfim. Já expliquei pra vocês. Essas alterações que a gente vai fazer. A gente bateu o contrato ali com o pessoal do front novamente. Então a gente vai acabar alterando. Um pouquinho aí esse contrato. E, na verdade, eu vou fazer esse efeito. A gente já alterou esses campos aí do file URL. E também do rating.

**[08:45]** Na sequência, eu não vou fazer isso em aula. Porque vai ser algo meio moroso ali. Fechando essa aula aqui. Eu vou fazer aqui todo esse refactoring. Já ajustar esses testes aí. Só pra eles passarem. E na próxima aula a gente já puxa o... Ali o nosso... A nossa alteração que a gente vai fazer. No retorno dos IDs. Que não vai ser só mais os IDs das relações. Vai ser também o ID com o nome. Beleza? E aí eu faço aqui essa alteração. E coloco no commit. Que vai ser o commit dessa aula. Se vocês viram ali. Todas as aulas tem um commit. Então o commit dessa aula já vai estar com o refactoring total. Beleza? Bom, obrigadão por seguir mais uma aula. E até a próxima. Valeu, abraço.

---

← [Verificando os casos de resultado vazio no ListVideos](../m16-videos-use-cases/f336-m16-a62-verificando-os-casos-de-resultado-vazio-no.md) · [Finalizando o refactoring do VideoModelOutput](../m16-videos-use-cases/f336-m16-a64-finalizando-o-refactoring-do-videomodeloutput.md) →
