---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Pipeline CI / CD do Zero ao Master"
aula: 1
titulo: "Introdução"
duracao: "13:54"
status: transcrita
conteudo_id: 976
video_id: "edbcaa50-a033-4024-a3c7-81642213adc1"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Pipeline CI / CD do Zero ao Master](dp07-m18-pipeline-ci-cd-do-zero-ao-master.md)

← [Publicação no GitHub Actions Marketplace](../m17-criando-suas-proprias-actions/dp07-m17-a16-publicacao-no-github-actions-marketplace.md) · [CI Básica](../m18-pipeline-ci-cd-do-zero-ao-master/dp07-m18-a02-ci-basica.md) →

## Conteúdo

URL do Projeto:

[https://github.com/KubeDev/desafio-cicd-01](https://github.com/KubeDev/desafio-cicd-01)

## Transcrição

**[00:00]** Fala aí, galera! Beleza? Seja bem-vindo, seja bem-vinda à nossa aula aqui no canal. Hoje o objetivo é mostrar para você como montar uma pipeline CICG do absoluto zero, utilizando todo o conhecimento que você adquire na formação DevOps Pro para montar essa pipeline que você pode utilizar num ambiente de produção tranquilamente, porque nós vamos seguir aqui as principais práticas de mercado. Vamos executar testes na integração contínua, nós vamos fazer deploy em um ambiente de homologação ou um ambiente preliminar, vamos dizer assim. Vamos executar testes end-to-end, vamos executar testes de ponta a ponta para garantir que essa nova versão está atendendo aos requisitos para fazer deploy em produção e depois nós vamos colocar esse cara para rodar no ambiente de produção. Então nós vamos utilizar aqui múltiplos ambientes para executar a aplicação, vamos montar a pipeline utilizando os principais estágios de verificação de tarefas de uma pipeline CI, CD e tudo isso seguindo as boas práticas.

**[01:14]** A gente vai fazer isso de forma modular, reaproveitável, utilizando os principais recursos do GitHub Actions. Então, se você quer aprender, cola aqui que essa aula está maneiríssima, certo? Bom, vamos lá, pessoal. Vamos entender aqui primeiro o que a gente vai fazer e quais são os passos que a gente vai executar aqui nessa aula, certo? Eu vou compartilhar aqui a minha tela beleza compartilhar aqui ok então aqui com a tela já compartilhada aqui no caso que a gente vai fazer tá eu vou entrar aqui tá eu vou mostrar primeiro pra você o diagrama de passo a passo que nós vamos fazer aqui certo porque o objetivo o objetivo da Pipeline CICD, só para a gente complementar aqui, o que é uma Pipeline CICD?

**[02:11]** A Pipeline CICD é uma automação que você vai criar para fazer todo o processo de entrega da sua aplicação, desde o commit do código até o deploy no ambiente. Então, a Pip CI e CD vai começar no commit do código do desenvolvedor, da desenvolvedora, e vai terminar com ele fazendo o deploy no ambiente. Então, a pipeline de CI, que é a integração contínua, ela vai fazer o quê? Qual é o objetivo da pipeline de integração contínua, ela vai fazer o quê? Qual é o objetivo da pipeline de integração contínua? Pegar um código novo, com novas features, com correções de bugs, enfim, com novidades para gerar uma nova versão de um novo produto e incorporar esse código nesse projeto já existente, nesse código que já existe.

**[03:07]** E aí o objetivo da pipeline de CI é fazer a garantia de que toda a qualidade necessária para se gerar uma nova versão, ela está sendo obedecida. Eu vou pegar essas alterações de código e verificar se está comprometendo a qualidade ou não do meu projeto. Então, eu vou executar testes, análise de vulnerabilidade, vou verificar se meu código está compilando. Tudo isso que é necessário para garantir uma nova release, uma nova versão. E aí, já com a release criada, com essa nova versão criada, eu vou fazer o deploy dessa aplicação no ambiente. Eu posso fazer a automação para fazer o deploy direto num ambiente de homologação, de teste, por aí vai, e deixar quieto, fazer o processo de deploy em produção de forma manual.

**[04:03]** Mas não é a maneira mais eficiente de fazer deploy no seu ambiente de produção. O ideal é que você faça automatizado também. E aí, para isso, você precisa também garantir a qualidade dessa aplicação no ambiente que está sendo executado. Então, você vai fazer o deploy aqui em homologação, fazer os testes necessários nesse ambiente que deve ser o mais próximo possível ao de produção e aí você, com tudo certo, vai fazer aqui o deploy no ambiente de produção. Então, basicamente, essa é a função da pipeline de CICD. E é isso que a gente vai fazer aqui hoje. Então, aqui, vamos só voltar no nosso diagrama para entender quais são as etapas que a gente vai executar nesse projeto.

**[04:55]** A primeira etapa é a criação da pipeline de integração contínua. Eu sempre falo para vocês que se você vai começar a criar uma pipeline, você está começando, você quer já entregar um valor rápido no seu projeto, começa pela pipeline de CI, porque normalmente é uma pipeline que é mais simples de implementar, porque você está criando ali uma nova versão da aplicação, você está criando uma nova release e ela não tem muito impacto no ambiente de produção que você não tá fazendo depois direto ali em produção em um ambiente então começa pela integração contínua certo a Fabrício mais cara é no meu trabalho não tem todas essas etapas aqui que você tá mostrando e tal beleza vocêleza, você está pegando aqui um fluxo completo, você está pegando aqui uma pipeline completa.

**[05:49]** Não tem como implementar tudo isso de uma vez? Cara, analisa as etapas que você consegue implementar nesse momento, amadurece o processo de entrega e o processo de release na empresa, otimiza o processo, revisa, coloca as etapas de segurança também e aí você inclui aqui na pipeline. O importante é você começar. Você precisa começar de um ponto e, é claro, ir depois evoluindo. Então, o que a gente vai fazer aqui na integração contínua? Primeiro, nós vamos fazer o build a gente vai garantir que o projeto ele tá compilando na primeira coisa que você tem que verificar se você vai fazer o depósito de uma aplicação em um ambiente é verificar se esse código compila ele não ele não compila, cara, já está errado, você não vai nem continuar o processo de criação de uma release, porque não está compilando, certo?

**[06:51]** Depois, nós vamos verificar aqui a parte de qualidade. Então, nós vamos executar testes, fazer análise de código, tudo que é necessário para garantir que a aplicação não só compila, que é necessário para garantir que a aplicação não só compila, mas ela está funcionando, seguindo os padrões de qualidade que a gente especificou. Se os testes de unidade estão funcionando, se está tendo o teste de integração está funcionando também, se eu consigo integrar com serviços externos, análise de código, verificar se está ali obedecendo os padrões de qualidade de código, para isso a gente vai utilizar aqui o Sonar Cube. Então, aqui a gente vai passar por essa etapa de teste e QA para garantir essa qualidade.

**[07:42]** Beleza? Depois passou, está tudo certo, está com o nível de qualidade correto. O que eu vou fazer? Eu vou fazer aqui a criação da minha release. Eu vou fazer todo o processo que vai garantir a criação dessa minha nova versão. Mas não vou deixar de verificar a qualidade também, porque, no caso, eu vou verificar se eu tenho... se todos os padrões que eu determinei de qualidade para o meu arquivo Dockerfile vão ser seguidos. Aqui, no caso, a gente vai trabalhar com um projeto com Docker e Kubernetes. Vou fazer aqui a verificação de qualidade também na minha imagem ver se tem alguma vulnerabilidade tudo mais e aí sim eu vou subir aqui esse projeto do docker o meu docker regis que aí a partir desse momento aqui eu tenho uma crise criada, certo? E aí depois a gente vai fazer o processo de entrega contínua, onde eu vou pegar essa minha nova release, essa nova imagem que eu criei, vou fazer o deploy aqui no ambiente de homologação, vou executar aqui os testes necessários para verificar também a qualidade da aplicação e do ambiente, ver se está atendendo os requisitos, para colocar depois em produção.

**[09:08]** Então, é isso aqui que a gente vai fazer. Galera, eu não vou entrar aqui em pontos de detalhes técnicos do GitHub e do GitHub Actions, porque isso tem lá na formação DevOps Pro. Eu vou falar aqui os tópicos da formação DevOps Pro para você acessar, mas o objetivo aqui é realmente montar essa pipeline. Então, eu entendo que você ou já assistiu às aulas ou tem um conhecimento já preliminar de GitHub e de GitHub Actions, certo? Eu já dei aqui um spoiler, soltei aqui um spoiler sobre como a gente vai trabalhar aqui, no caso, trabalhando com Docker e com Kubernetes. Então, eu tenho alguns requisitos também de ambiente aqui que eu preciso criar.

**[09:58]** Para montar aqui esse projeto, para a gente montar aqui essa automação, é importante o seguinte, você tem que ter aqui alguns recursos criados. Eu, no caso aqui, todo o meu ambiente está sendo criado no Azure, mas você pode fazer aqui a criação desse ambiente em qualquer lugar. Você pode criar no Azure, você pode criar na AWS, você pode criar no Google, você pode criar on-premise, você pode ter o seu self-runner utilizando o GitHub Actions, você pode ter na DigitalOcean, não tem problema nenhum. O importante é que você tenha um cluster Kubernetes, que é onde a gente vai trabalhar aqui para fazer o deploy da aplicação.

**[10:47]** Você vai utilizar um Docker HASH, no caso aqui eu vou utilizar o Docker Hub, e é importante ter também o SonarQube sendo executado. Você pode utilizar o SonarQube como serviço de plataforma, utilizando o Sonar kill be cloud ou você pode montar também é um servidor com o sonar kill be rodando eu no caso aqui eu tenho táê cadê eu tenho uma vm eu tenho uma máquina virtual que está rodando aqui o o sonar cube certo inclusive já tá aqui você pode é acessar criar esse servidor certo ou você pode utilizar o sonar cube cloud beleza então vamos lá deixa eu agora voltar aqui e o projeto que a gente vai utilizar é um projeto escrito em dotnet em c sharp certo que é uma aplicação de review de filmes certo a gente vai subir essa aplicação n Nela, deixa eu abrir ela aqui.

**[12:06]** Nela aqui, eu tenho... Deixa eu fazer um zoom aqui. Mas nessa aplicação, eu tenho aqui os três testes que nós vamos utilizar. O teste de unidade, o teste de integração e o teste end-to-end. Aqui, no caso, esse teste end-to-end, ele está sendo utilizado aqui o Selenium WebDriver. Ah, mas pô Fabrício, eu uso outra ferramenta de teste end-to-end e tal. Não tem problema. Aqui o importante é você entender o conceito, como você pode colocar a execução de teste end-to-end na sua pipeline. A ferramenta que você vai estar utilizando aqui em end-to-end é mais uma questão de mudança de comandos.

**[12:52]** O importante é você entender aqui a estrutura de como montar a sua pipeline. Aqui nós temos um teste de unidade e um teste de integração. Aqui, no caso, eu só tenho um teste de unidade e um teste de integração. Aqui, no caso, eu só tenho um teste de unidade e um teste de integração, porque essa aplicação aqui é muito mais demonstrativa. É claro que aqui o teu teste de unidade vai ser muito maior. Você vai ter vários casos de testes aqui de unidade e integração, a mesma coisa. Mas como aqui a ideia é demonstrar o processo, eu quero que você foque nas etapas de construção da pipeline. Beleza? Então, tem que ter aí um cluster Kubernetes, você precisa ter o SonarKeyu rodando, seja Cloud ou não, e também ter um Docker Registry, certo?

**[13:44]** No caso aqui, a gente vai utilizar o Docker Hub. Ok? Então, vamos lá. ou não e também ter um docker registry, certo? No caso aqui, a gente vai utilizar o docker hub, ok? Então, vamos lá. Vamos para a criação aqui da nossa pipeline. Ok.

---

← [Publicação no GitHub Actions Marketplace](../m17-criando-suas-proprias-actions/dp07-m17-a16-publicacao-no-github-actions-marketplace.md) · [CI Básica](../m18-pipeline-ci-cd-do-zero-ao-master/dp07-m18-a02-ci-basica.md) →
