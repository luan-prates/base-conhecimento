---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "DDD e Arquitetura baseda em eventos"
modulo: "Lock pessimista e otimista"
aula: 4
titulo: "Lock pessimista vs lock otimista"
duracao: "06:53"
status: transcrita
conteudo_id: 17843
video_id: "6edca3b5-2790-4c8f-aee3-c23064dfed6b"
temas: []
---

# Lock pessimista vs lock otimista

[Full Cycle 4.0](../../00-full-cycle-4.md) › [DDD e Arquitetura baseda em eventos](../f420-ddd-e-arquitetura-baseda-em-eventos.md) › [Lock pessimista e otimista](f420-m04-lock-pessimista-e-otimista.md)

← [Lock pessimista](../m04-lock-pessimista-e-otimista/f420-m04-a03-lock-pessimista.md) · [Implementando lock otimista](../m04-lock-pessimista-e-otimista/f420-m04-a05-implementando-lock-otimista.md) →

## Transcrição

**[00:00]** Pessoal, esse lock que nós vimos na aula anterior, ele é chamado de pessimista porque ele pressupõe que a race condition vai sempre ocorrer e ele já bloqueia o recurso de imediato para que ninguém consiga acessá-lo. Porém, nós temos alguns problemas com essa abordagem. Pode gerar muita contenção, uma vez que eu posso ter várias requisições, várias transações, aguardando liberação de recursos, liberação de registros no banco de dados. Portanto, nós vamos ter uma fila de requisições, paradas ali aguardando aquela liberação. Nós podemos ter deadlocks, onde nós temos, por exemplo, duas transações que estão competindo ali por recursos e uma espera a outra liberar e nenhuma libera nenhum recurso, tá? Geralmente os bancos de dados já implementam mecanismos que identificam os deadlocks e às vezes liberam ali uma transação para acessar o recurso e emitem o erro na outra transação, tá? Porém... É um cenário que pode acontecer aqui, o de deadlock.

**[00:58]** Nós temos, claro, o aumento de latência. Se eu tenho que esperar um recurso, tenho que ficar parado ali esperando aquele recurso, é claro que a latência da minha requisição vai aumentar. E eu tenho aumento de consumo de recursos computacionais. Por quê? Porque quando eu estou aguardando um lock ali ser retirado daquele registro no banco de dados, a minha requisição ou a minha conexão está ali parada, né? A minha conexão está... ociosa e, portanto, eu estou consumindo recursos que acabam não sendo utilizados devidamente, de forma, ficam ali alocados de forma ociosa. Agora, uma alternativa ao lock pessimista é o lock otimista e o próprio nome já sugere, nós aqui já não esperamos que as race conditions vão acontecer com tanta frequência. Então, o lock pessimista é ideal para quando você tem muitas situações de race condition, muitos conflitos. Agora, quando você não tem esse cenário, é interessante trabalhar com o lock otimista, onde não há essa condição, onde nós não esperamos tantas race conditions, porque, na verdade, apesar de ser chamado de lock otimista, nós não estamos bloqueando nenhum recurso.

**[02:11]** Não acontece o lock de verdade de nenhum registro. Nós verificamos a race condition no momento da escrita. Então, quando nós vamos atualizar aquele recurso, nós verificamos se alguma outra transação já atualizou aquele recurso no meio tempo, enquanto nós estávamos processando aquela requisição. Para isso, nós utilizamos geralmente um campo de versão ou também existem casos em que utilizamos um campo de data de atualização. O interessante desse lock otimista, além de resolver alguns dos problemas, os problemas do lock pessimista que nós mencionamos, ele também possibilita o retry automático. Porém, ele não é muito performático, ele não é uma opção muito interessante para quando você tem realmente vários usuários, várias requisições acessando aquele recurso ao mesmo tempo.

