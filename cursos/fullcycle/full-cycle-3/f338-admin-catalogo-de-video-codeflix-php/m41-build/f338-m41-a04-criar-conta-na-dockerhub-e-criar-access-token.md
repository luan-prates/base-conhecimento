---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Build"
aula: 4
titulo: "Criar conta na dockerhub e criar access token"
duracao: "03:14"
status: transcrita
conteudo_id: 10463
video_id: "e31bd9c3-387a-4397-bb96-228d91f005df"
temas: []
---

# Criar conta na dockerhub e criar access token

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Build](f338-m41-build.md)

← [Fazer build da aplicação laravel com docker](../m41-build/f338-m41-a03-fazer-build-da-aplicacao-laravel-com-docker.md) · [Criar processo de build do github actions](../m41-build/f338-m41-a05-criar-processo-de-build-do-github-actions.md) →

## Transcrição

**[00:00]** O que é que você precisa fazer agora para conseguir fazer o teste? Eu criei uma conta nova aqui, na realidade é uma conta só para mostrar esse processo para não expor outras informações pessoais de outros projetos que eu tenho, vou criar uma conta aqui com o email do gmail que eu tenho, deixa eu aumentar aqui o zoom um pouco para ter uma melhor visualização, e é isso que você tem que fazer caso ainda não tenha uma conta no docker hub. Talvez você tenha uma conta no docker hub e você pode vir aqui em accounts settings ou configurações, e aqui nós temos essa parte de segurança, security, e nós temos esse menuzinho aqui, essa opção de access token, então nós vamos criar um novo token de acesso, porque com esse token aqui, é o que nós vamos utilizar no nosso processo de build, para depois que o GitHub fizer a nossa imagem, fazer esse build que a gente fez agora, ele mandar essa imagem para cá com uma tag diferente, que basicamente o que vai fazer?

**[00:51]** Toda vez que eu fizer o build, ou seja, fazer um push, pode ser um push, mais comum um push, para um branch específico, no caso a gente vai utilizar o branch deployment, deployment barra alguma coisa, para especificar o que foi feito, no caso, quando você tiver o projeto realmente em produção, você pode utilizar a branch main, porque aqui eu quero só mostrar em questões de didática, porque eu estou utilizando essa branch só para ter um módulo separado, um módulo extra, enfim. Então basicamente toda vez que você der um push nessa branch da gente, que a gente acabou de criar, deployment barra alguma coisa, ele vai fazer o build dessa aplicação, exatamente o que a gente fez agora, criar uma tag, uma tag única, e vai mandar essa imagem para cá, para essa nossa conta aqui, do GitHub, não do GitHub, desculpa, do Docker Hub, então GitHub manda para o Docker Hub, e no servidor que estiver rodando esse microserviço, basta simplesmente ter um listing, que vai ficar simplesmente ouvindo esse nosso conto do GitHub, e essa imagem vê que toda vez que tem uma nova versão, ele vai lá e simplesmente faz o download, aí você pode utilizar o Kubernetes, você pode utilizar o próprio Docker Swarm, enfim, não importa, então o que a gente tem que fazer agora neste momento é criar aqui o nosso access token do GitHub, do Docker Hub, não é tudo Hub, vou ficar meio confundido, Docker Hub, vou chamar ele de GitHub Token, só para identificar, GitHub Token, aqui eu dou as permissões, quais as permissões que eu quero dar, leitura, escrita e deletar, ou apenas leitura e escrita, vou deixar full aqui, sem problema, vou gerar isso aqui, ele me fala como que eu consigo utilizar este token, então docker login

**[02:37]** menos o, o usuário é carlosfj45, que é a conta que eu criei aqui, no caso é a sua conta do seu Docker Hub, e este é meu token, esta aqui é a minha informação sensível, esta aqui ninguém pode ter acesso, inclusive quando você estiver vendo este vídeo, já vou ter deletado este token, então, vou deixar aqui aberto, porque o nosso próximo passo agora, é criar o nosso processo de CD, entre aspas CD, onde a gente vai fazer o build, não processo de CD, eu chamo de build, que build seria realmente entregar o nosso projeto, o build desta aplicação no nosso servidor, que por enquanto não é foco deste treinamento aqui, você pode ver questões de Kubernetes, enfim.

---

← [Fazer build da aplicação laravel com docker](../m41-build/f338-m41-a03-fazer-build-da-aplicacao-laravel-com-docker.md) · [Criar processo de build do github actions](../m41-build/f338-m41-a05-criar-processo-de-build-do-github-actions.md) →
