---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 15
titulo: "Implementando o retorno do relacionamento no search do GenreRepository"
duracao: "09:59"
status: transcrita
conteudo_id: 8484
video_id: "6abbcc23-65ed-4dd9-85e4-ce7d11f53bc1"
temas: []
---

# Implementando o retorno do relacionamento no search do GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Testando o relacionamento retornado pelo search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a14-testando-o-relacionamento-retornado-pelo-search.md) · [Testes de listagem vazia no search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a16-testes-de-listagem-vazia-no-search-do.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui, a gente vai partir para a implementação do nosso último teste, que a gente escreveu aqui, que é o teste do search com os relacionamentos, né? Então, a gente vai partir para a implementação desse carinha. Beleza? Então, vamos lá. Bom, aqui é a nossa search. A gente não está fazendo nem paginação, nem nada. Só está trazendo até então o que está passando nos testes que a gente escreveu. E está trazendo certinho. E agora a gente está trazendo também os relacionamentos, né? Neste gênero. Como que a gente vai fazer isso? A gente já tem aqui a tabela de relacionamentos. O que a gente vai fazer vai ser... a gente vai fazer uma segunda... uma segunda request dos relacionamentos, né? Os relacionamentos desses carinhas que vieram aqui. Ok? Então, o que a gente vai fazer vai ser...

**[00:45]** um... aqui, né? Eu tenho... já trago eles todos. Então, vai ser um var... var relations... vai ser igual a... ao nosso... underline... genre categories... ponto... var... e é onde? var... a minha relation é o... relation... onde é a minha relation... ponto... genre id... opa... var relation... opa... var... relation... ponto... id...

**[01:30]** esse carinha que vai vir aqui vai ser... as minhas relations, né? Vou tentar pegar... relation dos... ah, tá faltando aqui... relation... então, relation... deixa eu pegar aqui que eu acho que eu escrevi alguma coisa errada... relation... ponto... e aqui eu vou ter o meu... genre id. Na verdade, aqui o que eu vou fazer, então, vai ser pegar os meus genres... vou pegar os id dos meus genres que vieram, né? genres... ponto... na verdade, select... select... vou pegar somente os id desses genres... que vai ser o... genre... ponto... id...

**[02:15]** e aqui um ponto flich... flich... então, aqui estão os id dos genres... que eu quero... na verdade, eu vou até para ficar melhor, ficar mais legível... vamos quebrar esse cara aqui... antes, né? var... genres... id... vai ser igual esses caras aqui, né? os id dos gêneros... então, o que eu preciso é somente... as relações... que... tem gênero... que eu já tenho o id do gênero, né? por exemplo, ah... vou ter n relações lá... mas, boa parte delas... não estão nessa consulta, né? eu estou consultando somente os gêneros dessa página... ou alguns gêneros... então, aqui eu vou em... genres.ids... ponto... contains... e trago esse cara... ponto... contains... coloco esse cara aqui...

**[03:02]** opa, na verdade, contains... então, ok... as relações, né? aonde... os gêneros.ids, né? e esse cara está com x nos gêneros.ids... que é isso que eu quero que ele traga... e aqui eu vou dar um... toListAsync... ok... então, aqui vai gerar a lista, né? vou dar uma wait... ok, gerou a lista... eu vou pegar essa lista... agrupada pelo gênero, né? porque até aqui... até então, eu trouxe tudo... eu vou fazer var... ah... relations... by... gênero.ids.groups... e vou agrupar esses carinhas que eu trouxe, né? então, eu vou fazer... relations... ponto... groupBy... e aqui eu passo, né? x...

**[03:47]** x.gênero.ids... eu quero agrupar... pelo... pelo id do gênero, né? beleza... então, aqui eu já fiz um agrupamento, né? por que um agrupamento? porque agora vai ser mais fácil... eu faço um forEach nos grupos, né? e aí... agora o meu forEach vai... instartar, né? partir do meu relations... porque vai que... alguns gêneros não têm relacionamentos... então, não precisaria participar desse forEach... então, eu vou fazer o forEach... baseado no meu relations... e aí eu só pego mesmo... os gêneros... que fazem parte... desse gênero.ids aqui... bom, vocês vão entender já já... vamos lá, então... vou pegar os... relations desses caras... então, eu vou fazer um forEach aqui... forEach... opa, na verdade... é aqui mesmo... relations... só ver o que esse carinha vai ter aqui...

**[04:34]** toList... ah, é... deveria ter dado um toList aqui... dá pra ele... listar os grupos... toList... beleza, aqui... vai virar a listagem dos grupos... ok... aqui, então... eu já tenho aqui, né... vou fazer um forEach... forEach... relation... group... e para cada relation group... eu vou procurar... o gênero correspondente... daquele grupo de... de relações... pelo id... então, eu vou fazer aqui... o meu gêneros... gêneros... na verdade, eu vou dar um... var gênero... que é o agregado em questão... vai ser igual ao nosso... gêneros... com... find... esse find aqui...

