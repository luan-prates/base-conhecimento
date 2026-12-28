---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Introdução"
aula: 5
titulo: "Benchmarking - HTTP 1.1 vs HTTP 2"
duracao: "08:40"
status: transcrita
conteudo_id: 15696
video_id: "613d403b-f682-4c71-bbfa-ae6d7e348712"
temas: []
---

# Benchmarking - HTTP 1.1 vs HTTP 2

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Introdução](f407-m02-introducao.md)

← [HTTP 1.1 vs HTTP 2](../m02-introducao/f407-m02-a04-http-1-1-vs-http-2.md) · [Introdução](../m03-protocol-buffer/f407-m03-a01-introducao.md) →

## Transcrição

**[00:00]** Para que a gente não fique somente na teoria, eu preparei um benchmarking para nós compararmos o HTTP1 com o HTTP2. Para isso nós temos aqui uma aplicação web desenvolvida em .NET, que é o framework com o qual eu trabalho, mas poderia ser uma outra linguagem qualquer. Não se preocupe caso você não conheça o .NET, nunca tenha ouvido falar, porque é bem simples. Aqui eu estou configurando o meu web server para o ver na porta 5000, utilizar o HTTPS e utilizar as versões 1 e 2 do protocolo HTTP. Então a mesma aplicação, seja lá quantos endpoints eu tenha aqui, vai funcionar com o protocolo HTTP 1 e HTTP 2 sem nenhum problema e eu não preciso alterar mais nada. Aqui mais adiante eu tenho o meu endpoint, eu criei um único endpoint, que é o endpoint barra teste, que simplesmente retorna a response. Sempre que nós batermos aqui nesse path teste, eu vou retornar response.

**[00:54]** E esse response é um dicionário que possui 50 chaves valores, onde cada uma das chaves, cada um dos campos será field e o número de índice e o valor será value e o número do índice. Eu já tenho aqui o swagger da aplicação no meu navegador, eu vou executar esse endpoint, tryout, execute e aqui você pode observar que é o nosso dicionário em formato JSON. Então beleza, esse é o nosso setup, essa é a nossa API. E agora para nós testarmos, eu procurei aqui a ferramenta mais simples e a mais simples que eu pude encontrar foi o H2Load, que é uma ferramenta de benchmarking para o HTTP2, mas que funciona também para o HTTP1 1.1. Para que você baixe essa ferramenta, você precisa procurar aqui por NGHTTP2, que é uma biblioteca desenvolvida em C. baixe essa ferramenta, você precisa procurar aqui por NGHTTP2, que é uma biblioteca desenvolvida em C, procure aqui pelo projeto, caso você tenha curiosidade em conhecer mais das ferramentas aqui desse repositório, você pode também navegar até o site oficial e aqui você vai encontrar o link para download sem nenhum problema.

**[02:03]** Então vamos voltar aqui na documentação, e aqui nós temos a utilização básica, que é o seguinte, para nós utilizarmos o H2Load, nós vamos precisar informar o número total de requests que nós queremos executar, o número total de concurrent clients, de clientes concorrentes, ou nós podemos entender aqui esse concurrent clients como sendo o número total de conexões que nós teremos durante a execução dos testes. E por fim, nós temos aqui o max concurrent streams, que é o parâmetro M. Entenda esse cara aqui como sendo a quantidade de requests que nós vamos executar paralelamente, utilizando cada conexão. Paralelamente entre aspas, porque para o HTTP 1 nós temos aquelas limitações.

**[02:50]** Então eu disse para vocês que utilizando o protocolo HTTP 1 nós podemos enviar somente uma requisição por vez utilizando uma mesma conexão. Porém eu omiti para vocês uma certa técnica ou gambiarra chamada HTTP Pipeline. Dei uma pesquisada aí, mas eu simplesmente pesquisei aqui rapidamente e no Wikipedia nós temos aqui um exemplo do que é esse HTTP Pipeline, que nada mais é do que nós, ao invés de nós esperarmos a resposta de cada request para mandar o próximo request, nós mandamos todos eles de uma vez. Beleza, você pode então dizer, bom, então nós temos multiplexação no HTTP1. Acontece que não, por quê? Nós, as respostas, quando nós recebermos as respostas, elas estarão sempre em ordem.

