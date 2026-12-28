---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Integrando API e Components"
aula: 11
titulo: "Movie Search 1"
duracao: "10:18"
status: transcrita
conteudo_id: 11999
video_id: "744043c6-b2a9-4d79-a744-5cabb8963eae"
temas: []
---

# Movie Search 1

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Integrando API e Components](f331-m03-integrando-api-e-components.md)

← [Movie Card Info 3](../m03-integrando-api-e-components/f331-m03-a10-movie-card-info-3.md) · [Movie Search 2](../m03-integrando-api-e-components/f331-m03-a12-movie-search-2.md) →

## Transcrição

**[00:00]** Fala galera, como é que vocês estão? Espero que vocês estejam muito bem, e eu estou muito bem. Seja muito bem-vindo, seja muito bem-vinda a mais nas nossas aulas. Galera, vamos dar continuidade, agora que a gente já terminou ali a parte de card, né, já tratando ali de como mostrar os nossos filmes. Uma das partes interessantes é a gente trabalhar agora com a parte de busca. Então assim, vamos dar uma olhadinha aqui como é que tá os nossos componentes, como é que tá a nossa interface, como é que a gente vai passo a passo criando ali o nosso componente busca e já fazer a nossa página de resultados também. Beleza? Então vem aqui comigo e vamos lá, sem mais delongas, pôr a mão na massa. Olha só, esse aqui é o nosso projeto, olha só como o nosso projeto tá ficando legal. Fechei essas outras abas aqui, tá? Então, nosso projeto já tá ficando bem bonito, bem da hora e bem rápido também. Então a gente pode ver aqui que eu já tenho as minhas chamadas pra minha API sendo já feitas aqui dentro do Next, né, essas chamadas já sendo feitas aqui na parte do server side.

**[00:53]** Então, muito da hora, bem legal. O que a gente pode fazer agora, eu quero que aqui do lado do meu profile eu tenha um componente de busca. Então vamos criar ele agora. A primeira coisa que a gente vai fazer, a gente vai vir aqui dentro do componente header da nossa aplicação. E olha só, a gente já tem um espaço aqui onde a gente faz o display da logo do projeto, dos links, e aqui a gente tem onde a gente faz o display do nosso user profile. Se eu comentar ele aqui, ele vai remover esse componentezinho aqui. Então eu acho que aqui é o perfeito lugar pra gente colocar o nosso formulário de busca. A primeira coisa que eu vou fazer, eu vou criar uma div aqui. E nessa div, a gente já vai também copiar o mesmo estilo que a gente tinha aqui nessa div anterior de espaçamento, porque ele vai servir também aqui pro nosso user profile. Logo em seguida, a gente tem que criar um formulário onde a gente vai efetuar a nossa busca.

**[01:43]** Então a gente vai ter um form. Nesse form aqui a gente vai ter algumas classes também. Então eu vou simplesmente dizer que ele vai ser um flexbox. Então class name. A gente vai ter aqui que os itens vão estar centralizados, que ele vai ter um espaçamento no eixo x de 2. E aqui a gente vai ter um botão. Então, botão. A gente vai ter esse botão aqui. Acho que foi faltando fechar aqui essa classe. Beleza. E aí, aqui, a gente pode fechar o formulário, a gente pode fechar o botão também. Dá pra deixar organizado. E a gente vai ter aqui um botão. Tipo submit. E esse botão, ele vai ter um ícone dentro dele.

**[02:36]** Então eu vou importar esse magnified glass icon da minha biblioteca de ícones. Vou dizer que ele vai ter um tamanho 6, um argor 6, e que ele vai ser cinza. Vou salvar aqui por enquanto só pra gente ver como é que tá ficando. E olha só, a gente tem aqui o nosso ícone de busca. Olha só que legal. E ele já tá, tem um botão do tipo submit. Perfeito. E aí com isso agora aqui a gente vai ter o nosso input de busca. Então ele vai ser do tipo search. Eu vou copiar, a gente já tem ele meio pronto aqui. Então, vamos aqui. A gente vai dar um tipo pra ele, vai ser do tipo busca. Ele vai ter um ID search. E aí o placeholder vai ser search. Como a gente vai tratar ele aqui, como ele é um use client, ou seja, como ele já tá rodando do lado do client, a gente pode colocar um estado aqui pra lidar com esses valores.

**[03:23]** Então logo aqui a gente pode vir aqui e dizer que eu vou ter um use state pro meu search term. E aqui a gente vai ter os nossos handlers, que é quando o state mudar a gente simplesmente passa o valor pra ele. E também o caso de quando a gente precisar submetê-lo no nosso formulário. Então, por exemplo, aqui eu posso ter o meu onSearch. Aliás, eu posso fazer um submit aqui. Um submit. E a gente passar um onSearch aqui e a gente traz esse handler aqui pra ele também. Simplesmente submeter o nosso formulário.

