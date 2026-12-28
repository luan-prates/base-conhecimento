---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testes avançados: Padrões, tipos e ferramentas"
modulo: "Benchmarking"
aula: 3
titulo: "Benchmarking com h2load"
duracao: "07:54"
status: transcrita
conteudo_id: 16283
video_id: "f636ecc6-a3fb-46c1-8923-b5805ef62aea"
temas: []
---

# Benchmarking com h2load

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testes avançados: Padrões, tipos e ferramentas](../f411-testes-avancados-padroes-tipos-e-ferramentas.md) › [Benchmarking](f411-m07-benchmarking.md)

← [Benchmarking com k6](../m07-benchmarking/f411-m07-a02-benchmarking-com-k6.md) · [Microbenchmark](../m07-benchmarking/f411-m07-a04-microbenchmark.md) →

## Transcrição

**[00:00]** Pessoal, para o nosso benchmarking entre HTTP 1 e HTTP 2, nós iremos utilizar o H2Load, que é uma ferramenta que faz parte de uma lib chamada NGHTTP2. Vou deixar que você procure informações sobre essa lib, que você dê uma conferida no GitHub desse projeto, porque é bem interessante, e que você também procure as informações de download e instalação. Nessa aula, nós já vamos partir direto para a prática, tá? Essa ferramenta, ela suporta tanto o HTTP versão 2, como vocês podem observar aqui, mas também funciona para o HTTP versão 1, certo? E tem suporte também para SSL e TLS. Então vamos lá, vou abrir aqui o terminal, para nós executarmos o nosso teste basta nós digitarmos h2load, que é o comando que nós vamos executar. Aqui nós podemos testar de duas formas. Nós podemos especificar uma quantidade de requisições utilizando o parâmetro "-n". Nós poderíamos aqui colocar, por exemplo, "-n", e 30 mil. O h2load, então, executaria 30 mil requisições.

**[00:58]** Ou, então, nós podemos passar um tempo de duração. Aqui eu vou colocar 30 segundos para o nosso teste, tá? Então parâmetro menos D, o D maiúsculo e colocamos aqui o tempo de duração de execução do teste. Nós podemos também especificar um tempo de warm-up ou um tempo de aquecimento. Então nós vamos colocar aqui o warm-up time e nós podemos colocar 5 segundos, por exemplo. O H2Load então vai enviar requisições durante esses 5 segundos, porém não vai computar as métricas. Dessa forma nós temos ali o tempo de inicialização da nossa aplicação, que não vai afetar diretamente as nossas métricas. Outro parâmetro muito importante é a quantidade de conexões que serão utilizadas ou de clients. Nós vamos utilizar aqui nesse exemplo somente 5 conexões. Nós vamos utilizar aqui nesse exemplo somente cinco conexões.

**[01:53]** Nós podemos aqui então passar a nossa URL, HTTPS, localhost, a porta que é 5001. Podemos passar aqui orders e um customer ID. A questão é que nós não queremos fazer o nosso teste sempre utilizando esse mesmo Customer ID nós queremos na verdade utilizar vários Customer IDs diferentes no decorrer dos nossos testes para esse caso nós precisamos especificar aqui na verdade o parâmetro i, onde nós vamos informar o path de um arquivo que possui as rotas que nós iremos chamar nesse caso eu já tenho o arquivo requests.txt opaxt é ponto né beleza request.txt então vamos dar uma olhada nesse arquivo é o arquivo que eu já havia criado anteriormente tá e basicamente possui aqui as nossas rotas então nós temos aqui local roxo 5.001 orders customer ID 1 2 e assim por diante eu criei aqui 500 500 chamadas, 500 URIs para serem utilizadas.

**[02:48]** Depois que finalizar essas 500 URIs, o H2Load é responsável por começar novamente, então nós não precisamos nos preocupar caso não haja URIs suficientes aqui dentro. Beleza, então passei aqui o caminho do arquivo Eu utilizei um script bash mesmo Para gerar esse arquivo Requests.txt É bem tranquilo E depois disso nós podemos especificar o seguinte Nós podemos aqui especificar O protocolo Eu vou testar primeiro O protocolo HTTP versão 1 Basta colocar "-h1", e eu vou colocar outra coisa aqui também, que é a quantidade de threads, tá? Nós podemos especificar quantas threads nós queremos que o H2Load utilize e a quantidade máxima, tá, de threads que o H2Load pode utilizar. Então, vou colocar aqui 5, uma thread pra cada uma das nossas conexões.