**[03:40]** Isso significa que se nós tivermos aqui a primeira requisição demorando 5 segundos para ser executada e a segunda demorando somente 50 milissegundos, essa de 50 milissegundos vai esperar que a primeira requisição de 5 segundos seja processada, seja retornada e então o server vai mandar aí a segunda requisição e então a terceira. Então nós temos como se fosse uma fila, não é possível que as respostas sejam enviadas fora de ordem à medida que elas sejam executadas. Isso vai acontecer de fato no HTTP 2, onde não importa a ordem de execução, aquela que for processada primeiramente será retornada e nós não teremos nenhum problema com isso. Nós temos diversas limitações com esse HTTP Pipeline. Como eu disse, parece bastante uma gambiarra.

**[04:34]** Alguns navegadores tentaram implementar, mas aconteceu aí vários bugs, vários problemas, existem várias limitações. Então, acabou que a maioria desses navegadores já não tem o HTTP Pipeline mais habilitado. Então vamos voltar aqui, aqui nessa ferramenta H2 Load, nós podemos então habilitar esse HTTP Pipeline para o HTTP 1, quando é HTTP 2, nós já temos a multiplexação que já faz esse concurrent streams. Beleza, vamos aqui então agora de fato para o nosso teste. Eu já tenho o meu teste preparado. Nós temos aqui o H2 load, onde eu vou enviar 1 milhão de requisições, temos aqui o parâmetro n, 1 milhão de requisições. Nós teremos 10 conexões totais ao máximo e nós teremos aqui 5 requests paralelos em cada uma das nossas conexões.

**[05:30]** Eu coloquei aqui também um outro parâmetro que é a quantidade de threads que nós teremos disparando essas requisições e esse aqui é o parâmetro de rate, indica a quantidade de conexões que nós vamos criar através do tempo. Então a cada unidade de tempo nós teremos duas novas conexões. Essa unidade de tempo vai depender aqui da implementação, mas não interessa. O que interessa é que nós teremos as conexões sendo criadas de forma gradual, duas por vez. Por fim, nós estamos colocando aqui o nosso protocolo, que é o protocolo HTTP1, indicado por traço, traço, H1, e o nosso endpoint, e agora eu vou executar. Vamos aguardar aqui alguns instantes. Todos os nossos clientes já iniciaram, e nós já temos aqui o nosso resultado.

**[06:20]** Nós podemos observar que todas as 1 milhão de requisições foram bem sucedidas e nós temos algumas informações interessantes. Nós temos, por exemplo, a quantidade de dados enviados ou a quantidade de dados enviada. Nós temos 1.06 GB, nós temos aqui 107 MB somente de headers e ele mostra aqui também a quantidade somente de data. Nós vamos dar uma olhada aqui em requisições por segundo, que é o que mais nos interessa, e nós temos aqui que a média é 17.541 requisições por segundo utilizando o HTTP 1. Agora nós vamos verificar como que é a nossa performance utilizando o HTTP 2, e para isso, basta nós removermos esse parâmetro aqui, traço, traço, H1.

**[07:12]** Vamos removê-lo, todos os demais parâmetros permanecem o mesmo, os mesmos, a aplicação é a mesma sendo executada, já temos aqui todos os nossos clients iniciados, e agora nós já temos aqui o nosso resultado, e você pode observar aqui que o nosso tráfego é um pouquinho menor, nós temos 957 MB, mas o que realmente chama atenção são os headers, nós temos agora somente 3 MB, 3 MB em comparação com 107 MB, nós estamos aqui economizando 95,96 por cento de espaço e isso por conta do nosso ou por conta daquele algoritmo de compressão o hpq conforme expliquei na aula anterior e aqui nós temos um resultado em relação à quantidade de regressões por segundo nós temos aqui 20.761 contra 17.541.

**[08:05]** Então já deu para nós termos uma noção que de fato o HTTP2 é mais performático, nos oferece várias vantagens, eu não testei todos os aspectos, não testei aqui por exemplo a questão do server push, nós estamos testando localmente, nós estamos considerando a comunicação entre duas máquinas, a comunicação entre duas máquinas, numa rede que pode ter uma latência maior, mas somente com a compressão do cabeçalho, formato binário, nós já temos aqui, e também a multiplexação, nós já temos aqui um resultado bem interessante. Eu espero que você tenha gostado dessa aula, vejo você na nossa próxima aula.

---

← [HTTP 1.1 vs HTTP 2](../m02-introducao/f407-m02-a04-http-1-1-vs-http-2.md) · [Introdução](../m03-protocol-buffer/f407-m03-a01-introducao.md) →
