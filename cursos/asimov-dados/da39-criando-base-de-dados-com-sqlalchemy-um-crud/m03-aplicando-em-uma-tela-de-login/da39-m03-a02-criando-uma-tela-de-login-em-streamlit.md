---
tipo: aula
curso: "Analista de Dados"
disciplina: "Criando Base de Dados com SQLAlchemy – Um CRUD completo (projeto)"
modulo: "Aplicando em uma tela de login"
aula: 2
titulo: "Criando uma tela de login em Streamlit"
duracao: "15:10"
status: transcrita
conteudo_id: 888
video_id: "2ad80196-a9e0-4055-8f6f-ca4a2f1caf34"
temas: []
---

# Criando uma tela de login em Streamlit

[Analista de Dados](../../00-analista-de-dados.md) › [Criando Base de Dados com SQLAlchemy – Um CRUD completo (projeto)](../da39-criando-base-de-dados-com-sqlalchemy-um-crud.md) › [Aplicando em uma tela de login](da39-m03-aplicando-em-uma-tela-de-login.md)

← [Gerando senhas criptografadas seguras](../m03-aplicando-em-uma-tela-de-login/da39-m03-a01-gerando-senhas-criptografadas-seguras.md)

Material: <https://drive.google.com/file/d/1LnmunOwReM9wlqZkzzvLiWKTfdj6ii-L/view?usp=sharing>

## Transcrição

**[00:00]** Então, pessoal, bem-vindos a nossa última aula aqui do nosso projeto. Eu quero mostrar para vocês, então, já como utilizar essa base de dados numa aplicação real. Eu vou mostrar exatamente como a gente utiliza aqui na Asimov. Vou mostrar até um exemplo agora para vocês de alguns webapps que a gente tem internos, para o nosso uso próprio, que facilita o nosso trabalho. Vai ser uma tela de login que a gente vai construir nessa aula. E vocês vão ver que exatamente essa tela de login que eu vou ensinar vocês a fazer é o que a gente utiliza nos nossos webapps internos. Para vocês verem que é uma solução real, prática, funciona no dia a dia e é isso, uma aplicação que vocês vão ter para construir um aplicativo bom e prático. Então, olhando essa tela aqui, é uma central de webapps. Aqui a gente tem alguns dos webapps que a gente utiliza no nosso dia a dia. Para vocês verem que não é casa de ferreira e espeto de pau, não.

**[00:45]** Aqui o espeto é de ferro também, porque a gente utiliza esses conceitos que a gente ensina também nos nossos webapps. Então, por exemplo, aqui a gente tem um webapp de gestão de usuários que, basicamente, é a aplicação desse CRUD aí que a gente já falou com os usuários aqui da Asimov, tá. Daí aqui eu posso selecionar quem é que eu quero logar e fazer o login, tá. Aqui a gente tem outros logins e daí vocês podem ver que todos os nossos webapps eles vão ter uma tela aqui de login. E essa tela de login é criada da mesma forma que eu vou ensinar para vocês nessa aula, tá. Então, espero que vocês gostem. Então, essa tela de login vai ser criada em Stringed. Caso vocês não conheçam ainda a biblioteca Stringed, a gente tem nosso curso de Stringed. Caso vocês já conheçam, provavelmente vocês já conhecem, porque vocês já devem ter percebido que a gente utiliza bastante aqui dentro da Asimov, tá.

**[01:36]** Então, se vocês não conhecem, vão conhecer agora. Se vocês já conhecem, legal. Já instalei o Stringed aqui no meu Python, tá. Então, tá aqui dentro do requirements, caso não tenha instalado, dê um pip install Stringed, né. pip install Stringed, tá. Se você já instalado, ou você pode instalar o requirements que a gente mostrou lá nas primeiras aulas, tá. Então, import Stringed, sst, e eu já vou... Ah, uma coisa, saibam o código que a gente criou na aula 6? Que é aquele código final com todo o nosso CRUD? Eu vou só modificar o nome dele pra CRUD. E eu vou utilizar esse mesmo código na aula 7, tá.

**[02:22]** Então, from crud, tô importando todos os códigos, todas as funções que foram criadas dentro desse código CRUD. Agora, pra este código aqui, 07 script, 07 aula, tá. from crud, import, ler, todos os usuários, tá. Agora eu vou criar minha tela de login, def login, with, eu sempre gosto de colocar isso dentro de um container, né, com bordas. Eu vou mostrar pra vocês o que é isso. st.container, com as bordas true, st.markdown, bem, vindo a tela de login, tá.

