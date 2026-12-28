---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Manipulando containers"
aula: 1
titulo: "Linha de comando, seu primeiro passo"
duracao: "04:31"
status: transcrita
conteudo_id: 14596
video_id: "5b3d51b9-a1c8-46c6-ae94-f4330c04e321"
temas: []
---

# Linha de comando, seu primeiro passo

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Manipulando containers](f402-m03-manipulando-containers.md)

← [Resumo do capitulo](../m02-introducao-e-primeiros-passos/f402-m02-a13-resumo-do-capitulo.md) · [Executando nosso primeiro container com hello world](../m03-manipulando-containers/f402-m03-a02-executando-nosso-primeiro-container-com-hello.md) →

## Transcrição revisada pela plataforma

Chegou a hora de começarmos a trabalhar com Docker via linha de comando. O meu objetivo principal, especialmente neste curso, é fazer com que você se sinta cada vez mais confortável para trabalhar com Docker, já que ele será a base de todo o seu processo de desenvolvimento de software. Independentemente da linguagem de programação que você utilize, é muito importante dominar o Docker na linha de comando para que isso se torne algo natural para você.

Temos alguns passos aqui. O primeiro é você se sentir confortável usando a linha de comando. Em seguida, vou mostrar como trabalhar com o Docker Compose, que será a ferramenta principal no seu dia a dia. Isso porque suas aplicações geralmente dependem de banco de dados, microsserviços e outros softwares e aplicações que precisam funcionar em conjunto para que sua aplicação rode. Para isso, usamos o Docker Compose.

No entanto, quando você domina o Docker na linha de comando, o uso de ferramentas como o Docker Desktop, que também veremos neste curso, se torna mais simples. É fundamental entender como as coisas funcionam "por baixo dos panos". Quando você digita docker no terminal, você vai observar que existe uma infinidade de comandos.

O *client* do Docker é muito interessante por um motivo específico: ele é um *container runtime* de alto nível, com muitos recursos. Existem comandos não apenas para executar e parar containers, mas também para inspecionar imagens, verificar vulnerabilidades de segurança, fazer upload e download de imagens, verificar status, logs, versão, e até trabalhar com S-BOM.

Essa riqueza de funcionalidades diferencia o Docker de outros *container runtimes* de baixo nível, como o containerd, que não oferece esses recursos. No final das contas, o Docker reúne uma enorme quantidade de funcionalidades para aumentar sua produtividade no ambiente de trabalho, especialmente com o Docker Desktop, uma ferramenta fantástica que simplifica o dia a dia, evitando a necessidade de comandos muito extensos.

É importante lembrar que o Docker Desktop, por trás dos panos, executa os mesmos comandos que utilizamos na linha de comando. Por isso, é essencial adquirir esse conforto, assim como acontece com o Git: saber *comitar*, verificar logs e fazer *stashing*. Esse é o tipo de familiaridade que eu quero que você desenvolva durante o curso.

Obviamente, não veremos todos os comandos disponíveis, mas abordaremos os mais importantes para que você possa trabalhar de forma fluente no dia a dia. Vamos nessa jornada juntos, aprender muitas técnicas úteis e garantir que você não apenas domine o básico, mas também adquira uma "malícia" para lidar com o Docker no dia a dia.

No próximo vídeo, já começaremos a rodar nossos containers e fazer algumas brincadeiras para entender como tudo isso funciona.

## Transcrição

**[00:00]** Bom, pessoal, o negócio é o seguinte, tá? Agora chegou a hora de a gente começar a trabalhar com Docker via linha de comando. O meu ponto principal, principalmente aqui nesse curso, é deixar você cada dia mais confortável aí para trabalhar com Docker, porque isso vai ser a base de todo o seu processo de desenvolvimento de software, não importa qual linguagem de programação você esteja utilizando, tá? É muito importante que o Docker na linha de comando seja algo que você domine, que vire algo natural aí pra você. Então, nós temos alguns passos aqui. A primeira coisa é você conseguir se sentir confortável na linha de comando. Segundo ponto, eu vou mostrar para você também como que você trabalha com o Docker Compose.

**[00:49]** Esse cara vai ser o principal cara que você vai trabalhar no dia a dia, tá? Principalmente porque as suas aplicações, elas vão trabalhar ali com banco de dados, microserviços e milhares de outros softwares e aplicações que você precisa utilizar em conjunto pra você fazer sua aplicação rodar. E pra isso a gente trabalha com o Docker Compose. Mas aqui é aquele negócio. Quando você domina a linha de comando com o Docker, trabalhar com todas essas ferramentas, inclusive o Docker Desktop, que a gente vai ver também nesse curso, vai ficando mais simples, mas é importante que você entenda como as coisas funcionam por baixo dos panos. Quando a gente digita Docker no terminal, você vai perceber que nós temos aqui uma infinidade de comandos, tá?

**[01:37]** Então, o que que acontece? Esse client do Docker, ele é muito interessante por um motivo muito específico, tá? Que é o seguinte, o Docker é um container runtime, mas ele é de alto nível. Então, esse client dele tem muito recurso. Recursos que eu mesmo nunca utilizei. Então, olha só que interessante. Quando você digita Docker, você não tem apenas comandos para você executar, parar containers e etc. Você tem comandos que a gente consegue inspecionar uma imagem, a gente consegue verificar vulnerabilidade de segurança, a gente consegue fazer upload das nossas imagens, a gente consegue baixar, a gente consegue verificar os status, os logs, a versão.

**[02:26]** Tem muita coisa interessante aqui, ó. Parte de S-BOM. Então, gente, é assim, galera. Tem muita coisa que se você pegar, por exemplo, containers runtime, por exemplo, de mais baixo nível, como um container de da vida, você não vai achar esses recursos. E é tudo isso que no final das contas, o Docker traz de diferença pra gente. Ele é uma ferramenta que ele empacota um trilhão de recursos pra que você consiga ser mais produtivo no seu ambiente, no dia a dia. Principalmente se você estiver trabalhando aí com o Docker Desktop, que também é uma ferramenta fantástica, que vai tornar o seu dia a dia mais fácil, ao invés de você ficar digitando, por exemplo, comandos muito grandes. Mas é importante que você entenda que no final do dia o Docker Desktop ele está digitando por baixo dos panos os comandos que a gente trabalha aí, tá?

**[03:19]** Então é muito, mas muito importante esse conforto que você tenha no dia a dia, mais ou menos como você deveria ter com o Git, né? Comitar, verificar logs, fazer a parte de stashing. Então, esse tipo de coisa é o que eu quero que você, nesse curso, se sinta mais familiarizado. E, óbvio, tem bastante manhas aí que a gente vai ver. Obviamente que a gente não vai ver todos esses comandos, mas você vai ver todos os comandos que você precisa para trabalhar de uma forma bem fluente no dia a dia, tá? Então, vamos para essa jornada, porque tem bastante coisa para a gente ver, bastante manha para você pegar, e essa é a ideia, é que você não saia daqui apenas dando o comando básico mas que você saia com um pouco mais de malícia para te ajudar no dia a dia com um dia a dia e acontecer fechou então vamos lá nosso próximo vídeo a gente vai começar já rodando os nossos containers fazendo algumas brincadeiras aqui pra você entender como é que funciona toda essa ideia.

**[04:29]** Vamos nessa, galera!

---

← [Resumo do capitulo](../m02-introducao-e-primeiros-passos/f402-m02-a13-resumo-do-capitulo.md) · [Executando nosso primeiro container com hello world](../m03-manipulando-containers/f402-m03-a02-executando-nosso-primeiro-container-com-hello.md) →
