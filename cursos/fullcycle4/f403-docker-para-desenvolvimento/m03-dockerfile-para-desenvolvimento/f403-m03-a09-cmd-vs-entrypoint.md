---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Dockerfile para desenvolvimento"
aula: 9
titulo: "CMD vs ENTRYPOINT"
duracao: "07:45"
status: transcrita
conteudo_id: 14680
video_id: "0365c8f1-90c8-40de-938f-2dd530acbd64"
temas: []
---

# CMD vs ENTRYPOINT

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Dockerfile para desenvolvimento](f403-m03-dockerfile-para-desenvolvimento.md)

← [Expose](../m03-dockerfile-para-desenvolvimento/f403-m03-a08-expose.md) · [Script de inicialização](../m03-dockerfile-para-desenvolvimento/f403-m03-a10-script-de-inicializacao.md) →

## Transcrição revisada pela plataforma

As instruções CMD, Command e Entry Point são executadas quando o container é iniciado. Como existem duas opções, qual utilizar? Essa é a questão. Entender a diferença entre as duas opções é importante, pois altera a forma como o container inicia.

Na prática, o command especifica o comando inicial do container, mas pode ser substituído a qualquer momento. Por exemplo, se executar a imagem node com o bash no final, o bash será o comando de início do container. Isso significa que o comando inicial está sendo substituído; nesse caso, o command é utilizado. Se for especificado "node -v", ele exibirá a versão do Node.

Já no Entry Point, o comando é sempre executado e não pode ser substituído. Em uma aplicação utilizando o command, se for definido "node -v" e, em seguida, executar o container passando "bash", o bash abrirá normalmente. Se o container for iniciado sem nenhum comando adicional, com o command definido, ele exibirá a versão do Node. Dessa forma, o bash substitui totalmente o "node -v".

No entanto, se for utilizado o Entry Point, a situação muda. Embora seja um comando inicial do container, ao executar o build e o docker run, o mesmo resultado ocorrerá; contudo, ao acrescentar o bash, o comando "node -v" não será substituído, e o comando adicional será agregado ao que já está definido no entry point, formando "node -v bash". Nesse caso, o bash é ignorado, sendo apenas um argumento. Por exemplo, se for incluído um "echo" e executado o build novamente, ao iniciar o container ele exibirá "bash", pois o comando "echo" sem argumentos não exibe nada.

Esse é o ponto central. É possível utilizar ambas as instruções simultaneamente, e não apenas uma ou outra. Imagens oficiais costumam empregar a estratégia de utilizar entry point e command juntos. Por exemplo, as imagens do MySQL e do Nginx exibem as duas instruções coexistindo.

Sabemos que o entry point é sempre executado, independentemente de outros comandos, pois é incluído um shell script como pré-preparação para a execução de comandos específicos do MySQL. Ao final do arquivo, observa-se o "exec $@", que permite que as duas instruções coexistam simultaneamente. Esse shell script é executado sempre, e, devido ao "exec", o que for passado como command é agregado como argumento na execução do shell script do entry point. Dessa forma, é possível executar o comando desejado, inclusive customizando a imagem para finalidades específicas.

Ao invés de rodar ali uma SQLD, eu poderia colocar qualquer outra coisa, mas ele sempre executa esse shell script, que não será o comando final, apenas o comando de preparação.

Precisamos, na verdade, trabalhar com esse cenário? Não, não é necessário; esse cenário é mais sofisticado e se aplica quando você quer fornecer uma imagem para o público. Aqui, estamos apenas fazendo nosso desenvolvimento, então prefiro utilizar o command. E não vou colocar um node apontando para nenhum arquivo, pois estou em desenvolvimento. Posso querer rodar minha aplicação ou simplesmente executar testes automatizados, entre outras coisas. O objetivo é manter o container de pé.

Um comando como "tail -f /dev/null" já é suficiente. O tail lê arquivos de forma semelhante ao comando cat; a opção "-f" faz com que ele leia indefinidamente, e, ao passar "/dev/null" – o dispositivo nulo do Linux –, ele ficará lendo nada de forma contínua. Existem outras opções, como "sleep infinity" ou um laço "while", enfim, qualquer comando que mantenha o container ativo.

Por que prefiro usar o command? Porque ele permite a flexibilidade de substituir o comando padrão por qualquer outro. Assim, se eu quiser rodar um bash, basta chamar o bash. Se eu não especificar nada, posso executar o container em modo "-d", para não travar o terminal, e depois usar "exec -it bash", tendo assim acesso ao node para executar npm install, por exemplo.

Estamos em desenvolvimento e queremos que o container permaneça disponível. Portanto, dê preferência ao command nesse caso. Se for necessário criar algo mais sofisticado, como um script de inicialização, aí sim você pode ir além, mas apenas se o caso exigir. Não complique a imagem quando não for preciso.

Então, vamos seguindo a nossa saga. É isso, e até a próxima.

## Transcrição

**[00:00]** Salve, Daz, beleza? As instruções CMD, Command e Entry Point são instruções que vão rodar quando o container for iniciado. Eu acredito que você já sabe disso. Como temos duas opções, qual usar? Essa é a questão. Saber a diferença entre as duas opções são importantes, porque muda como o container vai iniciar. Vamos entender isso na prática. O command especifica o comando inicial do container, mas pode ser substituído a qualquer momento. Vamos ver aqui um exemplo. Se eu rodar aqui a minha imagem node com o bash no final, o bash vai ser o comando de início do container.

