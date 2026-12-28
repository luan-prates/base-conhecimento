---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Componentes Fundamentais"
aula: 9
titulo: "Page Login 4"
duracao: "08:56"
status: transcrita
conteudo_id: 11742
video_id: "fff06692-d353-4ee7-876f-e81db670fda1"
temas: []
---

# Page Login 4

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Componentes Fundamentais](f331-m02-componentes-fundamentais.md)

← [Page Login 3](../m02-componentes-fundamentais/f331-m02-a08-page-login-3.md) · [Page Login 5](../m02-componentes-fundamentais/f331-m02-a10-page-login-5.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Então, vamos dar continuidade, galera, com o nosso formulário aqui de login que a gente vem falando nessas últimas aulas, a ideia é que a gente termine e continue refatorando para que a gente tenha a nossa rota ali no estado bem, digamos assim, pronto para produção. Ou mais pronto, pronto para produção possível, se é que você me entende. Então, vamos aqui já pôr a mão na massa, que a gente ainda tem muita coisa para fazer. Então, vem comigo e vamos codar. Olha só, nós paramos aqui, o nosso formulário está ficando lindo, então a gente tem aqui os nossos campos de e-mail, os nossos campos de password, e aqui a gente está criando o nosso botão. Então, vamos lá estilizar o nosso botão.

**[00:49]** Eu acredito que a área em si do botão já está legal, o que a gente vai ter que fazer agora é simplesmente, um, dizer o tipo do nosso botão. Então, vou dizer aqui que o nosso type vai ser Submit, e logo em seguida a gente vai estilizar esse botão. Vou aumentar aqui a tela para a gente acompanhar. Então, a primeira coisa que eu vou dizer é que o meu botão vai ser Flex. A gente vai ter, o tamanho dele vai ser Full, então ele vai sempre tentar ocupar o maior espaço possível dentro do contêiner dele. A gente vai ter um Inter-Items centralizado, a gente vai ter um Justify Center.

**[01:40]** Ele vai ser redondo, então posso dizer que ele vai ser Rounded. Logo em seguida, aliás, eu vou dizer que ele vai ser bem redondo, então vou colocar LG. Acho que eu posso, deixa eu ver o que o Copela está me sugerindo aqui, mais ou menos isso mesmo, eu vou dizer que o background dele vai ser vermelho. E aí a gente vai dar um Padding, um espaçamento aqui de 4, e de 2, boa. O tamanho do texto, a gente pode dizer que esse tamanho aqui, ele vai ser SM, então antes da gente definir esse espaçamento em si, posso vir aqui e simplesmente dizer Text, SM, e aí a gente vai ter uma font-semi-bold, um Text White, perfeito.

**[02:33]** Vou salvar, perfeito, nosso botão já está bem mais interessante, mas ainda faltam algumas coisas. Então, a gente vai só colocar aqui a responsividade do botão também. Primeira coisa, eu vou dizer que quando ele estiver em um tamanho menor, eu quero que o tamanho dele seja alto, ou seja, que ele ocupe o espaço que ele conseguir. E a gente vai ter um tamanhozinho diferente, então SM, eu vou colocar aqui que o parentx dele vai ser de 8. Vou salvar, e olha só como é que está o nosso botão. Fantástico, quando a gente está em tela cheia, ele vai ocupar o espaço normal de um botão. Ele já está tratando aqui o hover também. Ao redimensionar a tela, ele vai tentar ocupar todo o espaço.

**[03:24]** Muito bom, eu já estou bem feliz aqui com a nossa interface. O que a gente pode estar fazendo agora é melhorar esse nosso código, por quê? Porque a gente foi prototipando do início ao fim, sem se preocupar como é que está a organização do código em si, a gente simplesmente fez funcionar. Agora vamos fazer de uma forma um pouco melhor. Uma das coisas que eu gosto de fazer, eu vou identificar aqui, é que essa página, na verdade, a gente não vai ter só a página de login, a gente vai ter a página de registro. Todas essas páginas vão compartilhar também parte da minha interface, e a gente viu isso alguns anos atrás com o Next. Nós temos a opção de criar layouts. Então, a primeira coisa que eu vou fazer aqui, já que a gente tem a nossa página de alpha aqui, uma das coisas que eu vou fazer, eu vou criar um arquivo no diretório raiz aqui, chamado de layout.tsx.

**[04:22]** E eu vou extrair, dentro desse layout, essas duas primeiras divs aqui. E aí? Aqui, eu vou simplesmente dizer que ela vai receber alguma coisa, e aqui eu vou fechar essa luta. Beleza. Logo após, a gente vai dizer aqui, children. Children. A gente pode nomear essa função, caso você queira, enquanto eu vou simplesmente dizer que ela vai ser layout, e eu vou adicionar um tipo. Qual vai ser o tipo dela? Vai ser ReactNode.

**[05:08]** Maravilhoso. Olha só que interessante, você está vendo que agora meu formulário ficou todo zoado, por quê? Porque ele está aplicando essa mesma classe duas vezes, o que significa que a gente pode simplificar o nosso elemento aqui de formulário. Vendo aqui, deletando essas duas outras divs, agora sim, nós temos só o nosso form, e o nosso form se comporta da forma que ele era para se comportar. Isso é bacana, porque agora se a gente for criar novas páginas, esse layout aqui, ele vai valer para elas também. Então, muito da hora. Só que como eu quero reutilizar, a gente está no diretório errado, eu vou colocar esse layout aqui no level de autenticação. Então, todas as páginas que estiverem aqui dentro, eles vão ter o mesmo layout. Bidu, não entendi.

**[05:54]** O que você quer dizer com isso? Deixa eu demonstrar. Então, a gente vai ter aqui um novo, outro eu vou chamar de register, e aqui a gente vai criar uma rota. Então, vou ter route.txt, aqui a gente vai ter simplesmente a nossa rota simples, eu vou chamar de register. Aqui eu vou dar um... Só para a gente ver como é que está a marcação. Belezinha. E agora, se eu vier aqui ao plugin register... Acho que eu não salvei direitinho aqui. Deixa eu salvar, vou instalar aqui o nosso servidor novamente para ele limpar o cache.

**[06:53]** Olha só, aqui tem que ser page. Route.page. Vou até colocar aqui, page. Olha só que legal, nós já temos o estilo do nosso layout sendo aplicado para essas duas rotas, tanto o register como o login. Então, a gente está aqui agora compartilhando elementos a nível de rota. O que é muito legal, porque deixa a nossa aplicação super simples, a gente pode ter layouts e layouts alinhados. Então, ele vai dar para que ele seja o mais próximo ali da nossa rota, o que deixa a nossa aplicação bem mais flexível, bem mais fácil da gente reaproveitar o código. Então, com isso a gente já pode criar aqui já, para deixar o nosso próximo folder, que também vai ser forgot.

**[07:44]** Onde a gente vai ter uma rota aqui, na verdade uma página, né? E aqui a gente vai ter o forgot password. Então, caso agora eu venha aqui na minha aplicação, digite forgot password, a gente está nessa página. E aqui todas as três páginas agora, elas estão compartilhando o mesmo layout base, com esse background de fundo, beleza? Então é isso galera, eu vou ficando por aqui, eu espero que você tenha curtido essa aula, me fale o que você está achando, a sua opinião é extremamente importante para nós.

**[08:31]** É muito importante que a gente saiba, ter ali o termômetro do que vocês estão achando. Se ficar alguma dúvida, manda lá no formulário, manda lá no fórum, manda nas redes sociais, me adicione em todas elas, é vitormlnk em todas elas. Eu vou ficar mega feliz se você for lá me adicionar no Instagram, no LinkedIn, em todas as redes sociais que a gente possa estar se conectando. Eu vou ficando por aqui e eu vejo você na próxima aula. Até mais!

---

← [Page Login 3](../m02-componentes-fundamentais/f331-m02-a08-page-login-3.md) · [Page Login 5](../m02-componentes-fundamentais/f331-m02-a10-page-login-5.md) →
