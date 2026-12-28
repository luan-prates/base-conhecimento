---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Introdução e primeiros passos"
aula: 5
titulo: "Docker e contexto em que foi criado"
duracao: "07:36"
status: transcrita
conteudo_id: 14757
video_id: "77a0a76c-4491-4bab-a5f9-20f4454c5aeb"
temas: []
---

# Docker e contexto em que foi criado

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Introdução e primeiros passos](f402-m02-introducao-e-primeiros-passos.md)

← [Container runtimes e Docker](../m02-introducao-e-primeiros-passos/f402-m02-a04-container-runtimes-e-docker.md) · [Docker Inc](../m02-introducao-e-primeiros-passos/f402-m02-a06-docker-inc.md) →

## Transcrição revisada pela plataforma

A gente já entendeu um pouco sobre container runtimes, e agora vamos falar especificamente sobre o Docker. Para começar, é importante entender a história dessa tecnologia, pois não dá para falar sobre o Docker sem mencionar a Docker Inc. Então, vamos explorar de onde essa história veio.

Tudo começou em 2013, quando uma empresa chamada DotCloud precisava criar uma ferramenta para rodar as aplicações dos seus clientes. A DotCloud era uma *Platform as a Service* (PaaS), basicamente um concorrente do Heroku, comprado pela Salesforce, onde os desenvolvedores não precisavam se preocupar com infraestrutura para subir suas aplicações. A solução era simples: o desenvolvedor fazia o upload da aplicação, e ela começava a rodar.

Para viabilizar isso, a DotCloud criou o Docker em 2013. Quando o Docker Engine, ferramenta para rodar containers, foi disponibilizado no mercado, houve uma grande repercussão. Empresas do mundo todo começaram a se interessar pela tecnologia, que rapidamente se tornou popular. Esse sucesso levou a DotCloud a pivotar suas operações, abandonando o modelo de PaaS e renomeando-se para Docker Inc.

É interessante notar que o Docker surgiu para resolver uma necessidade específica da DotCloud, mas acabou se tornando uma ferramenta open source de grande relevância. Hoje, com mais de 10 anos, o Docker é uma solução madura que já cumpriu o propósito inicial para o qual foi criado.

Um ponto importante a ser destacado é a diferença entre o Docker Community Edition e o Docker Desktop. O Docker Community Edition, também conhecido como Docker Engine, é open source e permite rodar containers sem custos, enquanto o Docker Desktop é um produto da Docker Inc., voltado para o desenvolvimento. Ela não é uma ferramenta open source, sendo projetada para ajudar no processo de desenvolvimento, mas não para atividades de DevOps. É, inclusive, uma das formas pelas quais a Docker Inc. gera receita.

O Docker, para funcionar, aproveita recursos do próprio Linux. Isso é interessante pois é como mencionei anteriormente você aproveita os recursos do sistema operacional para conseguir fazer executar containers. Além disso, a Docker Inc. desmembrou alguns de seus componentes, como o RunC e o ContainerD, e os doou para a Open Container Initiative (OCI). Esses componentes são runtimes de baixo nível usados no gerenciamento de containers. O Docker, por outro lado, é considerado um runtime de mais alto nível, projetado para ser fácil de usar, agregando diversas funcionalidades em uma única ferramenta.

Antes do Docker, soluções como o LXC já existiam, mas eram complexas e menos eficientes. A grande ideia da DotCloud foi criar uma solução de alto nível que qualquer pessoa pudesse usar com facilidade. O Docker consolidou-se como uma ferramenta completa, capaz de gerenciar containers, trabalhar com redes, volumes e criar *builds* de imagens reutilizáveis. Então, o Docker é uma ferramenta 360 graus que gerencia o container.

O Docker opera no formato client-server. Quando você usa o comando docker no terminal, está interagindo com a interface de linha de comando (*command-line interface*), que funciona como um cliente. Cada comando é enviado para um servidor, o *docker-d*, que é o daemon responsável por gerenciar todo o ecossistema de containers. Esse daemon centraliza o gerenciamento, mas também representa um ponto único de falha (SPOF - Single Point of Failure). Se o *docker-d* cair, todos os containers gerenciados por ele também caem. Outras soluções, como o Podman, evitam esse tipo de problema, já que cada container funciona como um processo isolado.