**[03:16]** Eu gosto sempre de colocar também o def main, que é a minha função principal, e aqui eu vou rodar a tela de login, if name == main, vou rodar a função main, tá. Vamos rodar esse código, vamos ver o que a gente tem até aqui. Isso é o bom do Streamlit, que a gente pode fazer uma coisa, uma criação de código, um desenvolvimento bem iterativo. Então a gente cria um elementinho e já visualiza. Cria outro elementinho e já visualiza. Fica bem bom de desenvolver assim. Streamlit, run, que é rodar em inglês, e o código, o meu código que eu quero rodar, aula.py, tá.

**[04:06]** Rodei. Escrevi Streamlit errado aqui. Streamlit, aqui já vai abrir automaticamente pra mim. O que eu tenho por enquanto? Só o bem vindo a tela de login, tá. Esse container com a border true, faz com que tudo que eu escrevo agora fique dentro dessas bordas. Então se eu colocasse false aqui, salvei, vou dar um rerun, sumiria minhas bordas, tá. Eu acho que com as bordas fica mais bonitinho. Primeira coisa, vou ler todos os usuários. Bom, ali todos os usuários. Lidos todos os usuários. Eu vou colocar um select box, né, pra gente selecionar qual usuário tá tentando ser logado. Antes disso, eu vou, se vocês se lembrarem, isso aqui ele retorna uma lista, né.

**[04:53]** Essa função como a gente criou lá no nosso CRUD, retorna uma lista. Eu vou transformar isso aqui num dicionário, que vai ter aqui o nome do usuário e depois, sim, a instância da classe usuário, tá. Então, from usuário.name, dois pontos, usuário, for user, usuário, em usuários, tá. Compreensão em listas aqui. Caso vocês não conheçam, no Python básico, o Python Starter tem aula sobre compreensão em listas, tá. Até pra vocês verem o que são os usuários, a gente pode ver os dois, ó. st.write, como é que ele tava originalmente, só pra vocês entenderem o que aconteceu, qual modificação eu fiz. Vou salvar, aqui a gente tá mostrando essas variáveis no nosso webapp.

**[05:42]** Vou dar um rerun. Ok, nome, aqui é nome, sempre trocando inglês pro português. Tá aqui, ó. Primeiro eu tinha simplesmente só usuários, tá só Adrian Soares, vamos criar mais um, uns dois usuários aqui. Tem o Adriano Soares, lá no meu CRUD, tá. Então, eu vou criar Juliano Fascione, e a senha dele vai ser Juli, Juliano Luiza, e a senha dela vai ser Lu, tá.

**[06:31]** Tô criando esses dois novos usuários, nossa base de dados. Pronto, rodou. Vamos ver se já criou. Tá aqui, Juliano e Luiza, perfeito. Vamos voltar lá pro nosso código dançal. Vou rodar meu Streamlit de novo, porque eu tive que parar aqui pra conseguir rodar os códigos. Streamlit run 07.0. Beleza. Antes, no início, a gente tinha uma lista, que o Streamlit mostra uma lista, tá. A lista só com os usuários, e agora a gente tem um dicionário. Você pode ver que até as chavezinhas mudou. E daí agora o dicionário tem o nome do usuário e o mesmo elemento que tinha lá dentro da minha lista.

**[07:18]** Nome do usuário, o mesmo elemento, tá. Isso vai facilitar depois pra nós. E primeira coisa, eu vou colocar um select box pra gente selecionar qual usuário a gente quer, com qual usuário a gente quer logar, né. Então o nome do usuário vai ser igual a st.selectbox. Selecione o usuário. Aqui eu vou passar usuários.keys. Acho que eu tenho que passar uma lista dos valores do select box, não tenho certeza. Vamos ver. Salvei, dei um rerun, tá aqui. Adriano, Juliano, Luísa.

**[08:03]** Já posso selecionar os usuários, tá. Agora vou pedir pra ele digitar sua senha. Vai ser st.textinput. Digite sua senha. Aqui a type vai ser igual a password. Vamos ver como é que ficou. Salvei, vou dar um rerun. Aqui, digite sua senha. Quando eu coloco o type password, password da senha em inglês, ele já fica com o campinho de senha, fica oculto, se eu clicar aqui eu consigo visualizar. Que nem um campo de senha normal. E agora eu vou criar um botão, if st.button.logar.

**[08:57]** Então eu vou criar um botão, e se esse botão for clicado, ele vai entrar dentro desse meu if. Então esse botão sempre fica falso, a não ser no momento, no instante que ele é clicado. O usuário, no momento que eu clicar, o usuário vai ser quem? Eu posso retornar ele do meu dicionário original. Usuários, nome do usuário. Então eu vou retornar lá do meu dicionário, vou pegar aqui, nome do usuário. Eu selecionei todas as keys, então eu sei que todos os valores de nome do usuário estão dentro do meu dicionário. E agora, if usuário.verificaSenha, você lembra da função que a gente criou anteriormente? VerificaSenha, eu vou verificar a senha com a senha que foi passada.

