---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxo de auth - Implicit Flow"
aula: 2
titulo: "Criando projeto React SPA com Vite"
duracao: "12:00"
status: transcrita
conteudo_id: 11009
video_id: "f627cf22-c560-4dfe-8ee5-91eb52226d0f"
temas: []
---

# Criando projeto React SPA com Vite

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxo de auth - Implicit Flow](f328-m08-fluxo-de-auth-implicit-flow.md)

← [Teoria do Implicit Flow](../m08-fluxo-de-auth-implicit-flow/f328-m08-a01-teoria-do-implicit-flow.md) · [Criando páginas necessárias para a autenticação](../m08-fluxo-de-auth-implicit-flow/f328-m08-a03-criando-paginas-necessarias-para-a-autenticacao.md) →

## Transcrição

**[00:00]** Salve, nerds. Beleza? Continuamos essa saga aqui no Kikloke. Nosso desafio agora é implementar o Implicit Flow no front-end. Nós vamos trabalhar com React, como eu já falei na aula passada. Então, nós vamos gerar uma single-page application. Eu quero o ambiente mais simples possível. Como eu falei, a ideia aqui não é justamente trabalhar com React nesse momento. Depois a gente vai oficializar mesmo ali, ter uma implementação mais formal. Não estamos nos preocupando com outras coisas. O que a gente quer fazer aqui é entender a base e a implementação de baixo nível. Então, eu vou usar o White para poder gerar o meu projeto. Eu já poderia trazê-lo pronto aqui, mas eu quero mostrar o que eu vou fazer para poder simplificar, até mesmo para vocês entenderem os fluxos das próximas aulas.

**[00:51]** A gente tem o package JSON que está organizando aqui o nosso projeto. E aí, daqui a pouco, vai vir aqui o Implicit Flow para a gente poder rodar também. Vou rodar tudo na porta 3.000 para até poder ficar mais fácil. Aí, o que eu quero fazer para não gerar aqui uma nova NodeMod? A minha preocupação justamente é essa. Deixar uma NodeMod só para ficar fácil. Porque então, cada vez que você tivesse que testar aqui um dos fluxos, fazer o npm install, tornaria burocrático. Depois vai inflando também com um monte de NodeMod, ocupando de forma desnecessária, sendo que tem muitas libs que acabam sendo reaproveitadas.

**[01:41]** Então, eu vou chegar aqui. A gente tem o Implicit Flow. A gente pode trabalhar com o recurso do npm, que são os workspaces. Se bem que a gente não tem o authorization code, nós não precisamos de um package JSON. Eu quero, antes de fazer essa partezinha aqui, eu quero que vocês entendam porque eu estou criando dessa forma. Como eu vou usar o byte, ele vai gerar um novo projeto. Vamos gerar aqui. Deixa eu sair dessa partezinha. Aí, vamos entrar lá no Node.

**[02:28]** Na verdade, como que chama a nossa aplicação que eu já esqueci? F mesmo. Só que eu tenho que entrar aqui na pasta. Vou fazer um up-d. E um exec app-bash. Então, aqui eu quero fazer o comando do npm create byte. Eu vou pegar aqui a própria última versão. E o template eu quero mais simples, que é o react-ts, para ele poder pegar com o TypeScript. Aí, ele vai perguntar se eu quero instalar. Na verdade, ele não pegou o meu... Eu coloquei o quê de errado aqui?

**[03:13]** Menos, menos, template. Na verdade, eu não preciso disso. Ele faz a pergunta aqui também. Quero criar com byte project, tudo bem. Aí, eu vou colocar react. Esse swc a gente até usou em outros lugares aqui no curso. Um pacote para testes que trabalha ali por debaixo dos panos com Rust. Ele compila TypeScript e JavaScript faz bundle também. Então, ele é bem rápido por trabalhar com Rust. A gente não vai trabalhar com testes.

**[04:00]** Mas, talvez poderia... Acho que eu vou colocar só TypeScript mesmo. Então, olha só o que ele acabou de fazer aqui. Ele gerou o meu projeto. Então, ele vai ter um package.json aqui. Eu não quero negligenciar esse package.json, porque tem as dependências e tudo mais. Está ali com o byte e as coisas do React. A gente precisa, na verdade, disso aqui. Ele vai dar um projeto a SPA. Então, eu vou mover esse arquivinho para cá do implicit flow. Esse aqui também. E o readme. Aí, eu posso apagar essa pasta.

**[04:51]** Vou colocar aqui como implicit flow. Que é aqui que a gente vai trabalhar. Eu não fiz a instalação ainda. Aí, aqui no package.json, eu posso colocar aqui que eu tenho um workspace. Isso aqui serve para a gente poder trabalhar com módulos ou monorepos. Então, aqui eu coloco o implicit flow. Aí, quando eu fizer um npm install, ele vai instalar as dependências daqui. E vai instalar as dependências que ele achar aqui do package.json também. Então, fica fácil. Ele vai gerar um node mod só. Não vai ter duplicação. E a gente acaba economizando mais disco. A ideia é justamente essa. Agora, vamos fazer aqui o seguinte.

