---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração Contínua"
aula: 5
titulo: "Criando docker compose para o CI"
duracao: "15:15"
status: transcrita
conteudo_id: 12223
video_id: "7dbee377-463e-4714-818c-b44aaa5bfaf7"
temas: []
---

# Criando docker compose para o CI

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração Contínua](f344-m29-integracao-continua.md)

← [Criando imagem para produção](../m29-integracao-continua/f344-m29-a04-criando-imagem-para-producao.md) · [Montagem do CI com Gihtub Action parte 1](../m29-integracao-continua/f344-m29-a06-montagem-do-ci-com-gihtub-action-parte-1.md) →

## Transcrição

**[00:00]** Saudades, beleza? Continuamos a nossa saga aqui no nosso CodeFlix, nosso diminuído catálogo. Na última aula nós criamos então a nossa imagem de produção, ela ficou o máximo otimizada ali possível com aquela versão do Debian ali que já tinha 245 megas e acrescentou apenas 70 megas. A nossa aplicação mesmo está muito otimizada, tá? Então, para que a gente possa até mesmo rodar localmente e também usar essa imagem para poder rodar os testes e rodar todo o ambiente que a gente precisa lá para poder validar a imagem, nós vamos precisar de um Docker Compose para isso, né? Porque eu vou precisar levantar mais QL, RAPTMQ, depois a gente precisa de outras coisas. Então, é necessário o Docker Compose para poder orquestrar esses containers e é o que a gente vai fazer nessa aula. Então, bora aqui para o VS Code.

**[00:55]** Eu vou duplicar, acho que duplicar esse de Debian aqui já vai ser interessante. Então, vou colocar aqui um Docker Compose CI e aqui nós vamos fazer, então, um build, não é mais de ponto, o contexto vai ser ponto, mas o arquivo é um docker file.prod. Comand eu não preciso, que já está definido lá o tail-s-dev-null, a porta 3000 continua, aqui volume eu não tenho mais, porque a gente está focado mesmo ali na versão de produção. Posso deixar essa cópia aqui do timezone-local-time, que é interessante para evitar problemas. Esse extra-hosts, vou deixar, mas não era necessário também.

**[02:07]** A princípio é isso aqui. Sobre o banco de dados, a gente quer pegar aqui uma versão com o temp-filesystem, muito importante, eu não vou usar volumes, isso aqui vai acelerar os nossos testes, como já foi explicado aqui no curso. E para o caso do ReptMQ, vai ser essa mesma coisa, porém, a gente vai utilizar o temp-filesystem também, apontando para a barra var lib-reptmq, isso também para poder dar mais uma acelerada ali no ReptMQ, é uma ferramenta leve, que vai rodar ali totalmente em memória, toda a escrita que ele precisar fazer, vai acabar sendo na memória, tá? Show de bola! Aí pessoal, para a gente poder, de fato, testar isso aqui, vai precisar ser definido um volume, que eu vou colocar aqui, que vai ser o .env, apontando para...

**[03:16]** Aí que está o ponto aqui, acho que, vou colocar na pasta correta, não vai ter problema, barra-node e barra-env, tá? Se a gente não tiver os envs lá dentro, aqui, pelo menos, para poder colocar as variáveis de ambiente, vai dar muito trabalho para poder brincar, né? Então, esse aqui é o ambiente mínimo que a gente precisa. Então, vamos fazer o seguinte agora, docker-compose-f, docker-compose.ci.yaml, up. Deixa eu até fazer a dal, sei lá se eu tenho alguma versão aqui, e eu quero matar todos os containers, não tem nada, né? Então, vou fazer aqui um up, deixa ele iniciar, ali, todos os containers, irapt-mq, banco de dados, tudo iniciado em memória. Então, meu VS Code bugou aqui, como é que eu abro um novo terminal? Voltou aqui, deixa eu...

**[04:28]** Está totalmente bugado. Deixa eu tentar abrir um novo aqui, e aí eu excluo esse. Então, a gente pode acessar aqui o app, bash, na verdade, o problema disso aqui é porque ele está pegando os shell, por causa que o container tem o mesmo nome, vamos fazer o seguinte aqui, eu tenho que forçar o rebuild, vai ter somente o bash lá, né? Então, vamos colocar aqui mesmo, --build, agora ele está recriando lá o app.

**[05:23]** E ele está achando, por conta de alguma coisa, tem algum módulo aqui que é o chains que está sendo usado nos builders, né? Tem uma coisa que a gente vai ter que mudar aqui, pessoal, que vai ser o chains. Eu coloquei ele como desenvolvimento, na verdade, eu não posso fazer isso aqui, não. Vamos fazer o seguinte aqui, pera aí.

