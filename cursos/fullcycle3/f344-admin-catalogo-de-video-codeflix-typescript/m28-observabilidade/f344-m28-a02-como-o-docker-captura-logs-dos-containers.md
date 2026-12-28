---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Observabilidade"
aula: 2
titulo: "Como o Docker captura logs dos containers"
duracao: "11:18"
status: transcrita
conteudo_id: 12216
video_id: "15774392-e950-430a-bab2-95ad2957020c"
temas: []
---

# Como o Docker captura logs dos containers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Observabilidade](f344-m28-observabilidade.md)

← [Sobre observabilidade, elastic stack e integração com o Nest.js](../m28-observabilidade/f344-m28-a01-sobre-observabilidade-elastic-stack-e-integracao.md) · [Integração do Elastic Stack com Nest.js](../m28-observabilidade/f344-m28-a03-integracao-do-elastic-stack-com-nest-js.md) →

## Transcrição

**[00:00]** Salve, data, beleza? Continuamos com o nosso CodeFlix, o nosso domínio do catálogo. Vamos agora entender como a gente consegue pegar logs dos containers sem que a gente acesse o container ou tenha que fazer nenhuma modificação nele, porque vai ser assim que o Filebit vai fazer essa captura. A gente não vai instalar nada, não vai fazer nenhuma mudança no container, não vai ter nem ideia que a gente está fazendo essa captura. Toda vez que um container Docker é executado, o Docker tem total domínio sobre ele. Dentro do seu sistema operacional vai ter uma pastinha do Docker que você encontra todos os containers que estão ativos, não significa que estão rodando, mas que estão vivos. Você consegue ver toda a estrutura de pastas dele e também vai ter um arquivinho do log que é a saída que tem, que pode ser o stdout ou o stder, do processo do endpoint ou do command.

**[00:55]** Então, tudo que esse processo estiver mandando para a saída, o Docker captura e joga para esse arquivinho. Então, nós vamos ler esse arquivo, vai ser somente isso. Então, quero deixar isso bem claro que é até um conhecimento interessante, é um conhecimento a mais do Docker e que vai envolver um pouquinho também do Linux. Então, vamos lá. Eu vou chegar aqui no meu terminal e eu estou rodando lá o container do Node, tenho outras coisas aqui também, depois a gente vai ver. Eu já estou rodando o Filebit, o Elasticsearch, mas a gente vai ver isso em outra aula. Então, nós temos aqui o container do Node que é exatamente esse aí, de 2, 3, B9, 2, 3, 7, B9 e etc.

**[01:42]** Então, se a gente for aqui em... eu vou fazer um ls, tem que ser com sudo, porque eu não tenho permissão, em barra do ls, eu não tenho permissão, em barra var lib docker barra containers, vai me pedir a senha, e aqui eu tenho todos os containers que estão vivos na minha máquina. Então, está vendo que aquele ID, na verdade, é esse ID enorme, tem outras formas também da gente até conseguir pegar esse ID enorme direto, mas eu já consegui encontrar ele aqui. Então, pegando esse ID, vamos voltar e fazer aqui o acesso a essa pasta, vamos fazer um ls, e olha só, aqui nós temos informações do container, até o resolve.conf, como que vai se comportar ali, questões de DNS, de rede, etc.

**[02:35]** E aqui nós temos o arquivo do login. Então, se eu acrescentar isso aqui, é um arquivo, e fazer um cache, eu tenho logs. Está vendo que esses logs aqui são do net, mas, na verdade, isso aqui é porque eu forcei a barra. Eu vou fazer o seguinte, eu vou chegar aqui, eu não quero fazer o rebuild exatamente, senão ele vai demorar um pouquinho. Estou voltando aqui para minha máquina, então, eu faço um docker compose-stop. Como é que ele vai parar os containers ali? Parou. O app db1, o app teamq, então, eu vou abrir lá o devcontainer para ele poder rodar os containers normalmente.

**[03:33]** Vai ser mais rápido do que fazer o rebuild, senão ele vai baixar a extensão, o scode, server, mas um monte de outras coisas, beleza. Então, ele está levantando ali. Vamos rodar de novo um docker ps. O container continua aqui com o mesmo id, como eu não excluí ele. Então, eu vou fazer aqui um... um log de novo. Esse arquivo aqui é progressivo, tá? Observe daqui para baixo. Esquece esses logs aqui, que são logs antigos. Nós temos os logs da execução atual, que é basicamente a execução do npm install.

**[04:19]** Certo? Vamos entrar agora no container. Se eu fizer o ps-outs, que vai mostrar todos os processos, a gente até vai ter coisas aqui do vscode para poder ter toda essa questão aí do devcontainer. Nós vamos ver aqui que o pd1, que é o processo 1 aqui, está rodando exatamente aquele docker start. O usuário que executou isso foi o node. Então, esse aqui é o primeiro processo, é o que está mantendo o meu container de pé. O que esse processo fizer jogando para o sdout, sdair, ele vai lá para aquele arquivinho.

