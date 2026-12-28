---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Network"
aula: 1
titulo: "Introdução a Network"
duracao: "03:48"
status: transcrita
conteudo_id: 14638
video_id: "3158f510-06c3-4961-99f7-ff994dc7447a"
temas: []
---

# Introdução a Network

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Network](f402-m08-network.md)

← [Resumo do capítulo](../m07-builds-avancados-com-buildx/f402-m07-a07-resumo-do-capitulo.md) · [Rede bridge na prática](../m08-network/f402-m08-a02-rede-bridge-na-pratica.md) →

## Transcrição revisada pela plataforma

Agora chegou a hora de a gente falar sobre um recurso muito importante e que nós usamos todos os dias quando a gente trabalha com o Docker. Esse recurso são os recursos de rede, network.

Uma observação que eu queria trazer aqui para vocês, antes de a gente falar especificamente sobre rede ou qualquer outra coisa daqui para frente sobre o Docker, é que tudo que você está aprendendo, na realidade, a gente está ensinando você a trabalhar com o Docker Command Line Interface, principalmente para você entender os principais conceitos. No dia a dia, na maioria das vezes, você vai usar o Docker Compose – a gente vai falar desse tópico mais tarde. Logo, grande parte desses comandos que a gente usa no dia a dia, que eu acabei de te mostrar, você não vai trabalhar o tempo todo com ele. Deu para perceber que é digitar muito para subir um container ou coisas desse tipo. Essa é uma observação, e ela é válida também para a parte de rede. Por outro lado, você tem que saber que essas coisas existem e como elas funcionam. Por isso que a gente está trazendo esse tipo de coisa aqui para vocês.

Seguinte: os nossos containers funcionam, a gente aprendeu a subir, a gente aprendeu a criar imagens personalizadas e tudo mais. Mas, por outro lado, nós precisamos também fazer com que um container se comunique com o outro. Por exemplo, eu tenho a minha aplicação e tenho um banco de dados. Para que a minha aplicação fale com o meu banco de dados – e eles são containers diferentes – eles precisam fazer uma comunicação, e essa comunicação é feita através de rede.

O grande ponto é que o Docker usa namespaces, aquele isolamento todo, e nós precisamos ter um isolamento de rede para que a rede do Docker dos nossos containers não afete a rede do nosso host, da nossa máquina. E é por conta disso que a gente tem esses tipos de recursos.

Agora, um ponto importante que eu quero trazer aqui é que existem diversos tipos de rede. Vamos dizer assim, drives de rede – são tipos de rede mesmo que, de acordo com o tipo que você utiliza, você pode tirar mais proveito e ter alguns casos de uso. Outro ponto importante é que, dentro de uma aplicação, você pode criar diversos tipos de rede, inclusive para garantir mais segurança. Às vezes, você quer que um container acesse um banco de dados da aplicação 1, mas não quer que a aplicação 2 acesse aquele banco de dados. Então, eles têm que também poder trabalhar em redes isoladas. Da mesma forma, se você quiser ir mais a fundo, pode até fazer configurações de subnet para limitar ou evitar qualquer tipo de conflito com endereços IP. Assim, é um recurso muito importante e muito interessante. De forma geral, ele é bem fácil de ser utilizado no dia a dia, mas o importante é você conseguir ter aquela noção, aquela ideia de que, se você está na mesma rede, você consegue ver o container que está na rede; se você está fora, você não consegue enxergar. E também, você pode estar em mais de uma rede dentro de um container.

Durante esse capítulo, a gente vai falar sobre rede, os tipos de rede que a gente tem; nós vamos criar uma aplicação, vamos fazer a configuração de um outro container, fazer eles se comunicarem e ter essa experiência cada vez maior com o Docker. Então, vamos nessa para a gente falar sobre network no Docker.

## Transcrição

