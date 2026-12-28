---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Componentes Fundamentais"
aula: 10
titulo: "Page Login 5"
duracao: "10:51"
status: transcrita
conteudo_id: 11743
video_id: "80a79d70-953d-493d-8d0c-f3fbc255b2dc"
temas: []
---

# Page Login 5

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Componentes Fundamentais](f331-m02-componentes-fundamentais.md)

← [Page Login 4](../m02-componentes-fundamentais/f331-m02-a09-page-login-4.md) · [Auth Form](../m02-componentes-fundamentais/f331-m02-a11-auth-form.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Eu espero que vocês estejam muito bem, eu estou muito bem. Seja muito bem-vindo, seja muito bem-vinda a mais um dos nossos aulos. Vamos agora dar continuidade no nosso formulário. A gente criou outras páginas aqui que são bem pertinentes para o focus de login. Lembrando que, nesse primeiro momento, o que a gente quer de fato é simplesmente deixar as nossas rotas acessíveis. Nós não vamos estar validando de fato o login do usuário. Isso é um pouco mais na frente, quando a gente tiver no módulo só de autenticação. Porque a autenticação é o mundo, né? Então, a gente está focando aqui na parte de rotas e como trabalhar rotas no app director do Next 13. Então, nós fizemos ali de forma gradual nossa primeira página, criamos um template para reutilizar parte da marcação, e agora a gente vai um pouco mais além, continuando essa refatoração, até que a gente consiga criar elementos que possam ser reutilizados nas outras páginas também.

**[00:51]** Então, vem aqui comigo e vamos com a mão na massa para dar continuidade no nosso projeto. Olha só como é que está ficando a nossa página de login, bem interessante, bem legal. A primeira coisa que eu vou fazer aqui, vou vir aqui e vou mudar esse nome para Login, porque de fato é só o que o usuário está performando nessa página. Uma das coisas que a gente pode estar aproveitando agora, já que a gente abstraiu um pouco o nosso formulário, é estar abstraindo partes da nossa aplicação, que também vão estar ali sendo, basicamente, recriadas de novo, de novo, de novo. Aqui a gente tem um exemplo simples de email e password, mas digamos que a gente pode ter formulários com outros campos também, que vão criar uma repetição de markup, basicamente.

**[01:38]** Então, uma das coisas que a gente pode fazer, eu vou criar aqui um novo componente, eu vou chamar ele de InputField, e aí, inicialmente, a gente pode dizer que esse InputField vai ter um tipo, ReactFC, por enquanto eu não vou colocar muita coisa, e aí, eu vou fechar aqui, eu vou dizer, inclusive, já vou colocar um export aqui, e vamos iniciar com um tipo, simples, que a gente pode expandir um pouco mais na frente, então, eu vou dar um export, type InputFieldProps, e aqui a gente pode ter label, aliás, o que é que eu tinha sugerido aqui?

**[02:29]** Olha só que legal, faz tudo o que eu vou precisar, por enquanto, eu vou deixar ele um pouco mais simples, pra que a gente não precise se preocupar tanto, então, esses elementos aqui a gente vai simplificar, mas na frente a gente vai abstrair mais, incrementando mais o nosso InputField. Então, com isso aqui, nós podemos ter agora os elementos sendo passados aqui para o meu componente, então, a gente vai ter aqui o nosso label, o type, o placeholder, e agora a gente retorna o markup desse InputField, lembrando que o que a gente pode fazer, é vir aqui, copiar a div, com um markup dela, e esses elementos aqui, foi exatamente o que foi feito aqui, e passar um ID, passar uma informação, pra esse componente.

**[03:33]** Então, vou vir aqui, pra facilitar, vamos colar ele aqui, primeiramente, vamos colocar o tipo certo, InputFieldProps, e aí, uma das coisas que a gente está trabalhando aqui também é a ID, então, está faltando esse ID aqui, vou dizer que o ID vai ser um string, ele vai estar presente aqui, a gente vai ter ID, type, label e placeholder, então, vou passar também pra esse meu componente, o ID, deixar na mesma ordem, e agora a gente usa string literal pra interpolar eles, então, a gente vai ter aqui o nosso label, dentro do meu input, a gente vai ter alguns elementos, por exemplo, o ID, agora ele vai respeitar o ID, o placeholder também, e o type, vai ser o type que a gente passar pro nosso componente.

**[04:23]** Não só isso, a gente vai ter, aqui, o name, então, a gente pode ter um nome pra esse elemento também, então, vou colocar esse name aqui também, o name pode ser o ID, ou a gente pode usar uma propriedade separada, por enquanto, a gente vai vir aqui, coloca name, vai ser string, e aqui a gente pode atualizar dizendo que name vai ser name. Aliás, como já tem uma assinatura pra name, eu vou simplificar por hora, eu vou deixar somente o ID, e aí, somente com o ID, a gente já consegue o resultado desejado.

**[05:11]** Mas o importante é que agora a gente pode vir aqui, e trocar toda essa marcação aqui, por simplesmente o input field, onde a gente vai simplificar dizendo que, olha, eu vou ter um e-mail, isso vai ser meu input field número 1, e olha só, a gente vai ter aqui nosso input field número 2, que ele vai ser o nosso password. Então, a gente fecha o nosso input field aqui, maravilha, salvando a nossa interface, ela, de fato, continua a mesma, o que é exatamente o que a gente quer, né? Então, a nossa interface, ela continua abstraindo esses elementos de uma forma mais inteligente, o que a gente pode fazer agora já, como próximo passo, como essa marcação a gente vai reutilizar ela em outros lugares também, a gente vai mover isso aqui para um novo arquivo, então, eu vou vir aqui, vou dizer, chamar move to new file, ele já criou aqui dentro de login, meu input field, o que eu posso fazer, eu vou só jogar ele na pasta de alpha, e uma das coisas que a gente pode fazer, um pouco mais na frente, é jogar ele para a nossa pasta de componentes.

**[06:18]** Por enquanto, eu vou abrir aqui o nosso input field, a gente não precisa desses props, vou adicionar eles aqui, né? Por enquanto, a gente vai deixar ele aqui, só porque ele está sendo utilizado somente nesses formulários que eu estou criando aqui, mas logo mais a gente pode jogar ele para a pasta de componentes, porque agora ele vira um componente genérico, que sabe reagir ao markup, eu nem preciso do react aqui, vou deixar essa pasta mais simples, e com isso, a gente pode simplesmente importá-lo e tratar aqui dos seus valores. Falando em valores, vamos agora ver como é que eu vou lidar com certos valores, como é que eu lidarei com esse componente em si, aqui dentro da minha página, agora com o Nexus 3.

**[07:05]** A primeira coisa que vocês vão ver, que é um pouco contra-intuitiva até, é justamente como é que a gente vai lidar com esses elementos. Então, na minha página, se eu colocar, por exemplo, algum event handler nesse formulário, eu vou ter um problema. Então, vou criar um handler submit, não vou fazer nada, vou dar só um .log, event default, simplesinho, vou salvar, bum, a gente tem um erro aqui. Esse erro é muito importante, por quê? Porque, como eu já expliquei para vocês, aqui no Next 13, todas essas páginas, elas são páginas que vão ser server-side, então elas são páginas que estão sendo renderizadas ali, do lado do servidor.

**[07:54]** Essas páginas, elas não estão no cliente, e esse tipo de interação, passando callbacks, passando hooks, é algo específico do client. Então, você me pergunta, Vitor, o que nós podemos fazer nesse caso? Porque a minha página em si, eu queria que ela fosse server-side, mas esse formulário, ou outros formulários, eu queria ter acesso a eles também. O que a gente faz? Então, vem aqui comigo. A primeira coisa que a gente vai fazer, é a gente vai abstrair esse formulário aqui. Uma das coisas que eu vou vir aqui, olha só que legal, o VS Code permite que a gente extraia, para um novo arquivo. Então, a gente criou aqui, chamamos de login. Então, agora a gente tem um formulário aqui, nessa página que ele criou, chamada login.

**[08:41]** Eu vou chamar de login form. Belezinha? Aí, o que eu vou ver aqui em cima, eu vou colocar use client. Maravilhoso. E agora, no meu page, a gente vai criar uma página, que eu vou chamar de login page. E simplesmente vai importar o nosso login form. Olha só que interessante. Com isso, a gente tem a divisão aqui do nosso formulário, agora, sendo um elemento que vai estar sendo tratado do lado do cliente, porque a gente especificou, ou seja, eu posso ter hooks, eu posso ter certos callbacks, eu posso ter certas atribuições aqui dentro.

**[09:30]** E a gente vai ter a página separada, para lidar com todo que tipo de evento, que seja no server-side. Então, só reiniciei minha página aqui. Agora o nosso formulário está funcionando, e para testar isso, a gente pode simplesmente vir aqui, e remover o use client daqui, e tentar acessar essa minha página aqui de dentro. Ele vai me dar um warning, se eu vier aqui e tentar colocar um callback, que não seja do lado do cliente, eu vou ter o meu erro de volta. Mas, simplesmente agora, a gente tem acesso ao nosso formulário. E para provar isso, a gente pode vir aqui, e clicar no nosso botão de submit. Agora a gente tem o evento de submit, e o que a gente vai estar fazendo nas próximas aulas, é de fato tratar validações, e como é que a gente performa esses requests, para o nosso back-end.

**[10:26]** Beleza? Então é isso galera, espero que você tenha curtido essa aula, me fale aí o que você achou. Se ficou alguma dúvida, mande suas dúvidas para a gente, tanto no fórum, como nas minhas redes sociais. Então você vai me achar em GitHub, LinkedIn, Instagram, é a rede que eu mais uso atualmente. Vai lá, digita VictorMLK, e eu tenho o mesmo nickname em todas elas. Eu vou ficar muito feliz de responder a sua pergunta. Eu vou ficando por aqui, mas eu vejo você no próximo. Até mais.

---

← [Page Login 4](../m02-componentes-fundamentais/f331-m02-a09-page-login-4.md) · [Auth Form](../m02-componentes-fundamentais/f331-m02-a11-auth-form.md) →