Outro aspecto relevante é que o Docker, por padrão, requer permissões de superusuário (root) para ser executado. Essa característica pode ser explorada por vulnerabilidades e representa um risco potencial. Contudo, o Docker também pode ser configurado para funcionar em modo rootless, onde utiliza apenas o usuário local, eliminando a dependência de privilégios elevados.

No próximo vídeo, exploraremos a Docker Inc. em mais detalhes. Entender a diferença entre o Docker enquanto tecnologia e a Docker Inc. como empresa é fundamental para compreender o impacto dessa ferramenta.

## Transcrição

**[00:00]** Bom, pessoal, a gente entendeu um pouco sobre container runtimes, né? E a ideia aqui é a gente falar especificamente sobre o Docker. Então, o que vai acontecer? Vamos entender um pouco essa história. Como eu disse, assim, não dá para falar sobre o Docker sem falar sobre a Docker Inc. E por isso que a gente tem que entender de onde que essa história veio, tá? Então, o negócio é o seguinte. Tudo começou em 2013, quando uma empresa chamada DotCloud, ela precisava criar uma ferramenta para rodar as aplicações dos clientes dela. Como assim? A DotCloud, ela era uma platform as a service, basicamente um concorrente do Heroku, né, que foi comprado aí pela Salesforce, onde você não tem que se preocupar com nada pra subir suas aplicações. Basicamente, você tem a sua aplicação, você faz upload e daí essa aplicação tá rodando. E pra fazer isso, né, eles criaram um cara chamado de Docker, em 2013.

**[00:58]** Quando eles colocaram isso no mercado, né, e disponibilizaram, né, o Docker Engine, né, que é essa ferramenta que roda esses containers, o mercado entrou em êxtase e todas as empresas começaram a entrar em contato com a DotCloud, entendendo melhor sobre o projeto e rapidamente essa pegada ficou realmente muito popular. E conforme teve essa popularização muito grande, a DotCloud acabou pivotando as operações. Então ela foi deixando ao longo do tempo essa plataforma de PaaS, de Platform as a Service, e ela renomeou, ela foi renomeada para Docker Inc. Então olha só que interessante. Quando a gente está falando em Docker, a gente está falando de uma empresa que precisava resolver um problema, disponibilizou isso open source.

**[01:45]** Hoje o Docker em si, ele já tem mais de 10 anos de idade, é uma ferramenta extremamente madura, mas o interessante é que ela surgiu com um propósito que ele já cumpre hoje, mas com uma necessidade específica de uma empresa. E aí acabou ficando tão famoso que essa empresa acabou mudando o nome pra Docker Inc. Tá? Agora, um ponto importante que eu quero que você fique ligado aqui, é que o Docker Community Edition, ele é diferente do Docker Desktop. Ou, o Docker Engine é diferente do Docker Desktop. Então, o ponto principal, Docker Community Edition e Docker Engine são exatamente as mesmas coisas. Tá? Então, quando alguém falar de Docker Engine pra você, você sabe que ele está falando do Community Edition e vice-versa, e você vai perceber que somente com o Docker Engine ou o Docker Community Edition, você já consegue rodar seus containers de uma forma totalmente open source, sem a necessidade de nenhuma empresa por trás ali a garantir e você não precisa pagar nada.

**[02:44]** Agora, o Docker Desktop é uma ferramenta criada pela Docker Inc, a gente vai falar sobre ele mais aqui pra frente, mas é uma ferramenta que faz com que a Docker Inc ganhe dinheiro. E ela é totalmente focada em quê? No desenvolvimento. Não é uma ferramenta focada pra quem vai trabalhar com DevOps ou qualquer coisa desse tipo. É uma ferramenta focada para quem vai trabalhar com DevOps ou qualquer coisa desse tipo. É uma ferramenta para ajudar no processo de desenvolvimento. Entenda que não é uma ferramenta open source, é um produto realmente que a Docker Inc. possui. Agora, o Docker, para ele funcionar, ele utiliza os próprios recursos do Linux. Então, isso aí é bem interessante, porque é aquilo que eu falei. Você aproveita os recursos do sistema operacional pra que você consiga fazer a execução do container, mas além desses recursos, ele tem diversos componentes, que ao longo do tempo, alguns desses componentes ele foi desmembrando e fez até doações ali pra o CI, Open Container Initiative, como o RunC, ali, ContainerD e tudo mais, que são containers runtime de mais baixo nível para que você faça o gerenciamento dos containers.

