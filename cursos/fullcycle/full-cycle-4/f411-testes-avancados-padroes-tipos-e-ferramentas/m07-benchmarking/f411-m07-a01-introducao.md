---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testes avançados: Padrões, tipos e ferramentas"
modulo: "Benchmarking"
aula: 1
titulo: "Introdução"
duracao: "06:22"
status: transcrita
conteudo_id: 16281
video_id: "ea370b4a-2878-4924-b7b2-66176b6a291c"
temas: []
---

# Introdução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testes avançados: Padrões, tipos e ferramentas](../f411-testes-avancados-padroes-tipos-e-ferramentas.md) › [Benchmarking](f411-m07-benchmarking.md)

← [Criando um teste de Estresse](../m06-teste-de-carga-e-estresse/f411-m06-a13-criando-um-teste-de-estresse.md) · [Benchmarking com k6](../m07-benchmarking/f411-m07-a02-benchmarking-com-k6.md) →

## Transcrição

**[00:00]** Pessoal, nós iremos falar agora sobre benchmarking, que também pode ser categorizado como um tipo de teste de performance ou desempenho, assim como os testes de carga e de estresse que nós vimos na sessão anterior. A diferença aqui, quando nós falamos em benchmarking, está nessa palavra aqui, ó, comparação. Agora nós queremos comparar desempenho. Os nossos objetivos são os seguintes, nós queremos, por exemplo, comparar o antes e o depois de otimizações. Então, após nós aplicarmos otimizações na nossa aplicação, será que nós alcançamos o ganho que nós de fato estávamos esperando com essas otimizações? Ou então, até mesmo antes de nós alterarmos a nossa aplicação, nós podemos criar um cenário bem simples, onde nós simulamos aquela otimização que nós pretendemos aplicar na nossa aplicação e podemos então extrair métricas, podemos criar o nosso benchmarking, visualizar essas métricas e entender se de fato aquela otimização tem o potencial para trazer um ganho de performance significativo na nossa aplicação.

**[01:01]** Nós podemos além disso comparar desempenho em diferentes ambientes, por exemplo, a nossa aplicação está rodando ali num grupo de máquinas virtuais no EC2 da AWS e nós estamos pensando em fazer uma migração para um orquestrador de containers como por exemplo o EKS nós vamos rodar a nossa aplicação no Kubernetes será que nós vamos ter alguma perda de performance dada uma determinada configuração do nosso cluster ou será que nós vamos ter alguma perda de performance dada uma determinada configuração do nosso cluster? Ou será que nós vamos ganhar performance com aquela configuração que nós estamos pensando? Então nós podemos fazer vários testes nesse sentido para verificar se faz sentido ou não essa migração. Nós podemos também utilizar benchmarking para nos ajudar na escolha de uma tecnologia ou de uma determinada ferramenta.

**[01:47]** Então, nós estamos ali prestes a criar uma nova aplicação, um novo microserviço, e nós então estamos verificando se, ou conversando sobre a possibilidade de utilizar gRPC, ou se nós mantemos ali utilizando, nós continuamos utilizando uma API REST. Nós podemos criar um benchmarking para isso. Então, nós criamos ali, de exemploando uma API REST, nós podemos criar um benchmarking para isso. Então nós criamos ali, de exemplo, uma API REST e uma aplicação de RPC bem simples. Nós só damos um benchmarking para nós verificarmos quais são os ganhos de performance que o de RPC nos traz. Ou então nós podemos pensar na escolha de um banco de dados, nós estamos começando a desenvolver a nossa aplicação agora e nós queremos utilizar um banco de dados que de fato traga uma boa performance para aquele cenário específico que nós temos. Será que faz sentido utilizar um banco de dados relacional?

**[02:34]** Ou será que faz sentido nós pensarmos em um banco de dados no SQL, como por exemplo o DynamoDB, que apesar de ser específico de um Cloud Provider, mas que pode nos trazer um ganho bem significativo de performance em certas situações. Então nós podemos criar esses benchmarking para nos ajudar, para nos auxiliar a justificar uma determinada decisão, porque nós precisamos de ter parâmetros, nós precisamos de ter métricas para nos apoiar quando nós tomamos uma determinada decisão, certo? Eu trouxe aqui alguns exemplos de benchmarking. Nós falamos agora sobre o gRPC e se você der uma olhada na documentação do gRPC, que é uma implementação do padrão RPC para comunicação, caso você não conheça, e é uma alternativa bem interessante, a APIs REST, quando nós estamos falando em comunicação entre microserviços, lá na documentação deles, eles trazem um link para um benchmarking, então ele vai te direcionar para um dashboard no Grafana, onde ele mostra a comparação de desempenhos de uma troca de mensagens entre um client e um server em diferentes linguagens, porque o JARPC suporta várias linguagens, então ele traz aqui a comparação de desempenho para que você verifique qual é a linguagem que é mais performática e que vai te atender em um determinado cenário ou então talvez a linguagem que não é tão performática possa te atender, mesmo que ela não seja a mais performática ainda assim ela vai te atender, mesmo que ela não seja a mais performática, ainda assim ela vai te atender, tá?

**[04:05]** Então tem um benchmarking ali sobre o JARPC bem interessante. Eu extraí também um benchmarking aqui sobre bancos de dados na AWS, com diferentes configurações. Então nós temos aqui um ranking de vários bancos de dados diferentes, né, lá do RDS, utilizando algumas configurações de hardware diferentes qual é a opção mais performática qual é a opção que não traz uma performance tão legal, nós podemos também criar um benchmarking para nós respondermos a essas perguntas, então você já notou que nós conseguimos criar benchmarking em diferentes níveis utilizando diferentes tecnologias para casos bem específicos é por isso que eu já adianto que nós não temos uma ferramenta específica que nos permite criar benchmarking para qualquer coisa. Não. Vai depender muito do nosso cenário. Podemos comparar, por exemplo, SHA-256 versus o MD5 utilizando diferentes runtimes.

**[05:00]** Então esse daqui é um... Eu tirei um print de um benchmark realizado utilizando uma ferramenta bem comum para a comunidade .NET, que é o benchmark .NET, onde ele faz essa comparação desses métodos utilizando aqui diferentes runtimes. Aqui ele está comparando, por exemplo, a melhoria de performance ao fazer o cache de um valor double para um valor de unsigned long. o cache de um valor double para um valor de unsigned long. E ele mostra aqui que o .NET versão 9 é realmente bem mais performático do que o .NET versão 8. Observe que ele realizou a mesma operação em 33% do tempo que ele realizou aqui no .NET 8. E também com código com tamanho menor. E a mesma coisa aqui também para a operação de multiplicação de matrizes, que também é muito mais performática no .NET 9. Então, o benchmarking é muito interessante, é muito importante quando nós queremos mostrar esses ganhos de desempenho, essas otimizações que nós realizamos nas nossas aplicações, justificam, por exemplo, a atualização da aplicação para um runtime mais novo, para um runtime em uma versão mais atual. Então, nós conseguimos utilizar benchmarking para essas justificativas e para essas comparações.

**[06:14]** Na próxima aula, nós veremos alguns exemplos, nós criaremos os nossos próprios benchmarkings. Vejo você lá!

---

← [Criando um teste de Estresse](../m06-teste-de-carga-e-estresse/f411-m06-a13-criando-um-teste-de-estresse.md) · [Benchmarking com k6](../m07-benchmarking/f411-m07-a02-benchmarking-com-k6.md) →
