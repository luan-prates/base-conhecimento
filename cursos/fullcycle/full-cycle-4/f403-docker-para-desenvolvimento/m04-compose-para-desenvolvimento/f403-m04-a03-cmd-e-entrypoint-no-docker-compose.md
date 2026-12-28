---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Compose para desenvolvimento"
aula: 3
titulo: "CMD e Entrypoint no Docker Compose"
duracao: "03:46"
status: transcrita
conteudo_id: 14687
video_id: "fd50d026-5b43-4f7e-b2ad-0598efeb148b"
temas: []
---

# CMD e Entrypoint no Docker Compose

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Compose para desenvolvimento](f403-m04-compose-para-desenvolvimento.md)

← [Build e context](../m04-compose-para-desenvolvimento/f403-m04-a02-build-e-context.md) · [Organizando primeiros passos do projeto com Docker Compose](../m04-compose-para-desenvolvimento/f403-m04-a04-organizando-primeiros-passos-do-projeto-com.md) →

## Transcrição revisada pela plataforma

Continuamos no nosso curso de Docker para desenvolvimento. Agora retornaremos à questão de command e entry point, mas com foco no YAML. Já aprendemos, no capítulo anterior, a diferença entre entry point e command. Foi demonstrado que o command é flexível e serve para fornecer um comando inicial, ou seja, há um script que pode ser substituído a qualquer momento. Mas, em determinadas situações de desenvolvimento, pode ser necessário modificar esse script, ou não adicionar algo, ou ainda depurar o container devido a algum problema.

A primeira alternativa que se apresenta é alterar o CMD, por exemplo, substituindo-o por "node -v", apenas como exemplo. Nesse caso, interromperemos a execução do container em execução e o reiniciaremos. Obviamente, ele deverá exibir a versão do Node. Se utilizarmos "docker-compose -f [arquivo] up", não ocorrerá nenhuma alteração. Isso acontece porque, uma vez que o Dockerfile é modificado, para que a imagem e o container reflitam essa modificação, é necessário realizar um build novamente, ou seja, utilizar "up --build". Esse ponto deve ficar muito claro.

Então, isso aqui acaba sendo não produtivo. Porque, às vezes, eu estou precisando fazer algumas modificações. É claro que eu tenho aqui esse docker-compose no meu controle de versão, mas eu só quero fazer uma mudança momentânea.

Então, você pode fazer aqui. Eu posso colocar aqui o node -v. Na verdade, aqui a gente até tem uma flexibilidade maior. Posso colocar dessa forma.

Então, olha só a diferença, eu não vou fazer com --build . Na verdade, aqui eu não mudei nada. Vamos colocar um index.js. Eu não tenho esse arquivo aqui ainda. Até já estou criando a parte para a gente poder ver nas próximas aulas, mas ele deu erro aqui, que ele não conseguiu encontrar o arquivo.

Você consegue modificar o command que está na imagem através do YAML. Então, tanto para entrypoint quanto para o command, se você colocá-los aqui, isso serve para qualquer container, ele vai sobrescrever o que está na imagem. É sempre assim. Ele tem prevalência sobre o que está na imagem.

Isso é muito útil para fazer essas modificações. Estou fazendo alguma coisa, às vezes tem aquele start.sh ali, eu só quero fazer lá o tail -f /dev/null para que eu tenha o container de pé e não execute ali o start. Ok, não preciso fazer o build novamente. Às vezes esse build pode ser demorado. Pronto, ele não vai executar aquele start.sh.

A gente vai entendendo essas manhas aqui do Docker Compose juntamente com o Dockerfile. Isso nos ajuda a ser mais produtivos, mais eficientes. A gente entende, de fato, como as coisas vão funcionar. Você tem os artifícios ali para poder usar em determinados momentos, e é isso que eu vou passando para vocês durante as aulas.

Então, vamos continuar nossa saga. É isso, e até a próxima.

## Transcrição

**[00:00]** Salve, beleza? Continuamos aqui no nosso curso de Docker para desenvolvimento. Nós vamos voltar mais uma vez agora na questão de command e entry point, mas agora focado ao YAML. Nós já aprendemos no capítulo anterior a diferença entre o entry point e o command. Vimos aqui que o command é flexível, já serve para que a gente já tenha um comando inicial. No caso, tem aqui um script e eu posso substituir a qualquer momento. Mas às vezes pode acontecer situações que você está desenvolvendo ali, você quer mudar esse script aqui, você às vezes não quer adicionar alguma coisa. Você está querendo fazer algum debug do container, está acontecendo algum problema. Então, o primeiro pensamento que a gente poderia ter é, ah, eu vou alterar esse cmd aqui, né, vamos colocar, em vez desse comando, vamos colocar um node-v, né, só como exemplo.

**[01:04]** Pois bem, eu vou parar a execução do container que eu estava já executando aqui, e a gente vai executar de novo. Então, obviamente, ele tem que mostrar a versão do Node. Então, eu vou fazer um docker-compose, "-f", apontando para o arquivo, up, e não vai acontecer nada, exatamente por quê? Uma vez que eu mexi no docker-file, para que a imagem e o container usem essa modificação, eu preciso fazer um build novamente. Então, seria exatamente um up menos menos build. Isso precisa ficar muito claro na sua cabeça. Pronto. Então, isso aqui acaba sendo não produtivo, né? Porque às vezes eu estou precisando fazer algumas modificações, é claro que eu tenho aqui esse docker-compose no meu controle de versão, mas eu só quero fazer uma mudança momentânea. Então, você pode fazer aqui. Então eu posso colocar aqui o node-v, na verdade aqui a gente até tem uma flexibilidade maior, eu posso colocar aqui o node-v, na verdade aqui a gente até tem uma flexibilidade maior, posso colocar dessa forma.

**[02:08]** Então olha só a diferença, eu não vou fazer com o . Na verdade aqui eu não mudei nada, né? Vamos colocar um index.js, eu não tenho esse arquivo aqui ainda. aqui ainda. Até já estou criando a parte para a gente poder ver nas próximas aulas, mas ele deu erro aqui, que ele não conseguiu encontrar o arquivo. Então, você consegue modificar o command que está na imagem através do YAML. Então, tanto para entry point, quanto o command, se você colocá-los aqui, isso serve para qualquer container, ele vai sobrescrever o que está na imagem. É sempre assim. Ele tem prevalência sobre o que está na imagem.

**[02:57]** Então isso é muito útil para fazer essas modificações. Estou fazendo alguma coisa, às vezes tem aquele start sh ali, eu só quero fazer lá o tail-f barra dev barra null pra que eu tenha o container de pé e não execute ali o start ok, não preciso fazer o build novamente às vezes esse build pode ser demorado, pronto, ele não vai executar aquele start sh a gente vai entendendo essas manhas aqui do docker compose juntamente com o Docker File, isso nos ajuda a ser mais produtivos, eficientes, a gente entende de fato como que as coisas vão funcionar, você tem os artifícios ali pra poder usar em determinados momentos, e é isso que eu vou passando pra vocês durante as aulas. Maravilha, pessoal, então vamos continuar nossa saga, é isso aí e até a próxima.

---

← [Build e context](../m04-compose-para-desenvolvimento/f403-m04-a02-build-e-context.md) · [Organizando primeiros passos do projeto com Docker Compose](../m04-compose-para-desenvolvimento/f403-m04-a04-organizando-primeiros-passos-do-projeto-com.md) →
