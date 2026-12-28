---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Videos"
aula: 2
titulo: "Comecar a modelagem mais testes com tdd da entidade de videos"
duracao: "11:07"
status: transcrita
conteudo_id: 11683
video_id: "1eb749ba-9b73-40d3-9b7b-e00648bb4deb"
temas: []
---

# Comecar a modelagem mais testes com tdd da entidade de videos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Videos](f339-m17-videos.md)

← [Boas-vindas ao módulo de videos](../m17-videos/f339-m17-a01-boas-vindas-ao-modulo-de-videos.md) · [Criar enum e objetos de valor da entidade de videos](../m17-videos/f339-m17-a03-criar-enum-e-objetos-de-valor-da-entidade-de.md) →

## Transcrição

**[00:00]** então agora vamos na prática começar a modelagem da nossa entidade de vídeos mas antes disso vamos começar obviamente pelo nosso teste essa entidade de vídeo como ela é mais complexa, ou seja, tem mais recursos nela eu vou procurar a gente fazer passo a passo, manual vamos lá eu venho aqui dentro de testes Unity Core e vamos ver se é essa mesma estrutura que temos aqui para os outros que eu vou criar aqui vídeo e dentro de vídeo nós temos nosso Domain dentro de Domain nós temos nossos Entities, que são as entidades relacionadas a vídeo e aqui nós temos o vídeo não esqueça do sufixo UnityTest Unity é opcional mas é interessante para a gente saber o que é esse arquivo beleza, deixa eu ver se fiz a estrutura certa aqui Domain Entities é isso aí beleza, então o que que eu vou fazer vou fazer de namespace já que é um arquivo do test vamos trabalhar com essa tag de testes e vamos lá então a primeira coisa que a gente faz aqui eu vou fazer aqui o nosso BeforeHit ou seja, antes de cada eu vou criar um novo objeto de vídeo só para a gente trabalhar com essa carinha então aqui eu vou trabalhar com uma Arrow Function e aqui a gente faz o nosso ThisVideo ReceivedNewVideo vídeo ainda não existe, a gente vai definir o namespace dele aqui agora

**[01:42]** já vamos definir o namespace dessa carinha vai estar dentro de For Domain For VideoDomainEntity então basicamente aqui provavelmente porque essa class não existe então o que a gente pode fazer agora em nosso BabySteps a gente vai lá e cria essa entidade nesse pref, então vamos fazer isso aqui dentro de Cor aqui aqui é o vídeo aqui dentro de vídeo então a gente vai criar Domain vai ter a parte de domínio de vídeo e aqui nós vamos ter a nossa Entity e aqui nós vamos ter o nosso vídeo definir o namespace dele pronto, provavelmente já para de dar erro porque já encontrou esse arquivo Entity Video perfeito então o que o vídeo a gente vai ter, temos várias propriedades eu vou começar a definir as propriedades aqui no vídeo e depois a gente vai trabalhar então aqui as propriedades do vídeo vamos definir com o nosso construtor então nós temos primeiramente uma String

**[03:22]** um Protect String para ser o título do vídeo vamos ter outra para ser a Description vamos ter outra String também, na verdade agora inteiro para ter o ano, ano de lançamento YearLaunch vamos ter aqui uma duração vamos ter também, além da duração um Pool para identificar se foi lançado ou não então um Operate vamos ter também um outro aqui nós temos um Rating por enquanto eu vou colocar uma String mas eu quero que ele seja um objeto de valor então aqui um Rating agora eu vou deixar ele String vou deixar ele aqui comentado para não esquecer esse cara só para continuar na ordem aqui depois a gente tem o nosso clássico o ID, deixa eu clicar para baixo porque ele é opcional então temos aqui o nosso o ID, importar aqui o nosso objeto de valor o ID o valor de full vai ser NULL o que mais que a gente tem aqui temos agora um outro valor opcional vou copiar aqui já tem um valor de full é o Publisher para identificar se está publicado ou não o valor de full é FALSE temos aqui agora um DateTime

**[05:02]** que também é opcional DateTime esse o ID aqui é opcional também, é importante deixar assim o nosso é um valor de full de NULL colocar aqui o nosso DateTime importar aqui o DateTime o que mais a gente tem agora nós temos a mídia do vídeo que no caso temos a imagem esse é o cara que vai ser um objeto de valor vou deixar ele previamente pronto ele aqui ele vai ser como eu disse um Menu e esse aqui vai ser um objeto de valor do tipo Image, que pode ser opcional pode informar ou não justamente para Thumb File vai devolver a imagem porque esse carinha não existe vamos ter essa mesma dinâmica aqui para o ThumbHalf que é a própria Thumb do vídeo só que ao meio para caber em diferentes resoluções temos também o Banner File e o o de imagem é apenas essas três e vamos ter outra também de vídeo

**[06:42]** esse objeto de valor é tudo bonitinho para todas as informações do vídeo e a própria mídia do vídeo vou chamar até de Mídia que significa se o vídeo é própria entidade se é objeto de valor temos o Trailer TrailerFile e nós teremos também além do TrailerFile, temos também o VideoFile, que é o vídeo do vídeo vou chamar até de MediaFile se eu quisesse por ora são essas propriedades aqui, depois o que a gente tem que fazer, criar esses Enums e os objetos de valores não esqueci nada já vamos definir aqui o nosso construtor bonitinho e por exemplo aqui eu vejo, se o ID eu verifico se ele tem um valor se ele tem um valor eu recebo ele mesmo caso contrário, a gente gera um novo ID porque é um novo registro então a nossa própria entidade devolve esse objeto, é importantíssimo mesmo para o CreateAt verifico o CreateAt tem algum valor?

**[08:02]** se tem retorna ele, caso contrário a gente gera uma nova data, então faço new DateTime perfeito e depois aqui a gente chama a nossa Validation a nossa entidade está previamente pronta, o que a gente pode fazer só para encerrar essa aula já quer aqui o nosso teste? nesse teste, qual é a ideia dele? é que a gente já testa o construtor eu vou testar o construtor vou chamar aqui constructor equals and getters and setters vamos testar as acessibilidades das propriedades também as propriedades que a gente espera o que a gente faz aqui?

**[09:00]** eu faço um expect esse expect a gente pega aqui o nosso desvídeo e eu espero que ele tenha as propriedades, então faço um toSaveProperties e aqui a gente passa um array com quais propriedades que eu espero que ele tenha então eu espero que ele tenha posso passar essas propriedades aqui deixa eu copiar por enquanto aqui obviamente vai dar erro, tem que dar erro mesmo vou remover tudo aqui e pronto então com isso aqui a gente já consegue validar se tem essas propriedades, depois tem que passar aqui os valores obrigatórios então já vamos passar aqui também, já para deixar esse teste bem caminhado, que são título, descrição de lançamento, então vamos passar aqui item a próxima informação vou passar descripção do vídeo agora eu tenho que passar o ano de lançamento year of launch vai lá para frente e

**[10:40]** installation um valor qualquer aqui open up and true, perfeito então que o nosso teste salvado obviamente não vai passar não tem que passar mesmo, porque não tem todas essas propriedades declaradas, porque boa parte delas estão comentadas aqui, mas já é o caminho

---

← [Boas-vindas ao módulo de videos](../m17-videos/f339-m17-a01-boas-vindas-ao-modulo-de-videos.md) · [Criar enum e objetos de valor da entidade de videos](../m17-videos/f339-m17-a03-criar-enum-e-objetos-de-valor-da-entidade-de.md) →
