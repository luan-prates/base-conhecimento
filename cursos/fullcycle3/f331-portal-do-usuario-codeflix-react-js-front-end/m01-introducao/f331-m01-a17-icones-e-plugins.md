---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Introdução"
aula: 17
titulo: "Icones E Plugins"
duracao: "07:10"
status: transcrita
conteudo_id: 11315
video_id: "61f4db7b-03a2-4135-90ed-5bdae0f677a8"
temas: []
---

# Icones E Plugins

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Introdução](f331-m01-introducao.md)

← [Primeiro Teste](../m01-introducao/f331-m01-a16-primeiro-teste.md) · [Imagens 1](../m01-introducao/f331-m01-a18-imagens-1.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Galera, vamos dar continuidade, a gente agora já fez o nosso primeiro teste, e agora a gente pode adicionar alguns detalhes aqui na nossa aplicação, que é o clone do Netflix, o cliente, o nosso Codeflix. E aí, com isso, a gente já pode adicionar algumas dependências que vão ser reutilizadas durante a aplicação inteira. Então, olha só, vamos que, sem mais delongas, deixa eu mostrar aqui a minha tela. Olha só, essa está a nossa aplicação por enquanto, bem legal, bem da hora. Mas a gente pode perceber que faltam algumas coisas. A primeira coisa delas aqui é que, olha só, a gente tem umas barras de scroll que estão meio esquisitas, está vendo?

**[00:46]** Aqui a imagem está sobrando um pouquinho, e aí a gente tem essa barra de scroll que não está muito legal, e a gente pode melhorar. Uma das coisas que a gente pode estar adicionando aqui no nosso projeto, é um projeto bem simples, mas que eu acho bem útil, que eu venho utilizando, apesar de que ele foi feito há um tempo atrás, é esse Tailwind Scrollbar Hide. E pra que ele serve? Justamente como o nome fala, ele vai esconder essas barras de scroll aqui, utilizando o Tailwind, então ele é muito prático pra gente. A instalação dele é super simples também, então a gente vai dar um yar, add, scrollbar hide aqui. Deixa eu parar aqui o nosso teste. Perfeito. E aí logo em seguida a gente vai adicionar esse plugin dentro do nosso Tailwind config.

**[01:36]** E aí ele vai ficar disponível pra que a gente faça o uso dele aqui dentro do nosso projeto. Então eu vou vir aqui no Tailwind, a gente já tem ele instalado inclusive. Dentro aqui da parte de plugins, eu coloquei esse plugin, require Tailwind Scrollbar Hide. Coloquei essa linha aqui. E por conta dela agora a gente vai ter acesso a essa propriedade CSS. Como é que a gente usa ela? Então vamos começar aqui pelo nosso layout.tsx. Então aqui esse é o componente do meu body, e é nele que eu vou aplicar alguns elementos de CSS. Então o primeiro deles aqui a gente vai dar um só, vai dar um class name, a gente vai dar scrollbar hide. Já tá agora disponível aqui.

**[02:22]** E se eu der o hover aqui ele já mostra o que ele vai colocar aqui pra mim. São simplesmente essas classes no CSS, já levando em consideração os navegadores. E com isso, tanto a nossa barra de navegação horizontal como a vertical ficou bem interessante, já que a gente não tem um scroll horizontal, o que vai ajudar a gente bastante. E aí, já pra garantir que quando a gente adicionar mais conteúdo, porque se eu vier agora aqui na minha página, vou copiar essa div aqui, e aqui eu vou simplesmente adicionar mais e mais dela, você vai ver que se a gente continuar adicionando conteúdo, o que vai acontecer, deixa eu colocar aqui um height bem grande, e eu vou duplicar essa div, mas basicamente o que vai acontecer é que a gente vai ter um overlap aqui, o nosso background não vai acompanhar basicamente o nosso body.

**[03:42]** Então pra isso eu vou adicionar algumas classes CSS aqui no meu layout. Então aqui a gente vai dizer que meu bg, meu background, vai ser preto e eu vou ter o meu texto por padrão, texto branco. Se eu fizer isso, agora não tem nenhum problema, a gente já tem aqui cobrindo todos esses casos. Outra coisa que a gente pode já aproveitar pra adicionar vai ser a parte de ícones. Então, como a gente estava utilizando o Twinge, tem uma oportunidade muito da hora da gente usar esse projeto maravilhoso chamado Hero Icons. Hero Icons é feito pela galera do Twinge, então a compatibilidade com ele é muito bacana, muito da hora. Onde ele vai dar pra gente aqui 292 ícones já preparados aqui, em algumas variações, então é muito simples, a gente tem o ícone solid, mini, outline, e a gente pode fazer o import dele.

**[04:36]** Pra instalar também é super simples, a gente vem aqui na documentação, e aqui na documentação a gente tem um pacote chamado Hero Icons React. Com esse pacote instalado, eu vou vir aqui, vou dar um yarn, add Hero Icons React, o que a gente pode fazer, a gente pode vir aqui e começar a importar os nossos componentes. E aí a gente tem tanta opção de utilizar os SVG, caso você não estiver utilizando o React e quiser utilizar ele direto, ou a gente pode vir aqui no JSX, a gente já tem alguns componentes sendo criados, que eles vão aceitar também as nossas classes do Twinge, o que torna isso tudo muito da hora. Então pra demonstrar aqui o que a gente pode fazer, eu vou já trazer esses dois importes pra cá, eu vou ter aqui o Information Cycle Icon, se eu vir aqui e pesquisar Information Circle, aqui no Hero Icons, deixa eu abrir aqui novamente, esse vai ser o ícone que a gente vai estar aqui, a gente vai ter Information Cycle, a gente vai fazer o import dele, e eu vou fazer o import dele na versão Outline, e aqui eu vou ter um Play Icon, então se eu vir aqui e digitar Play, e essa versão aqui eu vou pegar a versão Solid, com eles dois aqui, que eu posso vir aqui antes do meu texto, agora eu posso vir aqui e colocar o nosso ícone, eu vou ter o Play Icon aqui e o Information aqui, e olha só como é que a nossa UI vai se apresentar, agora sim nós temos o ícone aqui do nosso Play Button e do nosso Mais Informações, More Info,

**[06:21]** e aí a gente pode estar utilizando eles dentro do nosso projeto em vários outros locais. Então agora a gente já tem todo esse esquema de ícones aqui, já também fazendo o Tree Shake, e o Tree Shake pra gente é muito importante, ou seja, a gente só vai importar aqueles ícones que nós, de fato, vamos estar utilizando na nossa aplicação, então tudo o resto não vai ser importado, a gente não vai nem precisar se preocupar com isso, e aí a gente deixa a nossa aplicação o mais performática possível. Então é isso pessoal, espero que você tenha curtido, me fale o que você está achando das aulas, o feedback de vocês é extremamente importante, me fala se você está gostando, se está faltando algum conteúdo que você ainda quer ter, me manda também as suas dúvidas, me adicione em todas as redes sociais, é Vitor, mlncarlos, todas elas, eu vou ficando por aqui, mas eu vejo você na próxima. Tchau!

---

← [Primeiro Teste](../m01-introducao/f331-m01-a16-primeiro-teste.md) · [Imagens 1](../m01-introducao/f331-m01-a18-imagens-1.md) →
