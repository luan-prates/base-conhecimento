---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Integração com outras IDE"
aula: 2
titulo: "Dev container em IDE da JetBrains"
duracao: "08:37"
status: transcrita
conteudo_id: 14725
video_id: "0aa72034-f330-4c85-9cd3-6103f365c3c5"
temas: []
---

# Dev container em IDE da JetBrains

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Integração com outras IDE](f403-m07-integracao-com-outras-ide.md)

← [Integracao básica com Docker](../m07-integracao-com-outras-ide/f403-m07-a01-integracao-basica-com-docker.md) · [Integração com Visual Studio](../m07-integracao-com-outras-ide/f403-m07-a03-integracao-com-visual-studio.md) →

## Transcrição

**[00:00]** E aí, beleza? Continuamos a passar aqui o nosso curso de Docker para desenvolvimento. Agora nós vamos ver que é possível também usar o DevContainer nas ideias da JetBrains. Não é algo somente da Microsoft. Como foi criado uma especificação e uma especificação aberta, então outras ideias também podem ter esse suporte. Talvez quando você estiver vendo esse vídeo, além de outras ideias da... Na verdade, todas as ideias da JetBrains têm suporte, mas além das ideias da JetBrains, outras ideias também têm o suporte, tá? E têm, existem. Vamos ver como que isso funciona. E até eu quero fazer aqui um comentário, porque às vezes você não sabe. porque às vezes você não sabe esse suporte a DevContain, suporte também ao WSL, suporte remoto demorou pra surgir nas ideias de JetBrains, mas eles viram lá que tinha que adicionar isso e antes até no caso de WSL tinha o lado de você às vezes instalar a IDE no Linux e abrir lá de dentro com o WSLG para poder ter mais performance.

**[01:07]** Agora, esses modos aqui resolveram esses problemas. Claro que eles são mais novos, mas eles dão uma outra dinâmica para a IDE. Já estava em tempo para que isso fosse publicado. Então, para que você abra um DevContainer aqui, primeiro vamos ver como seria a configuração de um novo. Eu posso aqui fazer as actions, isso aqui funciona para qualquer IDE, aí você coloca o local da pasta e pode usar um template, se você quiser, está bem parecido com o que a gente tem ali no VS Code. Mas no nosso caso, a gente vai clicar com o botão direito, você pode clicar em qualquer lugar aqui do código, tá? O problema é que tá aparecendo muita coisa pra baixo, mas vai aparecer assim uma opção, eu vou ler aqui e vocês vão fazer aí na máquina de vocês.

**[01:59]** Dev containers, e aí tem create dev container and mount sources. Aí ele vai listar um monte de ideias. Eu quero manter o próprio WebStorm, que é a ideia que eu estou utilizando, obviamente. Então, ele vai fazer aqui, inclusive acho que eu tinha container rodando, mas vamos ver o que vai rolar. Acho que ele já tinha parado ali. Pronto. Ele vai fazer o mesmo processo do VS Code. Ele vai rodar tudo isso aqui. Quando ele rodar, ele vai fazer o reload para poder abrir. Inclusive... Ah, tem um detalhe que está acontecendo. Tem um bug com as fixtures do devcontainer aqui, então eu vou comentar essas fixtures aqui.

**[02:52]** No momento elas não estão funcionando corretamente, então a gente vai lá de novo. Olá, create dev in my outsources. Aí deixa ele fazer aqui o processo novamente Ele tá dando Ah, porque eu já tenho Vou pegar aqui o Docker Compose, fechar tudo aqui Porque ele tá tentando criar o container de novo Sendo que Vou fechar esse aqui também Esse aqui é um container Que eu acho que ele criou a vulso aqui pronto, então voltando pra lá, vamos lá de novo a mesma história, dev container, create dev container mount sources webstore a mesma história, devcontainer, create devcontainer-mounted-sources, webstore.

**[03:55]** Na verdade, é até mais simples de ver os erros, né? Você já vê os erros ali logo de cara. Então, ele agora vai fazer todo aquele procedimento lá, instala algumas coisas dentro do container. Então a gente acaba tendo também essa mesma arquitetura de cliente e servidor. Ele está fazendo o download do IDE backend lá no Remote Host. Tem que fazer o download aqui, tá vendo? Na verdade é o download até de 1GB que ele precisa colocar lá dentro. Então é o que a gente está falando lá desde o começo do curso. Em desenvolvimento a gente não se importa muito com o tamanho do container. Claro que a gente não quer que seja um container imenso, mas se você quer um ambiente bem legal para poder desenvolver, isso vai gastar mais recursos da sua máquina, vai gastar mais CPU, vai gastar mais memória, vai gastar mais disco.

**[04:53]** Ele está terminando aqui o procedimento, ele vai resetar daqui a pouco, ele abre aqui um novo, uma nova instância, e aí focado, ele só vai estar focado ali no com docker compose próprio, fazendo aí o unzip pacotinho meio grande né, esse que ele acabou de baixar aí, até perdi aqui de tantos logs que tenho. Vou deixar para vocês vejam o que vai acontecer. Ele está ali com 70%. Mas ele já está próximo de abrir. Pronto, está extraindo o arquivo.

**[05:45]** Estou de bola. Agora eu posso conectar aqui. Então... Beleza. Está lançando, ele está relançando aqui. E... Ele está relançando aqui. Só que, peraí. Ele abriu, na verdade, o WSL do meu... Ele abriu, na verdade, o WebStorming do meu WSL Deixa eu ver se tem como eu colocar um trial aqui Vou colocar um trial por enquanto, pra não colocar licença nem nada Beleza, deixa eu fazer aqui um fechar Isso aqui é porque justamente eu tenho o WSLG ali que Coloca a interface gráfica, né?

**[06:48]** Mas olha só o que eu tenho. Eu tenho o meu projeto que ele abriu ali na pastinha app, né? Então pegando o barra node barra app, que tá na barra home. E aí eu consigo desenvolver já dentro do container, tá? resolver já dentro do container. Eu posso justamente pedir para ele conectar a partir dessa interface aqui para ele poder abrir, mas eu já tenho todo o meu ambiente. Em questão das fixtures a gente consegue fazer a instalação de outras, eu não vou focar muito nisso, depois a gente pode até adicionar algum material de texto se for necessário. Mas essas features aqui, na verdade as features, padrões aqui, estão com algum problema, mas isso eu já vi que tem um bug registrado lá nas issues aí da JetBrains, eles estão para poder resolver. Não sei se é o download ou alguma coisa assim, mas isso aqui é fantástico, né?

**[07:47]** Você abre o modo local host aqui e você está conectado da mesma forma. Então, a tendência é que cada vez mais essas IDEs deem esse suporte aqui para que você esqueça que você está na sua máquina e também dê o desenvolvimento remoto, porque a JetBrains também está investindo muito em você não utilizar somente a IDE na sua máquina, para você poder utilizar de forma remota também, tipo ali o Codespaces, enfim. Então, aqui fica a referência de integração com o DevContainer, para você poder saber que já existe. Isso aqui fecha a maioria do grande cerco das ideias e na próxima aula a gente vai finalizar aqui com a questão do Visual Studio que não é o Code, o Visual Studio da Microsoft. Então pessoal, é isso aí e até a próxima.

---

← [Integracao básica com Docker](../m07-integracao-com-outras-ide/f403-m07-a01-integracao-basica-com-docker.md) · [Integração com Visual Studio](../m07-integracao-com-outras-ide/f403-m07-a03-integracao-com-visual-studio.md) →
