---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Benchmark"
aula: 4
titulo: "Resultado do Benchmark"
duracao: "08:05"
status: transcrita
conteudo_id: 15826
video_id: "a9fc93a2-b783-422e-b24b-a4f3f995d788"
temas: []
---

# Resultado do Benchmark

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Benchmark](f407-m08-benchmark.md)

← [gRPC](../m08-benchmark/f407-m08-a03-grpc.md)

## Transcrição

**[00:00]** Bom, então agora nós iremos executar os nossos testes. Vamos começar com a nossa aplicação REST. Portanto, eu já estou aqui com dois terminais abertos e eu vou agora do lado esquerdo acessar o nosso diretório de server e vou iniciar aqui o nosso server com load server.js. E agora eu vou executar o nosso client. Então, vamos navegar até client, cd client. Nós vamos executar a nossa aplicação Python, chamando aqui Python 3 main.py. E beleza, temos aqui já a nossa aplicação sendo executada, eu vou simplesmente redimensionar aqui para ficar um pouco mais fácil de nós vermos a nossa aplicação do lado do client sendo executada, tá? Aqui do lado do server nós não temos nenhum log, porque nós vamos logar as estatísticas somente quando nós enviarmos as 100 mil mensagens, quando nós finalizarmos o envio das 100 mil mensagens.

**[00:53]** Eu vou pausar a aula enquanto nós aguardamos que seja finalizado aqui o processo. Aqui está, execução finalizada. O tempo total foi aproximadamente 3 minutos, ou seja, 182 segundos. Com isso, nós temos um throughput de aproximadamente 546 mensagens por segundo. Então, nós enviamos 546 requisições por segundo na média. A quantidade de bytes enviados foi 22 bytes aproximadamente, 22.5 bytes recebidos, 14.8. 22 bytes aproximadamente, 22.5 bytes recebidos, 14.8. O nosso consumo médio de memória gerou em torno dos 26 MB. Nós tivemos um pico de memória de 31.81 MB. E temos aqui algumas estatísticas, melhor dizendo, do Garbage Collector. Tivemos 18 coletas acontecendo aqui na geração 1. Então lá no Node eu expliquei para vocês a parte de kind, aqui nós temos gerações em Python, mas basicamente as gerações menores, geração 1 é aquela que é mais eficiente, porque ela coleta somente os objetos mais recentes, então as coletas acontecem de forma mais frequente também. Nós tivemos, portanto, 18 coletas aqui de primeira geração, 361 objetos foram coletados. Na segunda geração tivemos uma única coleta, não foi coletado nenhum objeto e não tivemos nenhuma coleta de terceira geração. Então, essas daqui são as informações do lado do client.

**[02:22]** Agora, do lado do server, nós temos aqui também algumas informações. O consumo médio de memória foi 81 MB. O pico de consumo de memória foi de 93 MB, melhor dizendo. E aqui nós temos algumas estatísticas. Nós tivemos 300 coletas de geração 1 ou de kind 1. Nós não tivemos nenhuma de carne de dois nós tivemos a 99 coletas de carne de quatro e 99 coletas de carne de oito então nós tivemos aqui um consumo até bastante intensivo de memória tá nós tivemos várias coletas aqui do Garbage Collector. Bom, agora nós vamos executar a nossa aplicação utilizando o gRPC.

**[03:09]** Eu vou deixar essas informações aqui, porque depois nós vamos colocar essas informações ali no PowerPoint para nós compararmos um pouquinho melhor. Bom, vamos agora então para a nossa aplicação gRPC. Agora eu vou navegar aqui para o nosso server. Beleza. de RPC, agora eu vou navegar aqui para o nosso server, beleza e aqui eu vou navegar do lado direito para o nosso client, e o processo é o mesmo load server.js beleza e agora aqui python3 main.py e vamos executar bom, vamos redimensionar aqui. Nós já temos aqui... Já está quase finalizando, tá? Eu acho que nem vai ser preciso nós pausarmos a aula. E beleza, já finalizou. Então, nós tivemos ali para nós executarmos 100 mil requisições, enviarmos 100 mil requisições.