**[00:00]** Bom pessoal, agora chegou a hora de a gente falar sobre um recurso muito importante e que nós usamos todos os dias quando a gente trabalha com o Docker, tá? E esse recurso são os recursos de rede, network, tá? Agora, uma observação que eu queria trazer aqui pra vocês antes de a gente falar especificamente sobre rede ou qualquer outra coisa daqui pra frente sobre o Docker, tá? Tudo que você tá aprendendo, na realidade, a gente tá ensinando você trabalhar com o Docker Command Line Interface, principalmente pra você entender os principais conceitos, tá? Dia a dia, na maioria das vezes, você vai usar o Docker Compose, a gente vai falar desse cara mais tarde. Logo, grande parte desses comandos que a gente usa no dia a dia, né?

**[00:46]** Que eu acabei de te mostrar. Você não vai trabalhar o tempo todo com ele. Deu pra perceber que é digitar muito, né? Pra subir um container ou coisas desse tipo, tá? Então, essa é uma observação. E ela é válida também pra parte de rede. Por outro lado, você tem que saber que essas coisas existem e como elas funcionam. Por isso que a gente está trazendo esse tipo de coisa aqui para vocês. Bom, é o seguinte, pessoal. Os nossos containers funcionam, a gente aprendeu a subir, a gente aprendeu a criar imagens personalizadas e tudo mais. Por outro lado, nós precisamos também fazer com que um container se comunique com o outro. Por exemplo, eu tenho a minha aplicação e tenho um banco de dados. Para que a minha aplicação fale com o meu banco de dados, e eles são containers diferentes, eles precisam fazer uma comunicação.

**[01:36]** E essa comunicação é feita através de rede. O grande ponto é que o Docker usa namespaces, aquele isolamento todo, e nós precisamos ter um isolamento de rede para que a rede do Docker dos nossos containers, elas não afetem a rede do nosso rosto, da nossa máquina, tá? E é por conta disso que a gente tem esses tipos de recursos, tá? Agora, um ponto importante que eu quero trazer aqui é que existem diversos tipos de recursos, tá? Agora, um ponto importante que eu quero trazer aqui é que existem diversos tipos de rede, né? Vamos dizer assim, drives de rede, né? São tipos de rede mesmo que, de acordo com o tipo que você utiliza, você pode, como que eu posso dizer, tirar mais proveito e ter alguns casos de uso aí, tá?

**[02:24]** Um outro ponto importante é que, dentro de uma aplicação, tirar mais proveito e ter alguns casos de uso aí, tá? Um outro ponto importante é que, dentro de uma aplicação, você pode criar diversos tipos de rede, inclusive para garantir mais segurança. Às vezes você quer que um container acesse um banco de dados da aplicação 1, mas você não quer que a aplicação 2 acesse aquele banco de dados. Então, eles têm que também poder trabalhar em redes isoladas. Da mesma forma, se você quiser ir mais a fundo, você pode até fazer configurações de subnet para fazer limitação ou evitar qualquer tipo de conflito com endereços IP. Então, assim, é um recurso muito importante, muito interessante. De forma geral, ele é bem fácil de ser utilizado no dia a dia. Mas o importante é você conseguir ter aquela noção, aquela ideia de que se você está na mesma rede, você consegue ver o container que está na rede.

**[03:17]** Se você está fora, você não consegue enxergar. E também você pode estar em mais de uma rede ali dentro de um container, fechou? Então, durante esse capítulo, a gente vai falar sobre rede, os tipos de rede que a gente tem, nós vamos criar uma aplicação, nós vamos fazer uma configuração de um outro container, fazer esses caras se comunicarem e ter essa experiência cada vez maior aí com o Docker, fechou? Então, vamos nessa para a gente falar sobre network no Docker.

---

← [Resumo do capítulo](../m07-builds-avancados-com-buildx/f402-m07-a07-resumo-do-capitulo.md) · [Rede bridge na prática](../m08-network/f402-m08-a02-rede-bridge-na-pratica.md) →