**[04:09]** Por enquanto a gente vai dar só um console.log. Outro termo que foi buscado e olha só que legal. Agora a gente criou um formulário que ele tem um estado e esse estado é passado pro meu cliente. Então aqui ele vai dar o meu console.log de acordo com o que eu passar aqui pro meu client. Então se eu vier aqui e digitar Batman, ele vai trazer esse resultado pra cá também. Deixa eu deixar um pouquinho maior pra todo mundo poder ver. Perfeito. Então, tranquilo, agora a gente já tá de fato trazendo esse componente pra cá. Pra deixar ele um pouquinho mais agnóstico, o que a gente pode vir a fazer agora é separar ele de um componente especial que a gente pode chamar de search form. Então como ele é um formulário de busca, eu vou vir aqui agora, vou separar ele.

**[04:58]** Search form vai ser igual a esse carinha aqui onde a gente vai ter os nossos search terms e onSearch. Vou trazer eles pra cá. Aliás, eu vou deixar eles aqui porque eles vão reagir no meu parente, mas eu vou trazer toda a parte de formulário pra esse meu componente. Então eu vou dar um return aqui dentro desse formulário. Beleza? E aí a gente vai ter aqui dentro dele as funções de callback e a gente vai poder tipar elas também. Então a gente vai ter aqui o nosso search term, search term event. E a gente vai ter também o nosso onSearch.

**[05:50]** Maravilha. Com isso a gente pode vir aqui agora e transformar esse componente, trazer ele pra cá, fazer uma refatoração básica. Ele deve funcionar da mesma forma por enquanto, mas o que a gente vai fazer agora é a gente vai de fato fazer a parte de pesquisa e vai trazer o que é interessante pra gente aqui dentro desse componente. Então bora lá. E aí pra deixar melhor ainda o que é que eu vou fazer é que eu vou selecionar tudo isso aqui por enquanto. Vou colocar motif new file. E agora a gente tem aqui dentro de um arquivo separado esse componente. Eu vou refatorar aqui pra servir como um onProp.

**[06:36]** Então eu vou só mudar aqui um pouquinho da marcação dele. E aqui a gente tem as mesmas coisas. E agora dentro do nosso formulário, dentro do nosso header, a gente vai tratar com a parte de busca de fato. O que eu tenho de imaginar aqui é que essa busca a gente vai ter aqui. Por exemplo, quando eu vim aqui digitar Batman, eu quero que ele me leve pra uma nova página 2. Que ele coloque esse resultado aqui, title, por exemplo, na query string. Então vamos fazer isso. Então a primeira coisa que eu vou adicionar, eu tenho que trazer o meu router. Porque quando eu submeter esse formulário aqui, eu quero que ele me mande pra uma outra página. Essa página que a gente vai criar daqui a pouquinho. E aí pra isso a gente tem o nosso useRouter aqui do Next.

**[07:21]** E aí a gente pode trazer tanto ele do router como na verdade a gente tem que trazer do navigation. Porque essa versão do Next, da 13, ele tem o router vindo do navigation. Então se eu fizer o contrário ele não vai dar certo. E aí outra coisa que a gente tem que fazer é pegar os parâmetros que já podem existir na URL. Params vai ser igual a useSearchParams vindo também do navigate. Olha só que legal. E aí esse termo inicial da busca a gente vai ter que trazer ele dos meus parâmetros. Por quê? Porque eu posso vir já de uma busca e aí eu quero que ele traga esse mesmo valor aqui pra dentro do meu componente.

**[08:08]** Então a gente vai fazer isso aqui. InicialSearchTerm vai vir pra cá. E aqui simplesmente o que eu vou fazer agora pra simplificar o nosso useState. Eu vou importar aqui do React. Não só isso, eu vou dizer que ele vai receber um string. E que essa string aqui ela vai ser o nosso initialSearchTerm. Show de bola. E aí agora a gente vai ter a nossa handleSearch, a nossa função pra fazer o handle da busca. Então a gente vai ter aqui essa função do searchTerm aqui. Vamos começar a brincar com ela.

**[08:53]** Primeira coisa que a gente já está fazendo, que é o preventDefault. Ou seja, quando a gente enviar esse formulário ele não vai recarregar a página. Mas logo em seguida a gente tem que chamar const new params. Vai ser igual esse urlSearchParams. E aí a gente vai passar aqui o params.toString. Show. Logo em seguida a gente vai dar um set. Ou seja, eu vou dar um set, por exemplo, em title. Eu quero criar um novo query ali na minha url com o termo que eu busquei. E eu vou dar um router.push numa rota que a gente vai criar daqui a pouco. Onde eu vou chamar ela de search e passando aqui esse new params.string.

**[09:39]** Beleza. Vamos fazer isso agora. E aí, o que acontece? Se eu vier aqui e digitar batman, ele vai me levar pra uma página search onde o meu título vai ser batman. Então, por enquanto a gente vai parar por aqui. Porque o nosso componente de busca já está funcionando legal, já está fazendo o que a gente quer. E agora a gente vai poder dar continuidade. Beleza. Então é isso, galera. Eu espero que você tenha curtido essa aula. Se ficou alguma dúvida, não deixe de me mandar essa dúvida. Não deixe de me mandar o feedback de vocês também. Me adicione em todas as redes sociais. É vitormlnk em todas elas. Eu vou ficando por aqui. Mas eu vejo você na próxima. Valeu.

---

← [Movie Card Info 3](../m03-integrando-api-e-components/f331-m03-a10-movie-card-info-3.md) · [Movie Search 2](../m03-integrando-api-e-components/f331-m03-a12-movie-search-2.md) →
