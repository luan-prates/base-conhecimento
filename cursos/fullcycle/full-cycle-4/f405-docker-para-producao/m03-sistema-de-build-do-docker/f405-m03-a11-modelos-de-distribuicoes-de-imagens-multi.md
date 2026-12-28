---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Sistema de build do Docker"
aula: 11
titulo: "Modelos de distribuições de imagens multi-plataforma"
duracao: "08:50"
status: transcrita
conteudo_id: 16426
video_id: "cb250394-7d50-4f1b-9657-b719e481a006"
temas: []
---

# Modelos de distribuições de imagens multi-plataforma

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Sistema de build do Docker](f405-m03-sistema-de-build-do-docker.md)

← [Criando manifesto multi-plataforma personalizados](../m03-sistema-de-build-do-docker/f405-m03-a10-criando-manifesto-multi-plataforma-personalizados.md) · [Introdução aos recurso do Buildkit](../m04-recursos-do-buildkit/f405-m04-a01-introducao-aos-recurso-do-buildkit.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre distribuição de imagens multiplataforma. Nós já entendemos agora como fazer a criação de imagens multiplataforma, multiOS, criando manifestos personalizados. Tudo isso já nos dá suporte para poder organizar e gerenciar as nossas imagens em produção. Nessa aula eu estou trazendo três modelos que podem ser utilizados para você poder fazer essa gestão do seu repositório e também das suas tags. Na verdade, isso aqui não é uma recomendação de como que você vai fazer, mas na verdade a gente vai ver três modelos que podem ser utilizados e você vai fazer a sua escolha conforme for conveniente para o seu projeto, para a sua empresa. Esses três modelos, eles não são usados de forma exclusiva. Nós podemos, na verdade, usar os três ao mesmo tempo nos nossos repositórios de imagem e fica ao seu cargo. Quanto mais...

**[00:58]** Se você misturar esses três modelos, você está dando uma flexibilidade grande para as pessoas poderem usar as suas imagens Mas, obviamente, isso dá um pouco mais de trabalho, um pouco mais de custo para você poder montar. Tudo depende se a sua imagem é pública, o tamanho da sua empresa, o tipo do seu projeto, enfim, tudo isso precisa ser considerado. Então, eu queria falar sobre esses três modelos. O primeiro que pode ser conveniente que a gente separe repositórios por sistema operacional. E aqui vem o ponto que, às vezes, você está criando a sua imagem e não tem múltiplos sistemas operacionais, tem apenas a imagem voltada para Windows ou para Linux. Então, não tem um repositório por sistema operacional, mas nós poderíamos ter um aplicativo que tenha ali o prefixo da sua empresa ou algo assim, aí teria um app Windows ou um app Linux, ou talvez um nome diferente, que não tivesse exatamente o nome do OS no final.

**[02:05]** Enfim, aí nós poderíamos ter as tags depois com letras 1.0, 2.0 para cada um deles. E uma opção de variação, porque às vezes eu quero liberar para o Windows 1.0 que é baseado no Windows Server 2019. Ou Linux, que tem multidistribuições, que é 1.0, Alpine e 3.11. Enfim, a vantagem de usar algo desse tipo aqui é que você tem uma separação totalmente distinta, deixando claro para as pessoas que eu tenho aqui. Se você quer já verificar o Windows, pode ir para cá. Tem essas versões, essa organização. Linux também, da mesma forma. Mas nós podemos ter também um repositório tagueado por OS. Então, eu teria apenas um nome, depois as tags. Aí, eu poderia ter um latest Windows ou algo desse tipo, 1.0 Windows, latest Linux, 1.0 Linux. Aí, se eu tivesse uma variante 2.0 Windows 7 2019.

**[03:13]** 1.0 ao pair em 3.11, parecido com aqui em cima. Essa forma, essa segunda forma aqui, ela tem sido bastante utilizada. Nós podemos pegar o próprio caso que nós montamos na aula anterior, ou o Eclipse Temorim. Normalmente essas imagens que tem linguagem de programação tem se organizado dessa forma. Nós temos aqui um nanoserver, por exemplo, que é voltado para o Windows, então tem esse tagamento, mas aqui é um misto, porque tem versões que ele vai jogar em multiplataforma Eu poderia pegar essas multiplataformas e fazer o taggeamento. Está trabalhando de várias formas para poder deixar cada vez mais fácil o acesso a essas imagens. A questão é justamente o que eu venho falando, que quanto mais variação, mais linhas e mais builds e mais pushes terão que ser feitos para os registros, além também de aumentar a questão do custo.

**[04:30]** Essa forma até que a gente falou anteriormente, de ter um separado por sistema operacional, nós podemos pegar o próprio caso da Microsoft, digitando aqui em cima SQL Server, acho que é assim. MS SQL. Nós temos um repositório de SQL Server. E tá vendo aqui o Ubuntu? Eu acredito que aqui não tenha para Windows, esse repositório aqui é voltado apenas para Linux. Estava escrito Ubuntu aqui em cima. Mas antes a Microsoft distribuía um SQL Server para Windows e já tinha esse aqui para Linux. Ela fazia essa separação total dos repositórios, até que distribuir o SQL Server em um Windows Container não estava legal, não tinha suporte a algumas coisas, a Microsoft decidiu abandonar o projeto, até para poder baixar essas versões de Windows Container com SQL Server. Mas às vezes nós podemos ter essa separação também, poderia ter um Eclipse, Temorim, Windows, Tudo isso faz com que você tenha mais manutenção. Quanto mais separação, mais trabalho para poder manter. E o último caso é justamente o mix que nós vimos na última aula. Nós podemos ter o app e as tags com as suas variações específicas, até apontando aqui para o 1.0 Linux, como nós criamos na última aula, ou 1.0 Windows, mas o multiplataforma ali tudo

**[06:20]** configurado com seus manifestos. Então, tenho o latest com todas as plataformas, mas aí tem o 1.0. Tenho as versões e tenho as tags específicas para cada ambiente. Se tiver essa variação, Windows 2019, enfim. Então, esses três modelos aqui fazem com que nós tenhamos atendimento às necessidades. E às vezes você tem uma... uma separação muito distinta não tem sincronização muito entre as versões do aplicativo aí você poderia separar os repositórios até mesmo para poder isolar seria o caso aqui mais isolado mas às vezes você quer fazer a mistura de todos eles enfim vai conforme o seu gosto mas de forma geral fazer um mix das tags e plataforma como nós já aprendemos aqui é o modo hoje mais atual para que você forneça Isso aqui, na verdade, acaba facilitando, de certa forma, porque você tem uma versão que ela tá multi-plataforma e multi-OS, mas também você tá tagueando para cada distribuição de sistema operacional, tá? Então, o que eu quero... não é recomendação, porque não tem como recomendar. Porque se eu fosse recomendar, às vezes, para um caso simples, o tagueado por os ou somente o taggeamento já resolve o problema que é o que a maioria dos sistemas vão acabar utilizando né, se eu digitar aqui por exemplo node pegando aqui imagens do node.js

**[08:13]** Será que tem alguma coisa de Windows aqui? Nem tenho algo de Windows. Acho que as imagens são 100% de Linux. Então, você vai apenas usando o próprio taggeamento, como a gente acaba utilizando com os nossos repositórios de código, que nós vamos criando as tags ali com as versões. E não tem muito o que fazer, é bem simples, você vai usar, na verdade é uma técnica de como que você vai usar esse tagamento, são semantic versions ou outras abordagens, mas isso aqui também é importante de entender depois que nós vimos todo esse processo aí de montagem das imagens e entendimento dos manifestos.

---

← [Criando manifesto multi-plataforma personalizados](../m03-sistema-de-build-do-docker/f405-m03-a10-criando-manifesto-multi-plataforma-personalizados.md) · [Introdução aos recurso do Buildkit](../m04-recursos-do-buildkit/f405-m04-a01-introducao-aos-recurso-do-buildkit.md) →
