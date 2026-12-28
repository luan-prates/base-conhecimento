---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Domain Driven Design"
modulo: "Introdução"
aula: 1
titulo: "Introdução"
duracao: "04:51"
status: transcrita
conteudo_id: 7100
video_id: "e3af7239-adca-4b13-b6c3-a29e0f8379d0"
temas: []
---

# Introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Domain Driven Design](../f318-domain-driven-design.md) › [Introdução](f318-m01-introducao.md)

[Ponto de partida do DDD](../m01-introducao/f318-m01-a02-ponto-de-partida-do-ddd.md) →

## Transcrição revisada pela plataforma

Seja muito bem vindo a mais esse módulo onde vamos falar sobre Domain Driven Design, ou o famoso DDD.

 

E é muito maluco como o DDD acabou virando algo meio "místico" entre os desenvolvedores. Tem desenvolvedores que acreditam que o DDD é apenas uma série de design patterns, em que você irá trabalhar com agregados, no qual vai trabalhar com repositórios, onde você vai criar aquela pastinha de infra para separar as camadas do seu projeto. Outros desenvolvedores acreditam que DDD é algo muito mais abrangente do que isso, mas, no final das contas, também não conseguem explicar muito bem como tudo isso funciona. E tudo isso é muito estranho, por quê? Porque realmente, o DDD parece ser uma coisa complexa quando começamos a pegar as principais literaturas sobre o assunto, pois a gente lê, relê e quando paramos para pensar, como eu vou aplicar isso no meu dia a dia? Como eu vou conseguir de fato, botar isso para funcionar na prática? E é isso que eu quero trazer aqui para vocês quando formos falar de DDD.

 

Eu não quero falar apenas nos aspectos práticos, porque realmente o DDD vai muito além em relação a essas partes práticas, ele vai muito mais em conseguir conhecer o ambiente, os contextos, as pessoas que trabalham junto com vocês e fundamentalmente, baseado nisso, conseguir fazer uma separação que faça sentido para a organização em si. Então, não adianta a gente pegar diversos projetos, falar que estamos aplicando o DDD em tudo isso e no final das contas, é um monte de pasta repetida no projeto do pessoal. Portanto, eu realmente espero, de coração, que eu consiga fazer com que essa filosofia de trabalho, essa forma de trabalho, faça com que você mude um pouco o formato de começar a pensar em softwares, principalmente, quando estamos trabalhando com softwares maiores. Você não vai usar DDD para fazer o software da esquina do seu Joaquim. O DDD é fundamentalmente utilizado para projetos grandes, em que não temos clareza de tudo que está acontecendo no projeto.

 

Se eu pudesse resumir o DDD em uma palavra, eu resumiria em "clareza". Como eu consigo ter clareza do que eu estou desenvolvendo e que eu não estou misturando as coisas quando estou desenvolvendo um software para que esse software, no final das contas, consiga viver ali por anos. Não adianta a gente fazer um software em dois meses e ele virar aquele software legado. Quando falarmos em software legado, eu quero que você pense em algo positivo. Em qualquer local que a gente vá trabalhar no dia a dia, toda vez que falamos: opa, aquela pessoa deixou um legado, esse legado aqui vai ser lembrado por anos. Se pensarmos bem, toda vez que a gente fala isso, já pensamos em algo positivo. Mas, de uma forma ou de outra, quando estamos falando em software, falar que temos um legado, normalmente pensamos em coisa ruim, a gente pensa em algo que realmente é difícil, que incomoda e que atrapalha.

 

