---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Desafio"
aula: 1
titulo: "Desafio"
duracao: ""
status: transcrita
conteudo_id: 6748
video_id: "018eb95b-1d6d-4b90-8edc-a260fe8b8d9a"
temas: []
---

# Desafio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Desafio](f302-m09-desafio.md)

← [Opções - Dependência entre containers](../m08-docker-compose/f302-m08-a08-opcoes-dependencia-entre-containers.md) · [Desafio Go](../m09-desafio/f302-m09-a02-desafio-go.md) →

## Transcrição

**[00:00]** Boa! Se você chegou nesse vídeo é porque provavelmente você assistiu todos os outros e pegou a base que você precisava para trabalhar aí com o docker, tanto em ambiente de desenvolvimento como para fechar uma imagem pronta para produção. Obviamente que você sempre vai se descabelar um pouquinho com o docker no dia a dia quando você for configurar alguns dos seus ambientes, sempre tem algumas nuances que somente com muita malícia você vai pegando o jeito, mas saiba que essa base de docker que você precisava, você já tem nesse módulo e você já pode seguir em frente. Porém, obviamente, eu quero que você tenha a possibilidade de fixar tudo isso que a gente falou através de dois desafios que eu quero explicar rapidamente aqui pra você nesse vídeo e eu vou deixar disponível aí pra você, legal? Então saiba, são sempre desafios que a gente vai pedir um pouquinho mais pra você do que a gente mostrou pra fazer você pegar a autonomia e conseguir se virar, beleza? Então vamos lá, desafio número um.

**[01:11]** No desafio número um, o que a gente vai fazer no final das contas é gerar uma imagem Go, usando o Golang, então Go é uma linguagem fantástica, a gente vai usar no nosso curso Full Cycle 2.0, inclusive, mas a grande sacada é que essa imagem Go, quando acessada, quando a gente rodar o nosso container, simplesmente a gente tem que retornar para o usuário final escrito assim, olha, Full Cycle Rocks, legal? Então é só fazer uma imagem que você dá um print ali na Golang, aparecendo Full Cycle Rocks, legal? Uma dica, o Gol trabalha de forma compilada, então você vai gerar ali um arquivo binário do Gol, que vai imprimir isso na tela. Até então, eu acredito, se você entrar no site do Gol, você já vai ver que tem um Hello World, é só mudar ali para Full Cycle Rocks e beleza, mas aqui que vem a pegadinha, a cereja no bolo nesse desafio, a cereja no bolo é que essa imagem Golang, ela não pode ter mais que dois megas, então lembre-se, a parte teórica que a gente passou para você, inclusive, nesse módulo, é super importante para você conseguir chegar nesses dois megas, então vale a pena você dar uma olhada como você consegue fazer isso utilizando o Golang. Esse é o desafio número 1. O desafio número 2, ele é muito parecido com coisas que a gente já fez aqui no nosso módulo. O que a gente

**[02:54]** chegou a fazer no nosso módulo? A gente chegou a botar o Endinex na frente de um Laravel, quando você acessa o Endinex, o Endinex chama o Laravel, retorna o resultado para o Endinex, e daí mostra o resultado para o usuário final. Agora, o que eu quero é que você faça um pouquinho diferente. Quando você acessar o Endinex, eu quero que o Endinex acesse essa nossa aplicação Node.js, e essa aplicação Node.js que a gente tem, ela vai inserir o dado no nosso banco de dados MySQL. Porém, a gente vai fazer uma pequena modificação nessa nossa aplicação Node.js, que vai ser a seguinte, quando o usuário final acessar o site, através do Endinex, vai aparecer ali normal, full cycle, mas logo embaixo vai aparecer um nome que foi cadastrado no banco de dados. Basicamente é isso, você vai ter que dar um select ali na tabela que foi criada, para ele mostrar o nome. Como que eu quero que você entregue tudo isso pra gente? Você vai fazer da seguinte forma, você vai criar um repositório git, e nesse repositório git, você vai colocar o fonte, o fonte tanto dessa aplicação Go, com o Dockerfile, obviamente para gerar imagens, e o fonte da aplicação Node.js com o Docker Compose bonitinho que

**[04:39]** você utilizou para fazer. No caso da aplicação Go, eu também quero que você força o push da imagem pro Docker Hub. Pra que? Para que eu possa dar um docker run, o nome da sua imagem, e eu consiga ver o resultado ali da aplicação Go sendo executada, ou seja, aparecendo full cycle rocked. Onde você vai mostrar pra mim que você criou essa imagem? Você vai criar um readme no seu repositório, que você vai passar pra gente, e no repositório você vai colocar ali, imagengo, e você vai passar a imagem, o caminho da imagem, do Docker Hub. Então preste bem atenção, a gente vai deixar o desafio também por escrito, para deixar bem claro ali pra você, mas basicamente é isso. Uma imagem Go, com menos de dois megas, que apareça full cycle rocked, e a outra, a nossa aplicação Node.js com o Nginx na frente, quando acessar, o Nginx vai chamar o Node, vai inserir os dados no banco de dados, e vai retornar para o usuário final, full cycle, com os dados que estão ali no banco de dados. Basicamente é isso, e o que você vai ter que se preocupar, acho que a maior preocupação é essa sacada de deixar a imagem pequena com o Golang, e a outra preocupação é, você vai ter que configurar o seu Nginx para falar com o Node.js. A gente utilizou o Nginx para falar com o PHP FPM, agora você vai ter que dar uma pesquisada por aí na internet, e ver como que faz com que o Nginx consiga chamar o Node. Maravilha? Então é isso, eu estou mega feliz que

**[06:20]** você chegou até aqui, saiba, tudo que eu estou pedindo nesses desafios é um pouquinho a mais do que a gente mostrou, para mostrar que você tem garra, que você tem autonomia, e que você vai conseguir caminhar também sem a gente. Obviamente você vai poder contar com o nosso, todo o nosso suporte. Um grande abraço e até o nosso próximo módulo.

---

← [Opções - Dependência entre containers](../m08-docker-compose/f302-m08-a08-opcoes-dependencia-entre-containers.md) · [Desafio Go](../m09-desafio/f302-m09-a02-desafio-go.md) →
