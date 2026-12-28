---
tipo: aula
curso: "Analista de Dados"
disciplina: "Git e GitHub - Controle de Versão e Colaboração"
modulo: "Introdução ao Git e Controle de Versão"
aula: 2
titulo: "Instalação do Git"
duracao: "05:45"
status: transcrita
conteudo_id: 62568
video_id: "c4957373-c1d5-41af-8543-40c64d2ea5dd"
temas: []
---

# Instalação do Git

[Analista de Dados](../../00-analista-de-dados.md) › [Git e GitHub - Controle de Versão e Colaboração](../da30-git-e-github-controle-de-versao-e-colaboracao.md) › [Introdução ao Git e Controle de Versão](da30-m02-introducao-ao-git-e-controle-de-versao.md)

← [O que é Git e por que usá-lo?](../m02-introducao-ao-git-e-controle-de-versao/da30-m02-a01-o-que-e-git-e-por-que-usa-lo.md) · [Criando o Primeiro Repositório Local](../m03-utilizando-git-no-terminal-e-no-vscode/da30-m03-a01-criando-o-primeiro-repositorio-local.md) →

Material: <https://drive.google.com/file/d/1mMlJf_zLFwrwcqHQBIe_2SZjKy4Sk8yC/view?usp=sharing>

## Transcrição

**[00:00]** Agora que já entendemos o que é o Git e como que ele pode facilitar a organização e o versionamento dos nossos projetos e dos nossos códigos, bora instalar ele no nosso computador e configurar pra ir aprendendo na prática como utilizar essa ferramenta? Como eu disse na última aula, o Git nada mais é do que um software. Então, ele já vem pré-instalado em alguns sistemas operacionais, como algumas versões do Linux e algumas versões do Mac. Mas, caso você esteja com Windows, como eu, a gente vai realizar a instalação através do site oficial do Git. Então, basta você entrar no site oficial do Git, pesquisando por ele no Google. Então, entrando na parte de Downloads do site, a gente vai ver a seleção de sistemas operacionais. A gente clica em Windows, seleciona a configuração do nosso computador e baixa o instalador do Git.

**[00:51]** Finalizando o download do instalador do Git, você pode estar executando o instalador e seguindo as recomendações de instalação que já vem pré-definidas, clicando apenas em Next, até finalizar a instalação. Quando a instalação for finalizada, o Git vai ter instalado alguns aplicativos no seu computador. Desses aplicativos, o que importa agora e o que a gente vai utilizar é o Git Bash, que a gente chama de Terminal Git, onde a gente vai conseguir rodar os comandos principais do Git pra ir versionando o nosso código. Então, procure aí na sua barra de pesquisa ou nos seus aplicativos o Git Bash e abra ele no seu computador. Quando ele abrir, ele vai ter essa carinha de terminal. Pode estar com alguma outra configuração de cor, mas ele vai ter mais ou menos essa carinha aqui, de terminal. E pra verificar se a gente instalou e deu tudo certo na versão do nosso Git, a gente vai rodar um comando git --"version".

**[01:42]** Rodando o comando, a gente verifica que a nossa instalação foi feita com sucesso, a gente tem a versão que a gente está trabalhando no Git. Essa, no momento, é a mais recente. Se você estiver vendo essa aula um pouco mais pra frente, provavelmente seja uma versão diferente, mas não tem problema. Essas versões todas são compatíveis com o versionamento de código do Git. Beleza? Agora que já instalamos corretamente o Git, a gente vai precisar fazer uma configuração inicial. Isso é importante porque, se a gente for fazer uma configuração inicial, isso é importante porque, toda vez que a gente for registrar alguma alteração na versão do nosso projeto, que a gente for fazer algum commit e o Git vai salvar essa versão do nosso projeto, ele precisa saber quem que está mandando essas alterações, quem que está fazendo essas mudanças no código.

**[02:27]** Então, por isso que a gente tem que configurar com o nosso nome e o nosso e-mail. É importante ter atenção pro e-mail que você for utilizar, a gente pode trocar isso mais pra frente, mas a gente vai precisar utilizar esse mesmo e-mail na conta do nosso GitHub futuramente. Então, vamos fazer a configuração inicial. Então, pra essa configuração, primeiro de nome, a gente vai digitar esse comando aqui, git config "-global user.name", e após o user.name, a gente abre aspas e vai digitar o nosso nome. Então, eu vou digitar viciani-brenner e vou rodar Enter. E aí, eu configurei com o nome viciani-brenner, não deu nenhum retorno de erro. A gente vai configurar agora o nosso e-mail, a gente depois verifica se as informações ficaram salvas.

**[03:15]** Pra configurar o nosso e-mail, a gente vai rodar o mesmo comando, mas em vez de user.name, a gente vai usar user.email. A gente pode apertar a tecla seta pra cima do teclado e a gente vai ter acesso ao último comando que a gente digitou. E a gente pode apagar apenas o final. Caso você queira, pode digitar tudo também, mas isso é uma dica de atalho que a gente utiliza dentro do terminal. E aí, aqui no e-mail, você pode utilizar um e-mail que você utiliza com frequência ou criar um e-mail pra depois utilizar na sua conta do GitHub também. Então, eu vou colocar o meu e-mail aqui, e a gente vai verificar agora se essa configuração deu certo. Vamos verificar se o e-mail e se o nome ficaram gravados na configuração do Git.

**[04:00]** Pra isso, a gente vai rodar um comando muito parecido com esse comando anterior. Então, a gente pode reaproveitar uma parte dele. A gente vai rodar o comando git config //global //list. Então, a gente vai aproveitar toda a parte do git config //global ou //global, depende de como que você lê aqui o código, não faz muita diferença. E aí, a gente apaga todo o final ali, e em vez de user.email, a gente coloca //list. E a gente vai pedir pra ele listar a configuração global do terminal. E aí, ele tá listando aqui, ó, username vivianebrenner e useremail teste. No seu terminal tem que estar aparecendo aí o e-mail que você configurou e o nome que você configurou. Poxa, preciso alterar o e-mail, eu errei uma letra no e-mail que eu tava configurando.

**[04:47]** Sem problema, é só você rodar o mesmo comando novamente que ele vai sobrescrever essa configuração. Vamos testar, troquei pra teste.email.com. A gente roda de novo o git config //global //list. E agora, eu tenho o e-mail aqui alterado, né? Então, eu tenho o username e o e-mail aqui alterado. A gente não vai dar importância pra essa informação aqui, o que importa nesse momento é tanto o nome quanto o e-mail estarem configurados pras próximas aulas a gente conseguir começar a testar o versionamento, como que a gente faz um commit, e como que a gente vai avançando aí no conteúdo, beleza? Então, na próxima aula, a gente vai criar o nosso primeiro repositório, o nosso primeiro projeto, e aprender os comandos básicos do git ali pra tá começando a usar ele como um gestor de controle de versão dos nossos projetos e dos nossos arquivos.

**[05:43]** Vejo você na próxima aula.

---

← [O que é Git e por que usá-lo?](../m02-introducao-ao-git-e-controle-de-versao/da30-m02-a01-o-que-e-git-e-por-que-usa-lo.md) · [Criando o Primeiro Repositório Local](../m03-utilizando-git-no-terminal-e-no-vscode/da30-m03-a01-criando-o-primeiro-repositorio-local.md) →
