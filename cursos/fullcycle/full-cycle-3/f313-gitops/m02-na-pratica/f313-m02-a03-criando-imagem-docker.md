---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "GitOps"
modulo: "Na prática"
aula: 3
titulo: "Criando imagem Docker"
duracao: "05:41"
status: transcrita
conteudo_id: 9193
video_id: "6a893295-c68b-47ee-b86c-4a2d34c84dc7"
temas: []
---

# Criando imagem Docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [GitOps](../f313-gitops.md) › [Na prática](f313-m02-na-pratica.md)

← [Criando webserver](../m02-na-pratica/f313-m02-a02-criando-webserver.md) · [Criando fluxo de geração de imagem](../m02-na-pratica/f313-m02-a04-criando-fluxo-de-geracao-de-imagem.md) →

## Transcrição

**[00:00]** Bom pessoal, agora aqui nós vamos gerar a nossa imagem docker para que nós possamos trabalhar. Então o que eu vou fazer é o seguinte, eu vou criar aqui um docker file, e nesse meu docker file, o que nós vamos fazer, eu vou colocar assim, promgolang 2.1.19, e eu vou colocar assim, asbuild, porque build, a gente vai utilizar o multistage build, esse cara aqui permite com que a gente utilize uma imagem grande e depois nós possamos fazer o que? Utilizar uma imagem bem pequenininha, somente com o nosso executável.

**[00:46]** Então a gente tem um módulo de docker, a gente fala sobre isso. Então eu vou colocar aqui, workgear app, vou dar um copy, ou seja, eu estou copiando tudo que tem aqui dentro para dentro do meu container, e agora eu vou fazer o build da minha aplicação. Então eu vou rodar um run, e aqui uma única coisa que eu vou fazer, vai ser o seguinte, eu vou colocar aqui, ele já está trazendo algumas coisas para mim, eu vou colocar assim, veja, enabled, igual a zero, o que esse cara faz, significa que eu não vou utilizar nada do C, porque o Go, a gente consegue utilizar pacotes do C e coisas desse tipo, vou deixar desabilitado. O Go S eu vou colocar que é Linux, e o Go Arc eu vou colocar que é AMD64, por que que eu estou fazendo isso, porque por exemplo, na minha máquina eu estou rodando com um chip M1 da Apple, então a plataforma é diferente, e agora eu vou dar um go build, e eu vou colocar assim, "-o", aqui para mim, e eu vou chamar esse cara de server, legal?

**[01:58]** Então com isso, o que eu vou fazer, eu vou gerar uma imagem, uma imagem não, um executável chamado server aqui para mim, legal? E agora, o que eu vou fazer vai ser o seguinte, eu vou colocar assim, from scratch, que é uma imagem mínima que não tem nada dentro, e eu vou colocar aqui, as build, quer dizer, não preciso nem colocar as alguma coisa, e eu vou utilizar esse build aqui para copiar os dados. Então o que eu vou fazer, eu vou colocar assim, workdir, barra app, legal? E agora eu vou dar um copy, e eu vou colocar assim, from, igual a build, eu quero copiar daqui do build, para app server, para ponto, então ele está copiando o server que foi gerado nessa etapa, para essa nossa pasta app aqui, legal?

**[03:05]** E agora, eu simplesmente vou rodar um entry point, e é ponto barra server, aqui onde ele vai rodar, e em tese, a nossa imagem está certa. Vamos ver se essa nossa imagem está funcionando aqui, vamos lá. Primeira coisa, eu vou dar um docker build, o "-t", o "-t", é a nossa tag, legal? E eu vou colocar Wesley Williams, barra, gitops, fullcycle, aqui para gente, dois pontos latest, e eu vou colocar um ponto no final, para dizer que o docker file está na mesma pasta. Vou dar um enter, vamos ver o que vai acontecer, vamos lá, pronto, rodou, legal?

**[04:04]** Agora o que eu vou fazer aqui, é o seguinte, eu vou verificar se essa parada está funcionando, como que eu consigo fazer? Eu vou dar um docker run, "-rm", é para quando eu fechar o container, ele já matar, "-p 8080 2.8080", ou seja, quando eu acessar a porta 8080 da minha máquina, é para eu acessar a porta 8080 do meu container, legal? E aqui o nome da minha imagem, aparentemente está rodando, agora se eu der um atualizar aqui, está funcionando, então quer dizer que nesse momento está tudo bonitão, então quer dizer que esse meu docker file, ele está funcionando aqui para mim, se eu quiser fazer um teste e jogar ele lá em cima, eu só vou dar um docker push, e ele vai subir isso aqui para mim, beleza?

**[05:06]** Então galera, olha só que maravilha, nós já temos agora aqui, uma imagem pequenininha, rodando um webserver, para a gente utilizar como teste, para a gente rolar todo esse processo. Maravilha? No próximo vídeo, nós vamos iniciar com o repositório Git, criar um workflow para funcionar com o GitHub Actions, tem bastante coisa aí para a gente fazer funcionar, então bora lá meu povo!

---

← [Criando webserver](../m02-na-pratica/f313-m02-a02-criando-webserver.md) · [Criando fluxo de geração de imagem](../m02-na-pratica/f313-m02-a04-criando-fluxo-de-geracao-de-imagem.md) →
