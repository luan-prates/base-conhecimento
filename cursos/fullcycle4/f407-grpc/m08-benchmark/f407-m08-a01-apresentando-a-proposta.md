---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Benchmark"
aula: 1
titulo: "Apresentando a proposta"
duracao: "06:22"
status: transcrita
conteudo_id: 15823
video_id: "adcd81bd-ab5d-4d2e-938d-a870e77ca510"
temas: []
---

# Apresentando a proposta

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Benchmark](f407-m08-benchmark.md)

← [Interceptors - Client side](../m07-interceptors/f407-m07-a03-interceptors-client-side.md) · [API Rest](../m08-benchmark/f407-m08-a02-api-rest.md) →

## Transcrição

**[00:00]** Pessoal, no início do curso eu apresentei para vocês um benchmark comparando o HTTP versão 1 com o HTTP versão 2. E agora que nós já sabemos como trabalhar com o gRPC, eu achei que seria uma boa ideia nós criarmos um benchmark comparando duas aplicações se comunicando utilizando uma API REST com outras duas aplicações se comunicando, mas agora utilizando um serviço de RPC. É claro que não é minha ideia criar aqui o benchmark definitivo, que vai se aplicar para qualquer cenário, porque cada cenário é um cenário, nós precisamos ali levar em conta diversos fatores que vão se alterar de cenário para cenário, tá? Então, não é sempre, não é para qualquer aplicação que nós teremos os mesmos resultados que nós vamos alcançar aqui com este benchmark que eu iria apresentar para vocês tá bom então levem isso em consideração até porque vai depender do tamanho do payload que nós estamos trocando ali entre as duas aplicações vai depender se nós podemos utilizar batchs, se nós podemos trabalhar com stream ou não, então são vários fatores que devem ser levados em consideração.

**[01:08]** A ideia é que você utilize esse exemplo, utilize essas aplicações que eu vou apresentar para vocês, vão estar, claro, disponíveis lá no nosso repositório, para que você, dependendo do cenário que você tiver, se você estiver em dúvida entre utilizar gRPC ou API REST, você se baseie nesses exemplos, crie o seu próprio benchmark, então faça uma escolha baseada em métricas, baseada em evidências, certo? Dito isso, vou apresentar aqui para vocês o cenário no qual eu me baseei para criar essas aplicações. Então vamos lá. O cenário aqui é a transmissão de dados de sensores. Então imagina que nós tenhamos vários sensores espalhados por uma vasta região e esses sensores estão coletando informações como, por exemplo, de temperatura ou informações de pressão, informações de umidade.

**[02:06]** Nós vamos ter também o ID do sensor e vamos ter o ID da região. E essas informações estão sendo enviadas de forma contínua por esses sensores. Então nós temos muitas informações sendo enviadas, nós temos uma troca bem grande de informações e nós precisamos transmitir isso de um client para um server. É claro que nós podemos fazer isso utilizando uma API REST, então nós podemos definir o endpoint onde nós vamos receber todas essas informações. E a ideia aqui é que a gente retorne também a média desses dados aqui, a média de temperatura, pressão e umidade coletados até aquele momento. média de temperatura, pressão e umidade, coletados até aquele momento. Então, a cada mensagem que nós recebermos, nós vamos retornar a média coletada até aquele momento.

**[02:51]** Para isso, nós vamos criar um ABI REST, como eu disse que é possível criar, claro, não tem nenhuma restrição aqui, onde nós vamos receber todas essas informações. Não vamos trabalhar com batches, não vamos trabalhar aqui com um array dessas informações, nós vamos receber uma mensagem por vez, porque nós estamos considerando aqui o cenário mais simples possível, assim como nós vamos também considerar o cenário mais simples possível do lado do gRPC. Então para a nossa API REST nós vamos receber essa mensagem em JSON com essas informações e vamos retornar a média. Não vamos persistir em nenhum lugar, em banco de dados, em arquivo, nem nada. Vamos simplesmente coletar essas informações, salvar a média até aquele momento, salvar o total de mensagens que nós recebemos até aquele momento, para que então a gente envie a resposta correta.

**[03:40]** Do lado do gRPC, nós teremos exatamente a mesma lógica, porém nós iremos utilizar stream. Então, como a única chamada, nós iremos trocar todas as mensagens que nós precisamos, sem precisar estabelecer uma segunda chamada. Certo? Então, essa daqui é a proposta. Como eu disse, varia de acordo com o cenário. Se nós, por exemplo, fossemos criar um batch dessas mensagens, a nossa API REST, por exemplo, fosse receber 100 mensagens a cada requisição, claro que nós teríamos um resultado diferente, nós seríamos mais performáticos. Se nós criássemos várias conexões paralelas, trabalhando aqui com a nossa API REST, nós também provavelmente seríamos mais performáticos, porém nós estamos sempre adicionando complexidades.

**[04:27]** Nós não faremos isso do lado do gRPC, nós iremos trabalhar da forma mais simples e nós não iremos também adicionar complexidade do lado da nossa API REST. Vamos trabalhar na sua forma mais simples. Certo? Então, esse daqui é o cenário. Para nós compararmos, nós vamos coletar algumas métricas, claro. Nós precisamos aqui do tempo de execução, nós vamos verificar ali, por exemplo, para 100 mil mensagens, qual é o tempo que nós demoramos para transmitir essas mensagens utilizando uma API REST e o tempo que nós demoramos utilizando o nosso serviço de RPC. Nós seremos capazes de calcular com isso o throughput, então quantas mensagens por segundo são trocadas entre as nossas aplicações em cada cenário. Nós iremos também verificar o tamanho dos dados enviados e recebidos, então nós vamos calcular quantos bytes nós estamos enviando e recebendo nos dois cenários e vamos também coletar algumas métricas de memória.

**[05:23]** Beleza? coletar algumas métricas de memória. Beleza? Então, esse daqui é o cenário, é assim que nós vamos comparar essas duas aplicações. Eu já criei, na verdade, tanto o client como o server para a nossa API REST e o client e o server do nosso serviço de RPC. Eu vou simplesmente repassar com vocês aqui a aplicação que eu criei e mostrar para vocês aquilo que eu desenvolvi, até porque vocês já sabem como trabalhar com gRPC já sabem como trabalhar com APIs REST eu criei o server utilizando Node, então vamos continuar utilizando Node, porém agora do lado do server, diferente do que nós fizemos até agora, onde nós utilizamos o Node do lado do client e para o client nós vamos utilizar o. É uma linguagem que nós ainda não utilizamos, porém é uma linguagem que vem sendo muito utilizada, por isso eu achei interessante nós trazermos também um exemplo em Python.

**[06:14]** Beleza? Porém, a apresentação dessas aplicações eu vou deixar para a próxima aula. Eu espero que você esteja animado e vejo você na nossa próxima aula.

---

← [Interceptors - Client side](../m07-interceptors/f407-m07-a03-interceptors-client-side.md) · [API Rest](../m08-benchmark/f407-m08-a02-api-rest.md) →