**[05:09]** Então, no final das contas, quando você está fazendo um docker logs ou um docker compose logs, mais aqui o nome do service, que não deu porque eu tenho que entrar lá na pasta em questão, ele está, na verdade, lendo aquele arquivo ali. Está aqui, corresponde a esse primeiro resultado. Então, assim que o filebit vai apontar para aquele arquivo, ele já consegue ler. Aí nós temos um desafio aqui em relação à praticidade dessa leitura desses logs aí. Porque se eu tiver o tail-f-dev-nu, que mantém o meu container de pé, ele não está fazendo nenhuma saída.

**[06:00]** Não vai adiantar nada eu fazer aqui o npm start-dev. Essa saída que está indo para o sdout, ela não vem aqui para o log. Se eu rodar novamente aqui o cat, não veio para cá, porque eu estou em um outro processo. A gente acabou entrando no container com o exec do docker. Esse processo do bash, ele vai estar aqui. Se a gente consegue encontrar esse processo, é algum desses que está ativo aqui. É esse aqui, que a gente logou.

**[06:47]** Na verdade, não foi com o bash, foi com os sh. Esse outro processo que a gente acabou abrindo lá dentro do container, ele não está sendo capturado ali, porque é somente esse primeiro cara, a saída dele que está sendo capturada. Então, para poder ver os logs, a gente teria que fazer aqui o npm run start-dev. E aí ficaria muito ruim para poder levantar isso, porque a gente vai ficar tendo que rodar uns logs aqui para ver o que está acontecendo, e aí vai usando ali a ferramenta, não seria muito produtivo, porque a qualquer momento poderia editar qualquer coisa na aplicação, ela cair, o container cai, além de que eu estou fazendo uma mudança aqui que geraria uma questão do controle de versão.

**[07:43]** Então, de modo geral, o que a gente captura, logs convencionais do container, desse primeiro processo, da saída desse primeiro processo, acaba aqui em produção, a gente vai acabar tendo lá um npm run start prod, que vai ser o pd1 ali, e vai mandando para aquele arquivo de log. Mas em desenvolvimento, para ficar prático, o que a gente pode fazer? A gente vai rodar aqui o npm run start dev com essa instrução no final, que é um operador do bash do Linux, que eu estou pegando a saída desse comando e jogando para a barra proc1fd1.

**[08:31]** O que é exatamente isso aqui? Vocês já ouviram falar que tudo no Linux é um arquivo? Pois é. Ao invés de a gente ficar fazendo chamada de sistema para poder ficar vendo quais os processos que estão rodando na máquina, nós temos o barra proc, que é a montagem que o Linux faz. Essa montagem não significa que isso está sendo armazenado necessariamente fisicamente no disco. A montagem pode ser totalmente virtual. A gente já falou aqui de Temporary File System. Então, aqui no barra proc, eu tenho todas as pastas relativas aos processos que estão rodando. Eu tenho 1, 143, em relação ao PID.

**[09:17]** Então, se eu faço aqui um ls1, eu tenho informações sobre esse processo que está rodando no momento. E aí, o fd vai ser justamente o local que nós vamos ter as saídas. Então, no barra 1, que vai ser essa saída padrão. E ela está sendo escrita por um arquivo. Por isso que é melhor eu ter acesso a esse arquivo do que ficar fazendo chamadas de sistema que são bem mais impactantes. Tem muitas camadas envolvidas, utilizo mais recursos. Então, tudo que os processos vão fazendo vão ficando aqui nesses arquivos e você acessa eles de forma fácil. Então, o que a gente está fazendo aqui é pegando o resultado e jogando para a saída do processo número 1, que não tem nada, né?

**[10:11]** No final das contas, aqui está rodando só o teio menos f barra dar barra nu. Aí, aqui a gente não vai ver a saída do nest mais. Ao rodar novamente o nosso comando, olha só. Aí já vai ter ali as saídas do nest. Tem os caracteres aqui que não foram reconhecidos. Eles acabam tendo ali o escape e etc. Mas a questão é essa. Então, vai ser para a gente poder brincar de enviar logs lá para o Logstash. Nós vamos fazer esse comando aqui para o propósito de desenvolvimento. Mas se você estiver em produção, seja com Docker ou com Kubernetes, você não tem nem que fazer nada no container. Mas só para poder deixar claro para onde vão os logs do Docker, como funcionam as coisas. E é muito interessante esse...

**[10:57]** O Linux, no final das contas, que a gente está fazendo. O artifício do Linux para que a gente não fique tendo que rodar o startdev modificado ali, rodando diretamente no command do container. Maravilha, pessoal. Então, na próxima aula, a gente vai fazer essa configuração com o Filebit. Vamos seguir nossa saga. É isso aí. E até a próxima.

---

← [Sobre observabilidade, elastic stack e integração com o Nest.js](../m28-observabilidade/f344-m28-a01-sobre-observabilidade-elastic-stack-e-integracao.md) · [Integração do Elastic Stack com Nest.js](../m28-observabilidade/f344-m28-a03-integracao-do-elastic-stack-com-nest-js.md) →
