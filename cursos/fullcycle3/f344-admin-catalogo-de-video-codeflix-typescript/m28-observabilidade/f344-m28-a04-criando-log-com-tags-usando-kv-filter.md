---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Observabilidade"
aula: 4
titulo: "Criando log com tags usando KV Filter"
duracao: "18:44"
status: transcrita
conteudo_id: 12218
video_id: "b474c086-97f0-49cc-99ef-af24da70941a"
temas: []
---

# Criando log com tags usando KV Filter

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Observabilidade](f344-m28-observabilidade.md)

← [Integração do Elastic Stack com Nest.js](../m28-observabilidade/f344-m28-a03-integracao-do-elastic-stack-com-nest-js.md) · [Como faremos a integração contínua](../m29-integracao-continua/f344-m29-a01-como-faremos-a-integracao-continua.md) →

## Transcrição

**[00:00]** Continuando a saga aqui no nosso CodeFlix, assistindo o catálogo, nós vamos fazer uma configuração no Logstash que vai permitir trabalhar com tags. E essa configuração é muito legal, porque você consegue ir gerando logs e vão acabar te dando inteligência nos dados que estão sendo capturados. Então, no final das contas, o Logstash, como saiu bem, não é uma ferramenta apenas para poder ficar capturando informações e jogando para poder ver o que está acontecendo. Nós podemos definir métricas, ir colhendo essas métricas, e, ainda mais, com o Kibana, gerar relatórios que, em tempo real, nós consigamos acompanhar essas métricas.

**[00:50]** Isso é fantástico. Então, bora aqui fazer uma configuração. Então, bora aqui para o browser para a gente poder ver essa configuração. A primeira coisa que a gente tem que fazer antes de realizar essa configuração é trabalhar aqui nos logs do Nest. Inclusive, a gente tem um serviço de log que nós podemos criar com o Nest, e ele, por padrão, fica trabalhando com aqueles caracteres de cor, de consola, de terminal. Então, esses caracterezinhos aqui, esse colcher de 32M, colcher de 39M, esse trecho aqui também, veja que sempre termina...

**[01:40]** Essas cores de terminais, elas terminam com M ou com K. Elas têm um formato bem diverso, mas isso aqui vai atrapalhar totalmente. Porque uma tag, o Nest é uma tag... Tem um log aqui também. Log não está dentro de uma tag, mas uma tag pode estar dentro de colchete. E até mesmo para visualização, não tem necessidade nenhuma de a gente colocar esses caracteres malucos aqui, que eles mais atrapalham, não tem nenhuma valia. E também, pensando em produção, não tem por que a gente ficar colocando essas cores aí também. Isso vai acabar atrapalhando.

**[02:27]** Então, vamos fazer o seguinte aqui. Para a gente poder fazer essa mudança... Aqui, na verdade, não no appmod, mas no main.ts, na hora de criar a aplicação, isso vale também para os métodos createMicroService e o createApplicationContext. Você pode passar aqui uma opção. Aí tem um logger aqui. Então, eu posso ativar os níveis de log que eu quero. Isso aí não vai fazer nenhuma mudança, mas a gente pode colocar que o logger vai ser apenas o console. Então, olha que interessante o que vai acontecer aqui.

**[03:15]** Agora, se eu rodar o StartDev, vai ficar bem mais limpinho e totalmente estranho, conforme a gente está acostumado do Nest. Mas em produção, seria mais interessante a gente rodar aqui dessa forma. Já que a gente estaria fazendo essa captura aí, enfim, não só por causa do log fetch, mas você ficar mandando para outras ferramentas com esses caracteres, tratá-los... Dá para tratar esses caracteres de terminal com o log fetch? Dá. A gente pode usar aqui a parte de filtros. Mas isso aqui não é um curso de log fetch. Nós temos várias possibilidades de usar a expressão regular e tudo mais para poder fazer essas remoções. Mas aí como é que fica essa situação?

**[04:01]** Porque eu trabalho com console... Eu só quero trabalhar com console em produção. Então, a gente pode fazer aqui algo do tipo process.env e o node env.or igual a... Deixa eu só confirmar exatamente o valor, porque eu acho que o production... A gente pode fazer aqui um console.log process.env e node.env.

**[04:48]** Eu estou interessado no node.env, que normalmente é usado aí nas aplicações. Então, vamos fazer aqui um startprod. Vai estar aqui mais para cima. Eu não tenho nada nessa variável. Vamos fazer um outro console.log aqui. Também eu acho que ele não compilou. Deixa eu rodar com o startdev. Ele não compilou com a última atualização que eu fiz. Agora se eu rodar o prod... Ela está com uma undefined.