**[03:51]** Então, entenda que o Docker é um container runtime, mas ele é um container runtime de mais alto nível. A grande sacada que a empresa, a DotCloud na época, teve é eu vou aproveitar tudo que tem em volta já criado em um mundo de containers, recursos do Linux e tudo mais, eu vou criar uma ferramenta alto nível que qualquer um consiga utilizar de uma forma fácil, porque até então se você olhar, por exemplo, um LXC da vida, é complexo de você configurar, não tem a mesma velocidade, não tem as mesmas ferramentas, então o Docker, ele virou um grande empacotador de soluções pra que um container consiga ser executado, gerenciado, buildado, com comunicação de rede, com gerenciamento de volumes e tudo mais, tá? Então, o Docker, ele é uma ferramenta 360 graus que gerencia o container, trabalha com rede, trabalha com disco e cria build de imagens que vão poder ser reutilizadas para a execução de outros containers, tá?

**[04:46]** Ele trabalha no formato de client-server, ou seja, ele tem um command-line interface. Toda vez que você digitar docker no seu computador, isso aí é um command-line interface, é um client. E todo comando que você executa, ele vai chamar um server. E esse server é um processo chamado de docker-d que fica rodando, tá? Então, toda hora que você digita Docker Create, alguma coisa, Docker Run, Docker Exec, ele está fazendo uma requisição para um daemon principal, e esse daemon faz o gerenciamento de todo o ecossistema de containers, tá? Então, esse daemon faz o gerenciamento de containers, o client faz as chamadas pra esse daemon e o daemon, ele é, no final das contas também um ponto único de falha que pode ser considerado uma desvantagem também por quê? Se esse docker de cair, os nossos containers eles caem junto. Então, apesar de um container, em tese, é um processo isolado, esse processo depende de um processo principal. Então, o maior risco é você ter esse ponto único de falha, o SPOF, que é chamado, Single Point of Failure, para que aquela dependência principal afete todos os outros containers. Você percebe que existem alguns outros containers runtime, como um podman da vida, que isso não acontece.

**[06:04]** Cada container é um processo totalmente isolado, então se um caiu, o outro não cai. Um pouco diferente do Docker D, tá? Mas é importante você entender essa arquitetura de client-server. Tem um ponto também, é que o Docker consegue rodar como root, ou seja, para que o Docker D seja executado, por padrão, você precisa ter super usuário, ou seja, eu vou instalar o docker, eu preciso de permissão de root, isso significa que se o dockerd, por exemplo, for hackeado, ele pode refletir esse exploit, essa vulnerabilidade para dentro do sistema operacional como um todo, tá? E essa é uma coisa que todo mundo fica batendo na tecla, que o Docker é root, então é menos seguro, mas poucas pessoas sabem que ele consegue trabalhar de forma rootless, ou seja, você faz uma configuração e ele roda com o usuário local da sua máquina sem depender de um usuário root, tá?

**[07:04]** Mas por padrão, ele é root. Então, toda vez que alguém falar para você, não, Docker não é legal por conta de rootless, né? Provavelmente essa pessoa não sabe também que Docker é rootless, tá? Então, isso aí é um ponto importante, tá? No próximo vídeo, a gente vai falar sobre a Docker Inc. Normalmente, novamente, não dá para falar sobre o Docker sem a Docker Inc, então, sem dúvidas, ela merece um vídeo especial aqui pra você entender o que é ela, pra que você, inclusive, faça essa comparação e entenda até onde vai o Docker e até onde vai a Docker Inc. Então, vamos nessa.

---

← [Container runtimes e Docker](../m02-introducao-e-primeiros-passos/f402-m02-a04-container-runtimes-e-docker.md) · [Docker Inc](../m02-introducao-e-primeiros-passos/f402-m02-a06-docker-inc.md) →
