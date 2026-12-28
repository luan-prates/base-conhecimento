---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Integrando API e Components"
aula: 10
titulo: "Movie Card Info 3"
duracao: "07:51"
status: transcrita
conteudo_id: 11998
video_id: "fae05c5a-8c8b-4e6e-bc99-f9f90d5f4c99"
temas: []
---

# Movie Card Info 3

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Integrando API e Components](f331-m03-integrando-api-e-components.md)

← [Movie Card Info 2](../m03-integrando-api-e-components/f331-m03-a09-movie-card-info-2.md) · [Movie Search 1](../m03-integrando-api-e-components/f331-m03-a11-movie-search-1.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindos a mais uma das nossas aulas. E galera, vamos dar uma continuidade aqui, criando os componentes que estão faltando agora aqui no nosso projeto CodeFlix, onde a gente vai agora tratar ali um pouquinho das informações que a gente mostra em cada card. A parte que ficou faltando foi a parte de ratings, porque vai ser um processo importante para quando a gente estiver filtrando ali mais na frente por usuários. Então por isso eu queria mostrar para vocês um componente básico de como é que a gente vai fazer para a gente ir deixando tanto feito como testado. Então vem aqui comigo e vamos nessa. Eu vou compartilhá-lo aqui com vocês, e olha só, por enquanto o nosso grid aqui está bem legal, está bem bonito. Uma das coisas que a gente pode fazer agora é vir aqui no nosso movie row, dentro do nosso movie card, nós temos aqui na parte de informações esse dado aqui, hardcoded.

**[00:54]** E aí não é exatamente isso que a gente quer. Então aqui a gente vai criar agora um componente que vai ser um componente responsável pelos ratings desse filme. Então já para deixar aqui mais simples, eu vou começar criando um componente. E aí a gente vai receber aqui o nosso rating do filme, e ele vai ser um string, não vai ser um número. E aí o que a gente vai ter dentro desse elemento vai ser um span, e dentro desse span a gente vai ter uma classe. A única coisa que vai ser especial desse componente aqui, eu vou até colocar um return, porque a gente vai ter esse return e a gente vai ter na verdade aqui esse elemento dentro do parênteses.

**[01:46]** Então vai ser que a gente vai tratar a cor da borda baseada aqui no rating. Então eu vou simplesmente remover isso aqui por enquanto, para a gente ver como é que o nosso componente vai ser apresentado. Eu vou salvar aqui, vou adicionar esse carinha aqui. Então aqui a gente vai passar para ele o rating, vai ser dentro do nosso movie, a gente vai ter o movie.rating. Passar aqui para esse cara, e vou fechar esse componente. Eu vou salvar, e olha só, ele vai apresentar aqui um quadradinho com a classificação indicativa de cada um. Para deixar isso um pouco mais óbvio para os usuários, a gente pode transformar a cor ou a borda aqui baseado em qual classificação.

**[02:34]** Para isso a gente pode utilizar um switch case, uma funçãozinha aqui que eu vou criar, const border. Então essa função vai receber aqui o nosso rating, que vai ser nosso string. Baseado nela, a gente vai calcular qual vai ser a borda que eu vou trazer para esse meu componente. E aqui a gente pode simplesmente adicionar esse border color aqui, passando o rating do nosso componente. Salvamos aqui, e olha só que legal, a gente vai ter uma diferenciação. Aliás, deixa eu passar aqui, salvar esse elemento que ainda não foi salvo.

**[03:20]** Beleza, e com ele salvo, a gente pode vir aqui agora, passar para o nosso componente. Vou vir aqui na nossa interface, e olha só que legal, temos aqui uma descrição dos títulos. Lembrando que esses valores aqui, por enquanto, eles são randômicos. O rating do filme não é totalmente ligado aqui ao título do filme, porque essa informação não tinha na API, e a gente simplesmente deu um random aqui nessas opções para que ficasse fácil de a gente adicioná-las. Então, alguns desses filmes estão com a classificação correta, por exemplo, essa animação aqui está com o PG, mas alguns, como o próprio Spider-Man aqui, estão como se fosse NC17. E aí, essa classificação é muito simples, a gente pode estar mudando o sistema de rating, dependendo da localidade. Por enquanto, a gente vai utilizar esse aqui.

**[04:05]** E aí, uma das coisas que a gente já pode fazer agora, é também passar esse carinha para o seu próprio arquivo. Então, a gente vai mover ele para um arquivo. New File. E aí, a gente vai pegar essa funçãozinha que nós criamos aqui para ele também, e a gente já vai colocar ela dentro desse elemento. Com isso, fica muito fácil para a gente criar ele aqui, e já adicionar no nosso card, no nosso movie info. E com isso, a gente tem agora o nosso filme fazendo o display da sua classificação indicativa. Inclusive, a gente pode vir a testar esses elementos aqui também. Como a gente adicionou um pouquinho de lógica nessa parte de rating, a gente pode vir aqui em testes, e aí, aqui por enquanto a gente só tem hook, eu vou criar um component.

**[04:59]** E aí, dentro de component, a gente vai adicionar o nosso movie rating.test. Então, eu vou fazer isso agora. .tsx. E aqui, a gente pode já utilizar do próprio testing library que a gente já tem aqui. Então, a gente está vindo aqui com o React, o render screen do testing library do React. E a gente aqui tem o testing library gestion expect com o import do nosso componente. Então, o que a gente pode vir aqui, eu vou descrever o movie rating, né? Então, eu vou colocar até aqui como tag para deixar mais específico para a gente. Eu vou fechar aqui.

**[05:45]** E aí, a gente pode adicionar as nossas versões. Para testar, sempre o primeiro teste que eu vou fazer em todos eles é simplesmente passar aqui o meu... Ele deve renderizar sem quebrar, então a gente tem o nosso movie rating, eu estou passando o rating como pg. E simplesmente esperando que ele consiga renderizar. Vou salvar aqui, vamos esperar aqui o nosso teste, o nosso teste passando. Muito bom, show de bola. E aí, eu vou criar as nossas outras acerções. Então, a gente vai colocar aqui a segunda acerção que ele vai fazer o display correto desse rating. Mais uma vez, eu só espero que ao passar uma rating diferente, ela esteja aqui. Show de bola. E aí, a gente tem aqui... A gente pode simplesmente passar essas outras acerções aqui também, de acordo com cada uma que a gente tem.

**[06:34]** Então, eu criei aqui alguns testes, eu vou explicar isso para vocês. Então, o primeiro teste aqui, ele simplesmente está verificando se a cor da borda ou do texto que eu estou aplicando está correta. Inclusive, eu vou corrigir esse aqui que não é borda, eu vou chamar de textColor. E dentro do movieRate também, porque eu coloquei como teste, mas eu chamei de borda aqui, eu vou chamar de textColor. Prontinho. Mas aí, todos os nossos testes estão passando. Então, basicamente, todos esses testes são bem simples. A gente está simplesmente renderizando o componente, passando propósitos diferentes, esperando que as classes no CSS dêem um match. Então, é um teste simples, mas eficaz para a gente já ir testando o nosso componente que tenha alguma lógica.

**[07:20]** E aí, com isso, a gente já tem a nossa aplicação funcionando e os nossos testes passando bonitinho. Já de acordo com o que a gente vai aumentando aqui a nossa implementação, beleza? Então é isso, galera. Eu vou ficando por aqui. Eu espero que você tenha curtido essa aula, me fale aí o que você achou. Se você tiver alguma dúvida, você já sabe. Pode me adicionar nas redes sociais, vitor.vmlnky em todas elas. Ou pode mandar suas perguntas aqui no fórum também, porque eu sempre dou uma olhada e sempre tento ajudar vocês. Eu vou ficando por aqui e eu vejo você na próxima. Até mais. Valeu.

---

← [Movie Card Info 2](../m03-integrando-api-e-components/f331-m03-a09-movie-card-info-2.md) · [Movie Search 1](../m03-integrando-api-e-components/f331-m03-a11-movie-search-1.md) →