**[05:35]** Então, a gente pode colocar algo do tipo... Assim, por exemplo, logger. Aí, se eu tiver um process.env e node.env definido como production, é uma variável que dá para definir ali no package.json para poder forçar. Aí a gente coloca como console e caso contrário vai ser undefined. Esse aqui é um exemplo de definição. Somente se ele for produção que eu vou usar console. Quando eu defino undefined, vamos fazer aqui a...

**[06:25]** Vou rodar o startdev. Ela não quebreu o comportamento. Agora, se eu coloco... node.env igual a production. Então, o que a gente vai fazer aqui agora? Nós vamos... Deixa eu pegar o comando só para não correr o risco de errar. Copiar aqui. Aí eu passo ele para cá. Então, agora ele vai pegar os novos logs aqui.

**[07:10]** É só fazer o refresh. Está vendo? Então, não tenho mais as cores de terminal. Fica muito melhor para a gente poder brincar. Então, vamos ver aqui o filtro. Que é o KVFilter. Nós temos várias coisas já embutidas no log fetch. O que vai acabar acontecendo aqui? Para que vocês entendam. Nós vamos identificar aqui... todas as... tags. Vai ser tudo que a gente tem dentro de colchete. Então, se eu colocar xpto... test, tudo isso vão ser tags que vão ficar daquele lado esquerdo ali do log fetch.

**[07:57]** E a gente vai poder colocar valores. Por isso que é KV, Key Value. Então, eu posso colocar 1, 2, 3. Eu posso definir métricas. Isso aqui que a gente vai capturando, gerando gráficos lá dentro do Kibana, gerando inteligência nas informações. Então, aqui a gente captura essas tags. E com esse... Aqui é o filter KV. E nesse rub, nós podemos executar um código. O evento, esse objeto evento, é o log que está indo para lá. Então, imagina o log como se fosse a linha. Então, nós estamos pegando esse evento e criando um novo campo... chamado de KVTags, que vão ter todas as tags.

**[08:47]** A gente vai conseguir ver todas as tags aqui do lado. Vai ficar um KV, mas também toda a tag que for encontrada aqui pelo KVFilter, ele vai acabar adicionando ela como um field separado. Então, aquele XPTO vai virar um field que eu consigo pesquisar somente por aqueles caras. Beleza. Então, dado a configuração que a gente tem aqui, nós temos que reiniciar o Docker Compose. Então, deixa eu pegar aqui a minha tela. Eu vou parar a minha execução que eu estou rodando. Eu já criei até um comando aqui para que eu estava fazendo o teste, se estava ok.

**[09:34]** Eu estou fazendo um rm no file bit data para ele poder zerar, o down para poder destruir, e depois o up para poder subir. Eu vou pedir a senha aqui. Deixa ele subir, nós vamos zerar tudo. Enquanto ele está subindo ali, o que eu acabei fazendo aqui no meu controller para a gente poder ter um exemplo de como manipular essas tags. Então, a tag vai ser inserida via console.log, console.error, o que você quiser. E aí você coloca... Na verdade, eu até falei que a tag era qualquer coisa que ficava dentro de colchetes. Os colchetes padrões não vão ser capturados, somente se eu tiver um key value.

**[10:21]** Então, por exemplo, aquele colchete lá com o nest não vai ser capturado. Então, eu posso definir trechos que vão começar e vão finalizar para poder fazer alguma medição, para poder logar alguma coisa. Então, aqui eu tenho um init, full cycle, finish, full cycle, e aí eu posso colocar um valor, eu posso colocar um texto, um label, daquilo que está acontecendo. Então, vamos lá. Primeira coisa, a gente tem que reconstruir aqui o Kibana. Aí, vamos fazer aqui o discover, aquela mesma situação que a gente fez. Coloca aqui o logstash asterisco, o timestamp, que é o tempo para ele poder organizar ali cada linha.

**[11:07]** Vem aqui o discover de novo. Aí. Aqui está um problema, pessoal, porque ele não vai conseguir pegar justamente por conta das tags antigas. Então, a gente vai ter que fazer o seguinte aqui. Vou ter que matar o meu container para destruir todos os logs, e ele iniciar zeradinho e sempre rodar com o node env.production. Então, vamos fazer aqui o rebuild. Então, eu já fiquei avisado disso, porque como o meu container já estava gerando logs antigos com aquelas cores, quando o KVFilter vai pegar aquilo ali, ele não vai conseguir pegar as tags corretamente, vai dar erro na expressão regular e vai zicar tudo.

