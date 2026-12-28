---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Configurando API HTTP"
aula: 2
titulo: "Executando o servidor HTTP com Docker"
duracao: "05:22"
status: transcrita
conteudo_id: 14952
video_id: "b67d95b0-7240-4e76-8c2d-b938aa0dd760"
temas: []
---

# Executando o servidor HTTP com Docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Configurando API HTTP](f342-m07-configurando-api-http.md)

← [Configurando nossa API HTTP](../m07-configurando-api-http/f342-m07-a01-configurando-nossa-api-http.md) · [Rota categories](../m07-configurando-api-http/f342-m07-a03-rota-categories.md) →

## Transcrição

**[00:00]** Agora pessoal, eu gostaria de executar esse nosso FastAPI através do Docker também. Então para isso, mais uma vez, vamos abrir o nosso Docker Compose. E eu já tenho até aqui copiado, deixa eu colar aqui, um outro serviço. Tá bom? Então lembrando, esse serviço é só para rodar os testes. E a gente vai ter um outro serviço aqui para rodar a nossa aplicação, o nosso servidor HTTP do FastAPI. Então você vai ver que ele vai ter bastante coisa parecida com os nossos testes. Aqui ele tem, por exemplo, a build, que vai utilizar o nosso mesmo Dockerfile, container name, host name, os mesmos environments. A diferença é que agora eu passo o Elasticsearch host e não o teste, a nossa variável de ambiente, e vai apontar para o nosso Elasticsearch de verdade, e mais uma vez perceba o nosso hostname, tá bom? Aí a porta que a gente está expondo, tanto para o nosso host quanto a porta do nosso container, e o comando que eu quero executar quando eu subir esse container, tá bom?

**[00:52]** Se você entende um pouco mais de Docker, é claro que você pode criar comandos aqui que variam, se for um ambiente de desenvolvimento, um ambiente de produção, coisa do tipo. Aqui para facilitar a nossa vida, eu vou só deixar esse comando de desenvolvimento mesmo, beleza? Então mais para frente, quando tiver alguma coisa específica de Docker para produção, fazer o deploy na nuvem e tudo mais, a gente pode ajustar isso. E aqui eu coloco que a única dependência dele é o Elasticsearch. E olha que interessante, apesar da gente ter toda aquela infraestrutura do nosso diagrama C4, com Kafka, Connect, Debian, tudo mais, o MySQL, cada componente tem a sua dependência bem definida. O nosso FastAPI, a nossa API, ela só se importa com o Elasticsearch. Como esse Elasticsearch está sendo populado, não é problema da nossa API. Isso acontece através lá do SYNC, ou poderia acontecer, digamos, manualmente, ou de várias outras maneiras que você pode definir na sua solução de arquitetura.

**[01:42]** Tudo bem? definir na sua solução de arquitetura. Então perceba que a gente tem aqui uma dependência só da Elasticsearch, que é só o banco que tem que estar rodando, não todos aqueles outros serviços. E eu criei aqui um health check, e o meu health check vai ser basicamente um CURL nessa rota aqui, ó, barra health check. Então é claro que a gente pode simplesmente fazer essa rota também aqui. Vamos criar uma rota aqui de health check app.get barra health check Ok? E ela pode simplesmente retornar status ok, retornar o que importa é que seja uma resposta válida, digamos assim. Então pra gente a gente só tem um health check pra dizer que a nossa aplicação está funcionando como esperado ou seja, o nosso app aqui, FastAPI, começou a rodar É claro que numa aplicação mais elaborada, esse Health Check pode fazer outras coisas. Pode verificar o status do banco de dados, pode verificar se consegue se conectar no banco de dados, pode verificar se consegue fazer uma requisição externa.

**[02:33]** Enfim, aqui a gente está optando por simplicidade, mas eu acho legal você sempre entender esses conceitos, principalmente quando a gente tem essa orquestração de vários serviços, entender a gente tem essa orquestração de vários serviços, entender como a gente sabe quando o serviço está realmente rodando. Então, no nosso caso, o nosso FastAPI está rodando quando esse health check está funcionando. Beleza? Então, agora que a gente tem o nosso Docker definido, deixa eu abrir um outro terminal aqui. A gente adicionou, só para confirmar, adicionamos o nosso Dockerfile. Ah, faltou uma coisa. Faltou adicionar o FastAPI nos nossos requirements. Lembra que a gente copia os requirements para dentro? Então, na verdade, ele já está até aqui. FastAPI. Estava até errado. Vou deixar aqui o standard. Ok? E agora a gente pode rodar um Docker Compose Build.

**[03:19]** Ele vai literalmente buildar a imagem que ele encontrou aqui. Nossa, olha só, você vai ver que ele está realmente fazendo aqueles comandos que estão definidos no nosso Dockerfile, mas agora para o FastAPI, ele até encontrou olha, ele está usando o cacheado tanto dos requirements, isso aqui, vai rodar agora o pip install e por fim das contas, copiar os nossos arquivos e exportar a imagem, agora que a gente tem a imagem, tá tudo certinho, a gente pode efetivamente rodar também o nosso docker-compose-up-fast-api. Se eu não me engano, o up por padrão já ia fazer o build também, tá? Não tem problema nenhum, acabei fazendo o build manual aqui, mas o que importa é quando você faça o up agora fast-api, você vai ver que ele tá verificando o container Elasticsearch e recriando ele. E agora o container FastAPI.

**[04:08]** E vamos ver se ele realmente está rodando. DockerCompose. FastAPI ainda não está rodando aqui. Vamos ver. Ah, já sei. Eu acho que é porque como eu tenho essa porta sendo utilizada, ele vai dar um erro. Deixa eu parar o meu terminal aqui que estava rodando FastAPI na minha máquina host. E vamos rodar novamente aqui utilizando o docker compose Ok peraí vamos parar aqui tá demorando um pouquinho assim que parar a gente volta Ok voltamos aqui agora eu vou dar um docker compose up fast api e agora eu espero ah perfeito agora sim ó ele conseguiu fazer o atete naquele container do fast api e você vai ver que executou exatamente a mesma coisa que a gente tinha quando rodou é Agora eu espero... Ah, perfeito. Agora sim, ele conseguiu fazer o attach naquele container do FastAPI. E você vai ver que executou exatamente a mesma coisa que a gente tinha quando rodou através da nossa máquina host, que a gente chama Bare Metal. Eu sempre esqueço como que se fala quando você está rodando uma aplicação na sua própria máquina.

**[05:01]** Mas a diferença é, claro, que o log está vindo do nosso container FastAPI. Mas continua funcionando da mesma maneira. Se a gente abrir aqui o navegador e der um reload em localhost 8000, você vai ver que a gente consegue listar as nossas categorias, perfeito? Então, com isso, a gente consegue agora rodar a nossa aplicação toda através do Docker, seja os nossos testes ou seja o nosso próprio servidor HTTP.

---

← [Configurando nossa API HTTP](../m07-configurando-api-http/f342-m07-a01-configurando-nossa-api-http.md) · [Rota categories](../m07-configurando-api-http/f342-m07-a03-rota-categories.md) →
