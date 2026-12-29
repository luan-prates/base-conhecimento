---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Prometheus & Grafana"
modulo: "Coleta de Métricas na Prática"
aula: 8
titulo: "Implementando Gauge"
duracao: "08:29"
status: transcrita
conteudo_id: 1308
video_id: "bde8c183-c2d1-444e-90d3-7a30f9827493"
temas: []
---

# Implementando Gauge

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Prometheus & Grafana](../dp21-prometheus-grafana.md) › [Coleta de Métricas na Prática](dp21-m03-coleta-de-metricas-na-pratica.md)

← [Gauge](../m03-coleta-de-metricas-na-pratica/dp21-m03-a07-gauge.md) · [Histogram](../m03-coleta-de-metricas-na-pratica/dp21-m03-a09-histogram.md) →

## Conteúdo

https://prometheus.github.io/client_python/instrumenting/gauge/

## Transcrição

**[00:00]** Bom, então agora vamos começar aqui a implementar o Gauge, certo? Então, para a gente ver como funciona o Gauge, vamos entrar aqui na documentação do Client Library e aqui eu tenho o Gauge, ok? E o Gauge, se você reparar, ele é bem parecido com o Counter, só que eu tenho só o INC aqui. Eu tenho o INC, que ele já vai fazer aqui o incremento, ele vai incrementar aqui a métrica mas eu tenho aqui o DEC que vai diminuir, vai decrementar, e eu tenho o SET que vai definir o valor exato. Então, eu posso utilizar qualquer um dos três. Mas a estrutura aqui é basicamente a mesma. Eu vou pegar aqui o IMPORT, vou botar aqui o GAUSS, vou criar aqui a métrica, e aí, na hora de alterar os valores, eu posso fazer essa brincadeira aqui. E é claro que eu também posso trabalhar com as LABELS como eu fiz com o counter, certo? Então aqui, o que a gente vai fazer? Nós vamos implementar essas duas métricas Gauss, o seções ativas com o carrinho e o uso de CPU sob demanda. Mas esses valores, seção ativa do carrinho e também de consumo de CPU sob demanda, eu vou colocar essa métrica no momento que eu estiver coletando a minha métrica. Não faz muito sentido eu ficar setando o tempo inteiro. Faz sentido eu setar na hora que eu estiver retornando a métrica. Então, eu vou definir esse valor aqui no meu projeto quando eu estiver chamando aqui o barra metrics. Cadê? Aqui no barra metrics. Eu vou chamar exatamente aqui nesse momento.

**[01:48]** Mas antes, vamos botar as métricas aqui no nosso arquivo. Eu vou adicionar aqui o gauge, como eu fiz aqui com o counter. E eu vou fazer o seguinte, galera. Aqui, como o código é muito maior, eu já tenho ele aqui. Eu vou simplesmente copiar e colar, porque tem mais coisas que a gente vai utilizar aqui. E eu não quero correr o risco de copiar algo errado então eu vou colocar aqui já certo e a gente vai ver aqui cada trecho de código aqui ó botei aqui certo e agora opa aqui esse carinha sai né e aí eu vou fazer o seguinte eu vou pegar aqui agora o gauge e vou colocar aqui Ok, o que eu fiz aqui? Eu criei essas duas métricas aqui do tipo Gauss. Eu coloquei aqui o Session Gauss, que vai ser o e-commerce Active Sessions, para pegar o número atual de sessões com o carrinho ativo. E eu tenho aqui também o CPU, o Users Percent, que vai me dar o percentual de uso aqui do sistema.

**[02:58]** Ah, Fabrício, mas a biblioteca do Python já tem isso e tal. Beleza, não tem problema. Aqui, a ideia é demonstrar para você como fazer. Poderia ser qualquer outro tipo de métrica, certo? E aí, eu criei aqui esses dois. E aí, eu criei aqui um método, o UpdateCPUUsers, e eu tenho aqui também o UpdateActiveSession, ou seja, Eu criei aqui uma função que vai pegar as informações aqui do meu carrinho, vai pegar a quantidade de pedidos ativos, que estão em aberto, e eu vou setar aqui no gauge. Certo? No caso aqui, como não tem separação aqui, eu não coloquei label, mas poderia ter colocado aqui também. Só que eu não tenho classificação aqui, não tem por produto, nada disso. Mas poderia colocar aqui label sem problema nenhum. Então aqui, eu defino aqui essas funcionalidades aqui que vão setar o valor, as minhas métricas, e aí aqui no índex eu vou fazer aqui o import.