Mas, irá perceber que para mudar um pouco essa visão, utilizar práticas de DDD e obviamente, outras formas de conseguir criar e arquitetar o seu software, pode fazer com que você mude essa visão de software legado. Entendendo, sim, que é um software mais antigo, mas que tudo que você quiser vai estar lá, tudo o que você procurar, vai estar em um lugar que está muito claro o que aquela pessoa faz. O DDD sem dúvidas ajuda nesse propósito e eu espero realmente, fazer com que você entenda o DDD, para que nunca mais possa esquecer. Então, seja muito bem vindo nessa jornada, vamos nessa, porque tem bastante coisa para gente falar sobre Domain Driven Design.

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Seja muito bem-vindo a mais esse módulo aqui, onde a gente vai falar sobre Domain Driven Design, ou o famoso DDD. E é muito maluco, né? Como o DDD acabou virando algo meio que místico entre os desenvolvedores. Tem desenvolvedores que acreditam que o DDD é apenas uma série de Design Patterns, onde você vai trabalhar com agregados, onde você vai trabalhar com repositórios, onde você vai criar aquela pastinha de infra para separar as camadas do seu projeto. Outros desenvolvedores acreditam que DDD é algo muito mais abrangente que isso, mas no final das contas também não conseguem muito bem explicar como tudo isso funciona. E é muito estranho tudo isso, por quê? Porque realmente, de fato, o DDD parece ser uma coisa complexa quando a gente começa a pegar as principais literaturas sobre o assunto e a gente lê, lê, lê, e daí quando a gente para para pensar, a gente pensa, como que eu vou aplicar isso no meu dia a dia? Como que eu vou conseguir de fato botar essa parada para funcionar ali na prática? E é isso que eu quero trazer aqui para vocês aqui quando a gente for falar de DDD. Eu não quero falar apenas nos aspectos práticos, porque realmente o DDD ele é muito além, ele vai muito além em relação a essas partes práticas. Ele vai muito mais em conseguir conhecer o ambiente, os contextos, as pessoas

**[01:45]** que trabalham junto com vocês e, fundamentalmente, baseado nisso, conseguir fazer uma separação que faça sentido para a organização em si. Então não adianta a gente pegar diversos projetos, falou que a gente está aplicando o DDD em tudo isso e no final das contas é um monte de passinha repetida ali no projeto do pessoal. Então eu realmente espero de coração que eu consiga fazer com que essa filosofia de trabalho, essa forma de trabalho faça com que você mude um pouco o formato de começar a pensar em softwares, principalmente quando a gente está trabalhando com softwares maiores. Você não vai usar DDD para fazer o software da esquina do seu Joaquim. O DDD ele é fundamentalmente utilizado para projetos grandes onde a gente não tem clareza de tudo que está acontecendo no projeto. O DDD, se eu pudesse resumir isso em uma palavra, eu resumiria o DDD em clareza. Como que eu consigo ter clareza do que eu estou desenvolvendo e que eu não estou misturando as bolas quando estou desenvolvendo um software, para que esse software, no final das contas, ele consiga ali viver por anos. Não adianta a gente fazer um software e em dois meses ele virar aquele software legado. Quando a gente falar em software legado, eu quero que você pense em algo positivo.

**[03:26]** Em qualquer local que a gente vá trabalhar no dia a dia, toda vez que a gente fala opa aquela pessoa deixou um legado, aquele camarada deixou um legado, esse legado aqui vai ser lembrado por anos. Se a gente pensar bem, toda vez que a gente fala isso, a gente já pensa em algo positivo. Mas de uma forma ou de outra, quando a gente está falando em software, fala que a gente tem um legado normalmente, a gente pensa em coisa ruim, a gente pensa em algo que realmente é difícil, que incomoda, que atrapalha. Mas você vai perceber que para mudar um pouco essa visão, utilizar práticas de DDD e obviamente outras formas de você conseguir criar e arquitetar o seu software, pode fazer com que você mude essa visão de software legado, entendendo sim que é um software mais antigo, mas que tudo que você quiser vai estar lá. Tudo que você procurar vai estar num lugar que está muito claro o que aquele cara faz. O DDD sem dúvidas ajuda nesse propósito e eu espero realmente aqui fazer com que você entenda DDD para que você nunca mais possa esquecer. Maravilha?

**[04:41]** Então seja muito bem-vindo aí nessa jornada, vamos nessa porque tem bastante coisa para a gente falar sobre Domain Driven Design.

---

[Ponto de partida do DDD](../m01-introducao/f318-m01-a02-ponto-de-partida-do-ddd.md) →