**[05:20]** a gente vai passar o seguinte... vou passar o gênero aqui... gênero... ponto... id... é igual... ao meu group, né... ao meu... relation group... ponto key, né... que é a chave desse agrupamento... foi o... o id do gênero... de fato... ok... então, aqui eu pego o gênero... e aí... para cada categoria... nesse agrupamento, então... vou dar um... relation group... e aí, esse relation group... eu dou um toList... para ele gerar... a lista desse agrupamento... toList... ele for it... e para cada... relação, né... relation... nesse grupo... eu vou... adicionar... no meu gênero...

**[06:05]** vamos lá... então, eu vou ver... gênero... ponto... opa... gênero... ponto... add... categoria... e aí, eu passo, né... relation... ponto... categoria id... categoria... id... categoria id... toList... opa... você deu o toList aqui, né... aí, for it... para cada item... eu vou passar adicionando... para o gênero... ele está falando que o gênero... pode ser nu... a gente até vai... vamos então... só para nos certificarmos... aqui, né... se esse gênero for nu... na verdade, esse gênero... não deve ser nu... em momento nenhum... mas... se ele vier nu... a gente simplesmente... continua aqui o for it... a gente dá um return...

**[06:52]** então... if... gênero... iguaguanu... na verdade, isnu, né... isnu... eu mando um return aqui... só para... eu continuar... então, ele só vai chegar aqui... se o gênero, de fato, existir... então, vamos rodar aí... vamos ver se isso aqui... vai dar certo... vamos rodar esse teste... na verdade, vai dar os dois testes, né... até para a gente garantir... vai dar todos os testes aí... do repositório também... para garantir que nada está quebrando... opa... deu certinho, então... então, realmente... retornou as categorias... daquele carinha certinho... vamos fazer isso aqui... vamos rodar todo mundo... e ver se continua tudo... passando bonitinho... já rodou... nossa, que rápido... vamos rodar de novo... bom, isso... todo mundo passando certinho... ok...

**[07:38]** só para a gente confirmar... poxa... será que está rolando... ou não está rolando... aqui no primeiro... na primeira vez que passar aqui... vamos dizer que eu não... não... não inclua... essas categorias aqui... vamos dizer aqui que eu... ah, não inclui isso... deve ser isso... não inclui... isso... deve ser isso... o teste estaria... iria quebrar... só para garantir que... poxa, realmente está... está testando certinho... vamos lá... isso... quebrou aqui... porque não encontrou... ou seja, ele está... realmente... mandando certinho as categorias... daquele gênero... em questão... belezinha... então, aqui só para dar uma... aqui eu... peguei o generous... daqui... até aqui...

**[08:23]** foi... questão de... pegar... os IDs... desses gêneros aqui... uma vez... que eu peguei os IDs... desses gêneros... então... eu... peguei os relacionamentos, né... aonde... o... nossa, eu fiz aqui... relation... deixa eu pôr... relation... aonde o relacionamento... realmente está batendo aqui... ok... deixa eu só fazer assim... para ficar mais fácil, né... onde o relacionamento... realmente está batendo aqui... com o relacionamento de gênero ID... né... se diz que é isso... então... eu vou trazer todos os relacionamentos... que estão... né... que são referentes a... algum gênero ID... desses gêneros que eu trouxe... uma vez feito isso... eu passo um agrupamento... pelo gênero ID... somente para ficar mais fácil... eu vou fazer um for each... por esses agrupamentos...

**[09:08]** porque aí eu pego o gênero... e já posso adicionar todos os... todas essas... essas categorias, né... ali... pelo agrupamento, né... porque o agrupamento... vem com a chave... sendo o ID do gênero... e... a distagem ali com... os gêneros que eu preciso... na verdade... com os relacionamentos que eu preciso... ok... então... coloquei tudo aqui... e retornei... esses itens aqui lá para o... para o cara que chamou, né... para o... para a clássica aí... que é o componente cliente aí... do nosso repositório... e está tudo belezinha... tudo passando então... né... aqui não passou... só porque a gente rodou de novo... vou botar tudo para rodar de novo... só para garantir... e vamos aí... para a próxima... na próxima aula... a gente entra... na parte da paginação... então... o relacionamento está trazendo... a distagem está trazendo... o total está... está ok até aí... então na próxima aula... a gente parte... para fazer as questões de paginação... beleza...

**[09:53]** bom... muito obrigado por estar... comigo em mais uma aula... espero que você tenha gostado... e até a próxima... abração...

---

← [Testando o relacionamento retornado pelo search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a14-testando-o-relacionamento-retornado-pelo-search.md) · [Testes de listagem vazia no search do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a16-testes-de-listagem-vazia-no-search-do.md) →