**[04:02]** certo eu tenho aqui também aqui definido na minha métrica deixa eu colocar aqui certo aqui ó as minhas métricas opa deixa eu botar aqui na forma tradicional deixa eu pegar aqui a métrica cadê deixa eu pegar aqui ó update cpu Usage e aí eu vou colocar aqui também o ActiveSessionGauss, beleza? Colocar aqui, ok. E aí agora eu vou pegar aqui o código com a implementação para vocês verem como vai ficar. Pronto, eu peguei a implementação de código do barra matrix e atualizei a quantidade de sessões chamando a minha funcionalidade updateActiveSessions E aqui eu atualizei a minha CPU. No caso aqui, eu adicionei aqui também no meu import aqui do index.py. E aí, toda vez que eu chamar o barra metrics, que eu chamar o barra metrics para fazer a atualização, ele vai vir aqui, ou melhor, para retornar a métrica para mim, ele vai fazer aqui a atualização e vai retornar o valor para mim, ok? Então agora, eu posso vir aqui executar o build de novo ele vai criar aqui novamente ok a recriar ele tá recriando aqui e aí agora se eu vir aqui dá um atualizar opa deu erro deu algum erro aqui vamos ver deixa eu ver aqui docker docker Compose logs, vamos ver. Deixa eu ver aqui o que aconteceu. Ah, não utilizei aqui o PS útil. Mesmo copiando dá ruim. Cadeirinha 2, cadê aqui? PS útil. Deixa eu ver aqui se eu estou utilizando ele. Ah, estou utilizando aqui. Ah, beleza.

**[05:59]** O que eu vou ter que fazer aqui? Eu, de novo, vou atualizar aqui o meu environment, meu virtual environment, source.vnv, cadê? Ah, tá aqui, source, aí eu boto aqui .vnv, bin activate, não tava com o meu ambiente virtual, e aí agora eu vou executar aqui um pip install, PS útil, beleza, e aí eu vou colocar aqui o PIP, Freeze, Requirements, opa, SRC, Requirements, beleza, e aí deixa eu só conferir ver se tá tudo certo, vamos lá, deixa eu ver aqui, beleza, vamos executar aqui de novo, e aí agora tem que funcionar, faz certo dá certo, né brother?

**[06:44]** vai dar certo beleza ele vai executar aqui a instalação do requirement beleza agora foi vamos ver se vai funcionar agora foi então aqui ó eu tenho aqui funcionando se eu vi aqui no barra matrix vamos ver aqui ó e puxa aqui para mim ó a quantidade de cpu utilizando E aqui, a quantidade de sessões que eu estou agora nesse momento. Eu tenho um carrinho aqui em execução, que é o meu. Então, ele já puxa aqui para mim, certo? E aí, conforme eu for atualizando aqui, você vê que varia aqui a quantidade de CPU. Ele vai alterando, que aí vai variando a quantidade de CPU em uso. E aí aqui por enquanto tem um, mas se eu fosse adicionar outros carrinhos, outras pessoas acessando, ele alteraria aqui também. Deixa eu pegar aqui, por exemplo, deixa eu criar aqui, deixa eu botar aqui, localhost 5000. E aí eu vou com outro usuário aqui, criar aqui um outro carrinho. Adicionei. Então aqui, se eu vir aqui agora, olha lá.

**[07:47]** ele está com dois então aqui conseguimos implementar as métricas do tipo gaúcho onde eu tenho um incremento e o decremento ali de valores de novo aqui eu tô pegando os dados em tempo real mostrar aqui de novo eu tô pegando aqui os dados em tempo real e setando aqui na minha métrica mas eu poderia colocar aqui o INC, o DEC sem problema nenhum. Aqui no caso, eu estou pegando aqui o valor, o valor exato e já estou colocando aqui, assim como eu também estou colocando aqui o ACTIVE COUNT, certo? Então agora, vamos seguir aqui para o próximo tipo de métrica.

---

← [Gauge](../m03-coleta-de-metricas-na-pratica/dp21-m03-a07-gauge.md) · [Histogram](../m03-coleta-de-metricas-na-pratica/dp21-m03-a09-histogram.md) →