**[06:17]** Vou fazer um app-build, aí eu vou ter que entrar no container, lembre-se sempre de fazer as coisas dentro do container, aí aqui eu vou fazer um uninstall do chains, que é justamente a questão do Terceira Builder, a gente está importando aqui o chains, ele está sendo usado aqui. A gente teria outras estratégias para poder não usar ele em produção, mas aí a gente pode ver isso aqui depois, questão que no momento a gente tem que instalar como dependência de desenvolvimento.

**[07:22]** Beleza, então eu fiz essa mudança aqui, tem que fazer essa mudança lá dentro do container, por questão de segurança, agora está ali. Então, eu vou parar isso aqui, tem que parar todos os containers, eu vou rodar sempre com o "--build", para poder forçar a criação ali, porque eu tenho um container com o mesmo nome. Então, aqui vem o "-f", agora ele vai fazer o processo de novo. Terminou de subir todos os containers, mas o que me interessa aqui é exatamente os logs do app, então vamos subindo aqui, o app aqui tem 539 mil logs, vamos ver o que ele deu de zika aqui, o que ele está tentando subir, coloquei aqui o container, assim, está correto porque na hora que ele for tentar subir o container, ele está justamente rodando o start project aqui, né?

**[09:03]** A gente pode até colocar uma dependência que depende do DB e do ReptMQ, daria para poder trabalhar com o health check aqui para poder melhorar isso, então aparentemente aqui já deu certo. Olha só, porque eu estou copiando o env que eu tenho aqui, então, ele já conseguiu conectar ali no ReptMQ, subiu tudo bonitinho, subiu tudo bonitinho, então, estamos aí com a nossa versão de produção funcionando, vamos dar uma testada aqui na API, não estou interessado muito em sucesso, só quero ver se dá ok, até para ter sucesso aqui no barra categories, o problema acaba sendo o token, né?

**[10:00]** Mas apesar que eu acho que o token vai pegar o env, então, a princípio, deveria funcionar, mas isso aqui é detalhe de variável de ambiente, provavelmente está tendo discrepância aqui entre o meu token gerado e a chave que está aqui, pública, né? Mas a minha aplicação já está funcionando, na verdade, até lembrei o porquê, porque já passou o meu token que está expirado, posso deixar rodando aqui, mas o que eu posso fazer, como eu tenho o node aqui na minha máquina, aqui sim eu posso usar o node da minha máquina, para não perder o costume, pegar esse novo token aqui, e eu vou colocar aqui nessa variável.

**[11:12]** Então, vamos fazer aqui a... isso já subiu? Não. Perdeu o erro para conectar no ReactMQ? Vamos ver se os containers estão de pé. Perdeu o status, está up, está up. Aí aqui, a gente pode fazer um...

**[12:01]** isso aqui é uma estratégia muito comum, um restart on failure. Quando... como eu não coloquei um health check ainda, que é uma informação que serve para poder ver se o ReactMQ e o MySQL estão saudáveis, mas não sou obrigado a colocar, ele vai reiniciar quando falhar. E aí, o nest já... o container vai ficar reiniciando eternamente. Então, agora a minha aplicação está de pé. Então, agora quando eu fizer aqui uma requisição para categoria, eu não criei o banco de dados.

**[12:49]** Tem que rodar aqui um comando de... eu poderia rodar o comando de migração. Então, vamos fazer um docker composes f exec ap bash Eu poderia rodar aqui o npm migrate js, né? Que está assim. É um js mesmo. Faço aqui o up. Ele vai rodar as migrações. Pronto. Então, agora tá aí. Eu posso criar uma categoria também. Vamos só criar uma categoria para download phantomware.

**[13:37]** Para download phantomware. Passando aqui o token, eu devo ser possível de criar uma categoria. Então, eu vou criar a categoria com essa versão aqui de produção. Tá aí. Minha aplicação totalmente funcionando. E tem uma coisa que... até eu percebi aqui que ele está rodando com os logs bonitinhos, né? Porque... a gente não está com o node env production aqui. Vamos fazer assim, ó. print env print env get node env Aí não tem.

**[14:24]** Então, a gente poderia colocar na execução que está acontecendo que a gente acabou colocando aqui ou não. Ah, a gente não colocou. Então, tem uma coisa que está faltando aqui. Estava estranhando. Node env production. Então, o que vai acontecer? Agora, na hora que a gente rodar de novo deixa ele recriar. Ele vai rodar lá sem aqueles logs. Coloridos. Aí, tá vendo? Sem os logs coloridos. Versão aí de produção. Maravilha, pessoal. Então, fechamos essa parte. Na próxima aula, nós vamos começar o nosso CI.

**[15:11]** É isso aí. E até a próxima.

---

← [Criando imagem para produção](../m29-integracao-continua/f344-m29-a04-criando-imagem-para-producao.md) · [Montagem do CI com Gihtub Action parte 1](../m29-integracao-continua/f344-m29-a06-montagem-do-ci-com-gihtub-action-parte-1.md) →