**[03:45]** Então vamos executar aqui, todos os nossos clients já foram iniciados, as nossas conexões, observe que foram 5, e aqui ele mostra também que o nosso tempo de warmup já finalizou para cada uma das nossas threads. Execução finalizada, e agora nós temos aqui algumas métricas interessantes. Nós vamos na verdade olhar mais essa métrica de requisições por segundo que indica o throughput da nossa aplicação. O que nos interessa mais aqui é a mediana. Observe que nós temos 390.12 requisições por segundo. Esse é o throughput que a nossa aplicação teve nesses 30 segundos de teste. Agora nós vamos executar o mesmo teste utilizando o protocolo HTTP versão 2. Para isso, basta nós removermos essa flag aqui de HTTP 1, porque por padrão H2Load eu vou utilizar o HTTP versão 2.

**[04:37]** A questão é que agora nós temos um parâmetro bem interessante, tá? Que é o parâmetro "-m". Esse "-m", indica a quantidade máxima de requisições que serão enviadas de forma simultânea em uma mesma conexão o que é chamado de multiplexação que eu citei na aula anterior então no http versão 2 nós temos a funcionalidade ou a opção de utilizar multiplexação dessa forma nós conseguimos economizar recursos e conseguimos também ser mais eficientes. Eu vou manter aqui a mesma quantidade de conexões, observe aqui 5 conexões, porém agora em cada uma dessas conexões o H2Load, ele pode fazer até 10 chamadas simultâneas, tá? Ele nunca fará mais do que 10 chamadas, mas eventualmente ele pode executar menos do que 10 chamadas simultâneas, tá? Ele vai tentar ali executar menos do que 10 chamadas simultâneas, ele vai tentar ali executar no máximo essas 10 requisições para cada conexão. E nós veremos agora então se o nosso resultado será um pouco diferente daquele que nós visualizamos. O nosso resultado com a HTTP versão 1 foi 390.12, mediana.

**[05:44]** Execução finalizada e nós temos aqui o nosso resultado. 946.86 requisições por segundo na média, considerando a mediana. Observe também que nós temos aqui uma economia de espaço, uma economia de dados que foram transferidos. 95.93% de economia. Observe aqui que nós tivemos 644 KB de headers, enquanto para a versão 1 do HTTP2 oferece essas melhorias de eficiência, de desempenho através de multiplexação.

**[06:34]** Não leve tanto em consideração esse valor, essa proporção que eu alcancei aqui nesse teste, porque eu estou utilizando um teste ou fazendo um teste local. A minha aplicação está executando aqui na minha própria máquina, então nós temos uma latência que ela é desprezível, que não faz muito sentido nós levarmos em conta. Porém, quando você executa em duas máquinas diferentes, quando essa comunicação de fato entre duas máquinas através da rede, com certeza esse valor aqui será bem diferente, haverá uma discrepância maior. O nosso propósito aqui é te mostrar como utilizar essa ferramenta, te mostrar esses fatores aí que diferenciam o HTTP 1 do HTTP 2, até porque o nosso foco também é maior em aplicações web, né? A maioria das pessoas que estão aqui estão aprendendo mais o desenvolvimento de aplicações web, por isso que nós estamos abordando mais esse conteúdo.

**[07:26]** Certo? Eu espero então que você tenha gostado, essa é uma ferramenta bem simples, você viu aqui que nós temos poucas métricas, mas para situações ou para cenários em que não há necessidade de tantas métricas, não há tanta customização, você não precisa de algo tão detalhado, é legal aprender uma ferramenta como essa tá você consegue executar um teste de carga fazer um benchmarking de uma forma muito simples muito rápido é muito eficiente utilizando h2o de vejo você na nossa próxima aula

---

← [Benchmarking com k6](../m07-benchmarking/f411-m07-a02-benchmarking-com-k6.md) · [Microbenchmark](../m07-benchmarking/f411-m07-a04-microbenchmark.md) →