**[09:45]** Se true, então vou dar um st.success. Login efetuado com sucesso. Vou colocar na minha SessionState só pra gente já saber que o usuário é igual ao usuário. Depois, no continuário do nosso código, a gente sempre vai poder acessar qual foi o usuário que logou através deste elemento da SessionState. E eu vou dizer que st.SessionState logado igual a true. Vou dar só pra dar um efeito, uma balaca. Não sei se se fala isso aqui em outros lugares, mas no Rio Grande do Sul a gente fala balaca.

**[10:34]** Que é só pra dar aquele tchan. Também não sei se isso é o que se fala aqui. Vou dar um from time import sleep. Vou pedir pra ele esperar um segundinho. E daí sim, depois ele vai mostrar esse login efetuado com sucesso, vai esperar um segundinho e vai entrar no meu webapp de fato. Depois desse sleep, a gente vai dar um st.rerun. Esse rerun vai fazer com que a gente saia da nossa tela de login e entre no nosso webapp. Ele vai rodar de novo o nosso código. Else, se a verificação der falso, ou seja, a senha foi digitada errada, eu vou dar um st.error senha incorreta.

**[11:28]** Vamos ver se isso aqui está funcionando. Salvei, vou dar um rerun. Já está meu botãozinho de logar. Qual é a senha que eu tinha? Deixa eu até verificar de novo aqui qual é a minha senha. Criado minha senha com underline. Vamos escrever minha senha com underline. Vamos ver se está certinho isso. Logar. Login efetuado com sucesso. Agora se eu tivesse errado a senha, senha incorreta. E não teria logado. Vou mostrar pra vocês que não teria logado. Como é que a gente faz o login daí? De fato, a gente vai utilizar este sessionStateLogado pra saber se a gente está logado ou não. Então, meu main, o que ele vai ser? If not st.sessionStateLogado in st.sessionState.

**[12:21]** Primeiro a gente vai criar essa variável no meu sessionState caso ela não tenha sido criada ainda. Logado. Igual a true. Falso, quer dizer. If not. Logado. Se eu não estou logado, o que vai acontecer? Eu caio no meu login. Else st.markdown. Bem-vindo ao webapp. Então, abriu meu stream. Ele não tem a variável logado ainda dentro da sessionState. O que ele vai fazer?

**[13:06]** Vai criar essa variável chamada falsa. Então, no momento que eu rodei esse código uma vez, ele já vai ter essa logada dentro da sessionState. Se eu não estiver logado, então se o logado estiver falso, eu vou cair na tela de login. Nessa função aqui. Eu vou cair nessa tela aqui. Se eu estiver logado, daí eu vou criar todo o meu webapp a partir desse else. Então, vamos ver se vai funcionando. Eu vou ter que dar um F5 aqui pra garantir que ele rode essa parte aqui do código. Então, vou dar um F5. Legal, a primeira coisa que a gente caiu só na nossa tela de login. Agora eu vou colocar minha senha com underline. Vamos ver se eu escrevi certinho. Tá certo. Logar. Login efetuado por certo. Bem-vindo ao webapp.

**[13:51]** E aqui, inclusive, eu posso salvar essa senha. E agora eu posso colocar todo o meu webapp e ele vai estar protegido de invasões, de terceiras, porque ele vai ter uma tela de login funcional no stream, em que a gente construiu toda a parte back-end dela, toda a base de dados em SQL. E aprendemos a criar uma senha segura com ela, utilizando o SQL Alchemist. Viram que ele é bem interessante, poderoso. Ele permite que nós nos conectemos com qualquer tipo de base de dados SQL, Postgres. Aqui foi MySQL. Qual que a gente foi? Sempre esqueço. SQLite a gente utilizou aqui. Podia ser MySQL, podia ser qualquer tipo de base de dados. E com isso, a gente finaliza o nosso projeto. Espero que tenham gostado. Espero que tenham gostado de aprender a fazer um CRUD com a SQL Alchemist.

**[14:36]** Espero que tenham aprendido, reforçado seus conhecimentos na parte de orientação a objetos, na utilização de classes e suas instâncias. E espero que tenham gostado em geral. Se vocês não gostaram também, deixem aqui, nos avisem, falem Ah, não, Adriano, preferia que tivesse feito desse jeito, desse jeito. Beleza, todas as informações, os feedbacks são utilizados para os nossos próximos projetos. Muito obrigado pela paciência de vocês. Muito obrigado por terem assistido até aqui. Um grande abraço e nos vemos nos próximos projetos da Asimov.

---

← [Gerando senhas criptografadas seguras](../m03-aplicando-em-uma-tela-de-login/da39-m03-a01-gerando-senhas-criptografadas-seguras.md)