**[12:03]** Vamos aguardar. Ele reiniciar aqui novamente. Beleza. Então, agora. A gente tem que fazer aqui com esse carinha. Beleza. Agora, a questão que eu acho que ele não vai se recuperar aqui. Vou ter que matar o... A minha execução sempre lembra de fazer o down para ele matar o container dos containers ali e iniciar totalmente zerado. E é rápido, né? Então, não tem muito problema. Ele já está iniciando novamente. Então, já vamos tentar abrir o Kibana aqui.

**[12:52]** O Kibana servidor não está pronto ainda. Agora o servidor já está ok. Vamos colocar aqui o log cache. Traço. Então, discover novamente. E aqui estamos nós com os nossos logs. Deixa eu esconder esse gráfico aqui. Então, vamos colocar somente o message. Está lá. Tem até um simbolozinho que ele conseguiu pegar aqui, mas isso aqui não representa problema. Então, nós temos já algumas candidatas às fags, mas como eu falei para vocês, se tiver qualquer coisa aqui de colchete, de modo padrão, ele não vai pegar.

**[13:47]** Então, para a gente poder fazer essa brincadeira, como eu coloquei na chamada de buscar categorias, aí eu posso fazer aqui o get. Vou fazer várias vezes. Aí eu chego aqui, faço refresh. E vem aqui as informações. Então, eu tive o init com xpto, aí o finish aqui. Aí ele identifica essas fags que são key values somente. Então, eu tenho aqui full cycle. Se eu selecionar apenas full cycle, ele vai pegar tudo que é full cycle.

**[14:35]** E aí eu tenho a coluna da mensagem e do full cycle. O full cycle é como se fosse aqui. Como se fosse não, ela é aqui. E aí tem os valores dela. Também eu tenho o test. Eu consigo acrescentar aqui também o teste. Então, eu tenho os valores. Ele me mostra aqui também quando eu passo o mouse. O teste está lá em cima. Estou tentando puxar ele aqui. Será que eu vou ter que tirar ele? Deixa eu passar o mouse em cima dele aqui. Está vendo que ele tem aqui o top values. Ele mostra ali os valores. Ele consegue fazer outros filtros. Então, a gente pode colocar aqui métricas.

**[15:24]** Eu poderia colocar isso aqui envolvendo o caso de uso de vídeo para toda vez que iniciar o processamento do vídeo, a gente sabe que vai ter ali os eventos, a questão do REPT-ME-KILL. Eu poderia colocar, por exemplo, algo do tipo vídeo, upload, aí vídeos, o ID do vídeo. E talvez até o status. Ele está processando.

**[16:10]** Conseguiria fazer um rastreamento ali dos vídeos que estão processando, dos que não estão, porque a gente consegue fazer relatórios aqui com o dashboard. Deixa eu tirar. Isso aqui são coisas que estavam na memória. Como é que eu tiro isso aqui? Close. Ele deveria limpar. Como é que eu tiro esse relatório antigo? Vou fazer o seguinte aqui. Como isso aqui está na memória, eu vou tirar isso aqui daqui e vou abrir de novo. Eu estou totalmente anônimo.

**[16:58]** Então, a primeira coisa aqui, vamos lá. Discover. Ver se ele está com as informações. Beleza. Então, aqui eu venho em dashboard, eu vou criar uma visualização. Aqui é só o problema de ser um pouco pequeno, mas eu posso pegar aqui... Cadê o full cycle? Eu pego o full cycle e vou adicionar o full cycle mais o test. E aí eu posso... Isso aqui já acompanha o tempo de execução. Mas eu vou criar o relatório. Cadê o botãozinho de salvar? Salve e return. Então, eu tenho um relatório aqui baseado nos valores.

**[17:47]** Eu quero ver quantos estão finalizados num dia, quantos iniciaram, quantos tiveram falha, quantos estão processando no momento e não finalizaram. Dá para a gente poder fazer todo esse cruzamento de dados com o dashboard. Eu não quero focar nisso, só apresentar as possibilidades para vocês, mas é muito legal isso. E eu vou retirar todo esse código aqui para não ter nenhum problema. Então, toda essa configuração já fica para vocês brincarem. Tente fazer essa configuração que eu falei de fazer o rastreamento de vídeos. Brinque bastante, porque esse conhecimento é muito útil para você. Se você estiver dentro da sua empresa, conhecendo um pouquinho da Elastic e da Stack, principalmente se ela trabalhar ainda por cima, você vai conseguir trabalhar com inteligência nessas informações.

**[18:41]** Então, pessoal, vamos seguir nossa saga. É isso aí e até a próxima.

---

← [Integração do Elastic Stack com Nest.js](../m28-observabilidade/f344-m28-a03-integracao-do-elastic-stack-com-nest-js.md) · [Como faremos a integração contínua](../m29-integracao-continua/f344-m29-a01-como-faremos-a-integracao-continua.md) →