**[03:05]** Por exemplo, quando você tem ali... Um sistema de venda de ingressos e tem um show que ele é muito aguardado, Então muita gente vai tentar acessar e comprar aqueles ingressos No momento em que for liberada a venda dos ingressos, Então esse lock otimista aqui não é ideal para esse cenário, Geralmente é utilizado o lock pessimista e existem Abordagens aí que vão melhorar o desempenho, Então é interessante ter isso em mente. Vamos entender um pouco melhor como esse lock otimista funciona. Aqui eu tenho um diagrama, Está representando duas requisições somente para simplificar a nossa ilustração. Na requisição 1 nós fazemos um select aqui na tabela que eu chamei Só de table para o registro de id igual a 1.

**[03:54]** E nessa tabela nós temos o campo version, tá? E quando nós selecionamos esse registro nós recebemos aqui a versão 1. Beleza, nós começamos aqui a processar esse registro, trabalhar com esse registro, Mas enquanto isso, antes de finalizarmos essa transação, Nós recebemos uma outra requisição que precisou acessar o mesmo registro, O registro aqui de id igual a 1. Bom, Nesse momento a versão ainda também é igual a 1, Porque eu não atualizei aqui na requisição 1. Bom, Nós fazemos o mesmo processamento, Só que enquanto nós estamos processando a requisição 2, Nós comitamos a requisição 1. E nesse commit, antes de nós fazermos o commit, Nós fazemos um update e nós mudamos a versão. Aquele registro que antes era a versão 1, Agora ele se torna a versão 2. Então nós temos aqui um where, Passando claro o id, mas nós também passamos o número da versão.

**[04:48]** Como no banco de dados esse registro continua com a versão 1 nesse momento, Então nós atualizamos aqui para a versão 2. Essa cláusula where aqui vai dar match com uma única linha no banco de dados. E vai fazer aqui a atualização da forma como nós precisamos. E nós vamos receber de volta que uma linha foi afetada, Uma linha foi alterada. Perfeito. Então, Não tivemos problema aqui na requisição 1. Já na requisição 2, quando nós tentarmos fazer o update, Nós vamos ter um problema. Por quê? Porque agora o registro de ID 1, Ele não está mais na versão 1. Ele está na versão 2 e foi atualizado, né? Na outra requisição. Portanto, Nós vamos receber aqui um retorno de zero linhas atualizadas, zero linhas afetadas.

**[05:33]** Quando nós recebermos esse retorno, Nós sabemos que nós tivemos um problema de race condition. Então, aquele registro foi alterado depois da leitura, Porém antes da nossa escrita. Portanto, não houve a atualização. Nesse cenário, nós podemos ou emitir um erro para o usuário. Ou então nós podemos fazer uma tentativa, uma retentativa, um retry. E aí já dá para perceber por que nós não podemos utilizar, Na maioria dos cenários, esse lock otimista quando nós temos aquele... Naquele caso que eu citei aqui da venda de ingressos, Quando muita gente tenta acessar aquele recurso ao mesmo tempo. Porque senão eu vou ter uma única requisição bem-sucedida e todas as outras requisições vão retornar erro.

**[06:19]** Enquanto no lock otimista eu vou ter muitas requisições esperando, elas vão demorar a ser atendidas, porém eu pelo menos não vou retornar erro na maioria delas. Beleza? Eu vou conseguir ali... Atualizar aquele recurso para a maioria das requisições e aí quando eu já não tiver mais disponibilidade de ingressos, por exemplo, aí sim eu começo a retornar que os ingressos não estão disponíveis. Beleza? Então, eu acho que deu para ficar claro aqui a diferença entre os dois, porém nós veremos um exemplo prático de como implementar lock otimista.

---

← [Lock pessimista](../m04-lock-pessimista-e-otimista/f420-m04-a03-lock-pessimista.md) · [Implementando lock otimista](../m04-lock-pessimista-e-otimista/f420-m04-a05-implementando-lock-otimista.md) →
