---
tipo: aula
curso: "Analista de Dados"
disciplina: "Git e GitHub - Controle de Versão e Colaboração"
modulo: "Introdução ao Git e Controle de Versão"
aula: 1
titulo: "O que é Git e por que usá-lo?"
duracao: "06:25"
status: transcrita
conteudo_id: 62567
video_id: "fa38d786-bd64-4b7d-959a-b404eb6de1dd"
temas: []
---

# O que é Git e por que usá-lo?

[Analista de Dados](../../00-analista-de-dados.md) › [Git e GitHub - Controle de Versão e Colaboração](../da30-git-e-github-controle-de-versao-e-colaboracao.md) › [Introdução ao Git e Controle de Versão](da30-m02-introducao-ao-git-e-controle-de-versao.md)

← [O que vamos aprender nesse curso](../m01-boas-vindas/da30-m01-a01-o-que-vamos-aprender-nesse-curso.md) · [Instalação do Git](../m02-introducao-ao-git-e-controle-de-versao/da30-m02-a02-instalacao-do-git.md) →

Material: <https://drive.google.com/file/d/1mMlJf_zLFwrwcqHQBIe_2SZjKy4Sk8yC/view?usp=sharing>

## Transcrição

**[00:00]** Bom pessoal, vamos dar início à nossa primeira aula de Git. E hoje a gente vai falar sobre um assunto muito importante que facilita o dia-a-dia de quem trabalha com desenvolvimento de código, com criações de automações ou projetos digitais, que é o controle de versão. Já aconteceu com você de estar trabalhando num arquivo importante e perder esse arquivo? Ou ainda estar trabalhando em algumas alterações e querer reverter a alteração que você fez, mas o Ctrl-Z não volta o suficiente? Ou também trabalhar em um TCC, em um relatório importante e aí criar uma pasta e ter várias cópias do seu documento em várias versões diferentes que você vai salvando por segurança?

**[00:47]** E se perder um pouco no meio de tanta versão e acabar virando uma bagunça? Bom, se você já passou por algum desses problemas, esse conteúdo vai te ajudar muito. Porque o Git resolve exatamente isso. Mas antes da gente sair instalando o Git, configurando no nosso computador, vamos entender primeiro o que ele é de fato e por que ele é tão importante para nos auxiliar nesse controle de versão? Bom, o Git nada mais é do que um software de sistema de controle de versão. E ele facilita muito o nosso dia-a-dia porque a gente consegue estar controlando e monitorando todas as alterações que a gente faz no nosso código, permitindo que a gente volte nessas alterações caso seja necessário. E como que ele faz esse controle de versão? Então, com o Git, você pode criar pontos de salvamento dentro do seu código, dentro do seu projeto.

**[01:37]** A gente chama esses pontos de salvamento de commit. Então, cada vez que você faz alguma alteração no seu código, você pode salvar um commit, um ponto de salvamento do seu código, e isso fica registrado. Bom, mas se você já está acostumado a salvar seus arquivos em pastas, com várias cópias em versões diferentes, você deve estar se perguntando qual que é a diferença de um ponto de salvamento, uma versão, do que as versões que eu salvo dentro da pasta do meu computador. Bom, a diferença está justamente no número de arquivos que isso gera e na facilidade de conseguir recuperar algum ponto específico do seu código. Em vez de salvar várias cópias do seu código em versões diferentes, o Git mantém as versões salvas dentro do mesmo arquivo.

**[02:24]** Então, você vai ter uma única pasta para o seu projeto e dentro dela vão ter várias versões diferentes do seu código sem necessariamente duplicar aqueles arquivos. Então, isso facilita bastante na organização e também na questão de memória e de desempenho em si do seu computador e do seu projeto como um todo. Um outro diferencial do Git é que ele não armazena apenas as versões diferentes do seu código. Ele também armazena todo um histórico das alterações que foram feitas. Então, cada vírgula, cada palavra, cada espaço que foi alterado no seu commit fica registrado, além da data, da hora e de quem realizou aquele commit. Isso facilita bastante quando a gente quer voltar em algum ponto específico ou recuperar alguma informação que a gente deletou ou retirou do nosso projeto.

**[03:12]** E outro ponto legal é que você consegue trabalhar offline com o Git. Diferente de outros sistemas de versionamento de código, de controle de versões, o Git não precisa estar conectado na internet para funcionar. Você consegue trabalhar de qualquer lugar, a qualquer momento, e ir versionando e salvando o seu código de forma local no seu computador. E aí depois, se você quiser posteriormente colocar isso numa nuvem, você pode se conectar na internet e subir essas informações. Mas ele não necessariamente precisa de internet para funcionar. Vamos ver na prática como que esses pontos de salvamento funcionam e esse controle de versão? Então, o Git vai funcionar como uma linha do tempo do seu código. E aí, toda vez que você fizer uma alteração no seu código e desejar criar um ponto de salvamento, você realiza um commit e você vai gravar um registro exatamente do código naquele momento específico que você criou o commit.

**[04:09]** Ou seja, toda vez que você faz alguma alteração no código, você cria uma variável ou cria uma função dentro do seu código, você pode fazer um commit. Cada ponto na nossa linha do tempo representa um commit, um checkpoint do seu código, onde você pode estar voltando caso você esteja se envolvendo e essa aplicação quebre em algum momento da linha do tempo, você pode retornar até o momento em que a aplicação estava funcionando corretamente. É como um save point de um jogo online, um jogo de computador, de videogame ou de celular. Quando a gente inicia no jogo, na fase 0, no início, você vai evoluindo durante as fases do jogo e passando por alguns save points ou checkpoints.

**[04:54]** Então, se você morrer em algum momento, você não vai voltar para a fase inicial de novo, você vai seguir a partir daquele save point que você tinha passado, daquele seu ponto de salvamento. E a mesma coisa acontece aqui no código. Se você precisar voltar para algum momento anterior de alguma alteração que você fez, você vai encontrar os seus commits e vai conseguir retornar nessa linha do tempo do código. Mas se o Git funciona localmente no seu computador, você pode estar se perguntando como que você vai trabalhar com outras pessoas, com uma equipe ou com algum colega que esteja te ajudando a desenvolver alguma automação ou alguma aplicação. Você não vai estar se comunicando com o seu colega, avisando por e-mail ou por WhatsApp ou levando o código num pendrive para ele acompanhar as alterações.

**[05:41]** Ou avisando ali por mensagem, alterei a linha 5, criei uma função na linha 20. É nesse ponto que entra o GitHub. O GitHub serve como uma nuvem, uma plataforma online, onde a gente vai centralizar todos esses projetos que a gente está desenvolvendo com o Git para que fique disponível para outras pessoas poderem colaborar. E aí a gente vai ver ao longo do curso, na prática, como que o GitHub funciona, como que o Git e o GitHub se integram e como que a gente pode estar utilizando essas ferramentas para facilitar o nosso dia a dia no desenvolvimento das nossas aplicações. Na próxima aula, a gente vai entender como instalar o Git, como configurar o nosso setup para dar início às nossas práticas. Então, te aguardo lá.

---

← [O que vamos aprender nesse curso](../m01-boas-vindas/da30-m01-a01-o-que-vamos-aprender-nesse-curso.md) · [Instalação do Git](../m02-introducao-ao-git-e-controle-de-versao/da30-m02-a02-instalacao-do-git.md) →