**[00:48]** Então significa que eu estou substituindo o comando inicial, aqui está sendo utilizado o command. Se eu colocar um Node-v, ele vai mostrar a versão do Node. ele vai mostrar a versão do Node. Já no Entry Point, o comando sempre vai rodar, ele não pode ser substituído. Vamos fazer aqui uma aplicação de um command, se eu colocar Node-V exatamente aqui. O que vai acontecer se eu fizer o build e depois fizer um run passando bash?

**[01:37]** Eu vou conseguir abrir o meu bash. Se eu fizer um run sem nada, como eu agora acrescentei um command, ele vai mostrar a versão do node executando isso aqui. Então a gente viu que o bash substituiu totalmente o node-v. Mas se eu mudo isso aqui para entry point, aí a jogada já muda. Apesar de ser um comando inicial do container, vamos fazer o build novamente, e o docker run. O mesmo resultado. Mas, ao acrescentar o bash, veja que não mudou nada. Por quê?

**[02:23]** O comando node-v não vai ser substituído, então o que for acrescentado aqui no run, na verdade vai ser agregado no que já está definido no entry point, node-v bash. Então, aqui nesse comando o bash acabou sendo ignorado, sendo uma opção. Inclusive, se eu colocar um echo aqui, fazendo um build novamente, se eu apenas rodar agora, vai mostrar bash, porque é como se eu tivesse o echo bash. Até mesmo se eu não rodar nada aqui, vai mostrar vazio, porque o comando echo, se ele for digitado sem nada, ele não mostra nada.

**[03:17]** E aí que é o ponto. Eu tenho essas duas instruções. Qual das duas nós vamos utilizar? É interessante sabermos que, na verdade verdade dá para usar os dois ao mesmo tempo e não somente um e outro. Normalmente essas imagens oficiais fazem uso dessa estratégia de usar ao mesmo tempo entre point e command. Vamos entender como que isso funciona. Vou pegar aqui duas imagens que são muito comuns, MySQL e Nginx. Aqui no MySQL, lá embaixo nós vamos ver que existem as duas instruções coexistindo ao mesmo tempo na imagem. EntryPoint e Command. Mas por quê? Nós sabemos que o EntryPoint sempre vai ser executado independente do que seja. Então, é acrescentado aqui um shell script como uma pré-preparação para que você rode alguma coisa. E nesse docker entry point aqui, nós vamos ter algumas coisas em relação ao próprio MySQL. Mas lá no final do arquivo olha só o que nós temos aqui. Esse exec cifrão arroba.

**[04:27]** E é aqui que vai fazer com que as duas instruções possam coexistir ao mesmo tempo. Então, esse shell script, independente do que você faça, ele sempre vai ser executado. Entretanto, como tem esse exec aqui no final, o que for passado como comando, vai ser agregado como argumento na execução desse shell script, ou seja o que for passado como command, vai ser passado lá no docker entry point shell script que legal isso, então eu posso executar o comando que eu quiser, às vezes reescrever essa imagem para algum propósito que eu queira. Ao invés de rodar ali uma SQLD, eu poderia colocar qualquer outra coisa, mas sempre ele está executando esse shell script, mas não é ele que vai ser o comando final.

**[05:22]** Ele está sendo apenas o comando de preparação. A gente precisa, na verdade, trabalhar com esse cenário? Não, não é necessário, esse cenário é mais sofisticado, é um cenário em que você quer fornecer uma imagem para o público. Aqui nós estamos querendo apenas fazer o nosso desenvolvimento, então eu prefiro utilizar o command. E aqui eu não vou colocar um node apontando para arquivo nenhum, porque eu estou em desenvolvimento. Ora, eu posso querer rodar a minha aplicação, ora, eu posso querer apenas rodar testes automatizados, fazer outras coisas. Então, o objetivo é só manter o container de pé.

**[06:08]** Então, um comando como um tail "-f barra dev barra nu", já é mais que suficiente. O tail vai ler arquivos, como o comando cat. Você tem a opção aqui "-f", para ler indefinidamente. E eu passo aqui um barra dev, barra nu, que é o dispositivo nulo do Linux, ou seja, ele vai ler infinitamente nada. Existem outras opções como o sleep infinite, como o while, enfim, qualquer coisa que mantenha o seu container de pé. Por que eu prefiro usar o command? coisa que mantenha o seu container de pé. Por que eu prefiro usar o command? Porque ele deixa a flexibilidade de você rodar qualquer outro comando para poder substituir o padrão. Então, se eu quiser rodar aqui um bash, não tem problema, eu entrei no bash. Mas se eu não fizer nada aqui, eu posso rodar com o "-d", para não travar o meu terminal, eu sei que eu posso fazer um exec "-it", aqui agora, 98c, bash, e aí eu tenho aqui o node, para poder fazer qualquer coisa, npm install e etc. Nós estamos desenvolvendo, nós queremos que esse container fique disponível.

**[07:25]** Então, dê preferência para o command nesse caso. Se você quiser criar algo sofisticado, como a gente vai ter o script de inicialização, aí você pode ir além. Mas só se o caso for necessário. Não complique a imagem quando não for preciso. Então, pessoal, vamos seguindo a nossa saga. É isso aí e até a próxima.

---

← [Expose](../m03-dockerfile-para-desenvolvimento/f403-m03-a08-expose.md) · [Script de inicialização](../m03-dockerfile-para-desenvolvimento/f403-m03-a10-script-de-inicializacao.md) →