**[04:01]** Em REST, nós demoramos cerca de 3 minutos. Aqui, utilizando gR, em REST nós demoramos cerca de 3 minutos, aqui utilizando GRPC com stream nós demoramos 9 segundos, o nosso throughput agora é de 11 mil, mais de 11 mil mensagens por segundo, nós enviamos bem menos informação, nós enviamos 8.6, já que o formato do proto, do proto buffer é muito mais compacto, nós recebemos somente 1.7 Mega nós tivemos um consumo médio de memória de 33 Mega aparentemente aqui no cliente nós consumimos até um pouquinho mais de memória o pico de memória foi de 36 Mega nós tivemos 17 coletas em geração um 293 objetos foram coletados e tivemos uma única coleta de geração 2, onde nenhum objeto foi coletado e nenhuma coleta de geração 3.

**[04:51]** Agora nós vamos analisar também do lado do server e observe que nós tivemos um consumo bem menor, significativamente menor de memória. Tivemos somente 60 MB de consumo médio de memória e 61 MB de pico de memória tivemos a somente 60 Mega de consumo médio de memória e 61 Mega de pico de memória as estatísticas aqui do garba de collector também são bem interessantes observa que nós tivemos 351 coletas de tipo 1 e não tivemos nenhuma outra coleta dos outros tipos tá então isso daqui do lado do server realmente é algo algo que faz toda a diferença, tá? Bom, agora eu vou pausar a gravação da aula novamente pra eu colocar essas informações no PowerPoint pra nós darmos uma olhada com mais atenção. Temos aqui o nosso resultado, portanto, vamos às considerações finais. A nossa aplicação de RPC, ela foi aproximadamente 20 vezes mais rápida do que a aplicação REST. O throughput foi foi 20 vezes mais rápida do que a aplicação rest o trouput foi 20 vezes maior nós trocamos muito menos mensagens na verdade nós trocamos a mesma quantidade de mensagens porém a quantidade de dados de fato foi muito menor nós tivemos ali três vezes menos dados sendo enviados e recebidos em relação à média de memória consumida do lado lado da nossa aplicação REST, nós consumimos aproximadamente 26 MB e de RPC, 33,39 MB. Isso falando aqui do client somente. Ou seja, na nossa aplicação de RPC, ela consumiu 28% a mais de memória. Porém, quando nós falamos do server, nós tivemos um consumo bem menor de memória. A nossa aplicação de RPC ela consumiu 34% menos de memória.

**[06:28]** Agora, relacionado às coletas do Garbage Collector, do lado do client não houve muita diferença, nós tivemos 18 coletas de geração 1 na nossa aplicação REST, uma de geração 2 aqui no nosso de RPC nós tivemos 17 coletas de geração 1 e uma coleta de geração 2 Então bem parecido o nosso resultado Agora o que muda mesmo é aqui no nosso server, são as coletas do lado do server Para a aplicação West nós tivemos 300 coletas de geração 1 Na verdade em Node nós vimos que é Kind, então depois eu vou até mudar aqui para K Tivemos 300 coletas de Kind 1 e 99 coletas de Kind 4 e 8. Já a nossa aplicação de RPC, ela teve somente 351 coletas de geração 1 ou de Kind 1 e não tivemos nenhuma outra coleta dos outros tipos de Garbage Collector. Então nós vemos que de RPC realmente nos garante uma performance bem interessante para diversos cenários, eu diria que para a maioria dos cenários, quando utilizado corretamente.

**[07:30]** Mas é sempre importante ter em mente que um benchmark vai nos dar essas informações mais concretas, por isso eu encorajo vocês, caso vocês sejam responsáveis por tomar decisões na equipe de vocês, que vocês tenham informações concretas para compartilhar. Sempre façam POCs, sempre façam benchmarks para que vocês tenham segurança no momento de tomar uma decisão, no momento de convencer o seu time a utilizar uma determinada tecnologia ou a seguir um determinado caminho. E dessa forma nós finalizamos mais um módulo. Muito obrigado por me acompanhar até aqui e até a próxima.

---

← [gRPC](../m08-benchmark/f407-m08-a03-grpc.md)