**[05:38]** A gente está aqui na raiz. Então, se eu fizer um npm install, ele já está pegando ali as coisas do white project. Na verdade, eu devia ter mudado o nome disso, né? Depois a gente muda. Vamos ver se vai dar certo. Eu acredito que vai. É, ele está demorando para poder buscar. Também, aqui não tem um package lock aqui. Então, a gente vai ter que esperar. É, ele está demorando para poder buscar. Também, aqui não tem um package lock aqui. Beleza. Então, olha só. Ele não tem node mod aqui. E a gente vai ver que tem react aqui para baixo. Ele continua instalando tudo aqui.

**[06:23]** E fica muito mais conveniente para a gente poder trabalhar. Então, só tem uma node mod. Eu vou acabar colocando o projeto aqui como implicit flow. Aqui no white. Isso aqui é a configuração. O white, só para poder contextualizar, se você não sabe, ele é uma opção bem mais enxuta ao create react app, que é oficial ali do Facebook, para você poder trabalhar com single page application com react. Ele não tem webpack por trás. Ele é bem mais simples. Inclusive, vai ser mais rápido também. Então, a gente quer sempre trabalhar aqui com o menor ambiente. Agora, como eu fiz essa mudança aqui, eu tenho que tomar cuidado, porque trabalhando com esse workspace, quando você muda o name ali, é importante que, pelo menos, você faça o npm install, só para poder formalizar aqui.

**[07:19]** Agora, ele vai fazer bem mais rápido, porque já tem o package lock. Na verdade, ele não vai criar aqui dentro. Ele vai criar aqui. Está tudo atualizado. Beleza. Então, a gente pode fazer aqui dentro se a gente fizer o implicit flow. Vamos colocar aqui direto, já de uma vez. Aqui, eu vou fazer um implicit flow ou só implicit. Como aqui em cima está o authorization code, eu vou deixar somente dessa forma aqui. Aí, nesse caso, eu não preciso de nodemon, o byte já tem tudo lá.

**[08:05]** O que eu vou fazer aqui é um cd na pasta implicit flow e, depois, eu rodo o npm rundev, que vai rodar a versão de desenvolvimento. Justamente, estou rodando esse comando aqui. Então, agora, fica fácil. Não preciso ficar entrando lá na pasta. Eu quero rodar de forma bem simples. Está aqui na porta, só que a porta dele está a 5173. Então, seria interessante que a gente mudasse essa porta. Vou chegar aqui.

**[08:52]** Tem a opção de server. A gente vai acrescentar a porta 3000. E, por conveniência, também é bom deixar o host tudo zerado para a gente não ter surpresa na hora de rodar aqui com o docker. A diferença é que, agora, ele não está só no local host, ele está liberado para toda a rede. Então, não preciso nem trocar de tela aqui. Vamos abrir com o simple browser. Está aqui na porta 3000. Está aqui o vault. Ou melhor, vault não. Vault é outra coisa. É o Vite. Com o React funcionando.

**[09:37]** Então, já tem ali o rote reload. Se a gente chegar aqui nos componentes e tal, e fazer as mudanças, ele já vai mostrando ali no browser. A gente quer trabalhar aqui com o mais simples possível, pessoal. Então, vamos fazer o seguinte. Eu quero mostrar... Vou depenar o projeto aqui. Então, isso aqui eu quero retirar. CSS também vai embora. Não preciso disso. Aqui também vai embora. O main que vai iniciar o projeto aqui. React. O componente root da nossa aplicação, que é exatamente isso aqui. O restante aqui é o package.js.

**[10:23]** O index.html que vai rodar tudo ali bonitinho. Só tem que tomar cuidado de tirar o CSS daqui. Esse logo também não tem. Esse aqui também não tem. A gente pode deixar uma div como componente root aqui. Deixei como título. Não tem esse existente. Depois a gente vai fazer aqui um roteamento. Aqui também não tem nada. Então, ele fez o reload ali já. Deixa eu só fazer aqui de novo. Como a gente escolheu tudo ali. Vamos fazer o nosso teste. Ele tem que mostrar a página. Então, está aqui mostrando. Tudo bonitinho. Não tem as páginas ainda da nossa SPA.

**[11:12]** Mas é o ambiente mais simples que a gente tem. Sem esforço e tornando fácil aqui toda a nossa pasta do Authentication Flow. Então, nas próximas aulas, a gente vai construir todo o cenário. Algumas coisas específicas do React. Eu quero que você entenda não somente esse fluxo, mas necessidades que a gente precisa ter no meio do código para trabalhar com esse fluxo. Alguns cuidados no próprio front. Essas dicas, a ideia vai servir se você estiver trabalhando com Vue, com Angular e etc. Claro que eu não vou mostrar. Mas a ideia mesmo, você vai usar as políticas, a forma dessa lib de trabalhar. Então, pessoal, vamos pela nossa saga.

**[11:58]** É isso aí e até a próxima.

---

← [Teoria do Implicit Flow](../m08-fluxo-de-auth-implicit-flow/f328-m08-a01-teoria-do-implicit-flow.md) · [Criando páginas necessárias para a autenticação](../m08-fluxo-de-auth-implicit-flow/f328-m08-a03-criando-paginas-necessarias-para-a-autenticacao.md) →
