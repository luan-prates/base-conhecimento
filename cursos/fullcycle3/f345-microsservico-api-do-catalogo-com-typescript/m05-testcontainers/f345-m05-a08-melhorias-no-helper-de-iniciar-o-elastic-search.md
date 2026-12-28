---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Testcontainers"
aula: 8
titulo: "Melhorias no helper de iniciar o elastic search com test containers"
duracao: "07:07"
status: transcrita
conteudo_id: 13793
video_id: "16135414-2f5b-40ab-85a7-99decc80c4d5"
temas: []
---

# Melhorias no helper de iniciar o elastic search com test containers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Testcontainers](f345-m05-testcontainers.md)

← [Reuso de containers - parte 2](../m05-testcontainers/f345-m05-a07-reuso-de-containers-parte-2.md) · [Como parar e remover containers do testcontainers](../m05-testcontainers/f345-m05-a09-como-parar-e-remover-containers-do-testcontainers.md) →

## Transcrição

**[00:00]** Salve, 10! Beleza? Continuando essa saga aqui, a nossa API do catálogo. Nessa aula, eu fiz algumas otimizações ali no helper. São coisas rápidas que eu vou passar aqui para vocês. Mas agora que a gente já tem aquele helper ali com reuso de container, aí você vai melhorando, habilitando opções. O helper pode receber alguma opção para você poder excluir índice ou não. Foi uma das coisas que eu habilitei. Enfim, isso vai ganhando melhorias ao longo do tempo. Então, o que eu vou passar aqui na aula são algumas melhorias pontuais para que a gente possa ter uma melhor experiência com esse helper. Então, agora eu recebo um options, que é desse tipo aqui. Posso colocar opções e eu escolho se eu quero excluir o índice ou não. Você pode se perguntar assim, mas por que você quer não excluir o índice, porque a gente está trabalhando com testes paralelos. Pode acontecer de a gente estar testando alguma coisa e aí foram alguns dados lá para o LASIK Search e tal, e você não quer que o índice seja excluído, porque você quer avaliar o que está ali para poder fazer debug, alguma coisa assim, então a gente não quer que o índice seja excluído.

**[01:13]** Então essa opção aqui pode ser importante. Inclusive tem uma coisa que eu esqueci de habilitar, deixa eu até pegar, que eu já tenho aqui no meu arquivo, que é o debug. Então vamos usar aquela variável de debug, debug, import from debug, aí eu vou usar ela, vou criar ela aqui em cima, vou criar sdebug. A gente pode colocar assim o nome shelper, pode ser qualquer nome aqui. Aí na hora que ele criar aqui o índice aleatório, isso aqui também é importante, porque ele está criando o índice aleatório, qual é o valor desse índice? Eu não quero ficar fazendo console.log ou algo do tipo, eu posso fazer o sdebug, e falar, ah, criou o índice tal, criando o índice com tal valor. Então, isso aqui também é uma melhoria legal.

**[02:16]** Deixa eu ver se eu usei aqui em algum outro lugar. Acho que foi somente aqui. Eu poderia habilitar para outras coisas também. Então vamos executar isso aqui. Deixa eu ver se eu tenho container, inclusive, porque eu fiz algumas mudanças ali. Eu vou parar tudo que eu tenho. Aí vamos executar. Eu excluí aquele teste duplicado que eu tinha feito. Para avisar para vocês, quero só executar aqui para ver se está tudo ok, vai demorar um pouquinho porque não tem nenhum container. Pronto, passou. Então agora se eu fizer um debug, é esse helper, coloquei esse helper no... é aí que tá. Coloquei dessa forma aqui. Deixa eu colocar tudo minúsculo.

**[03:12]** Eu acho que vai ser melhor. Então vamos habilitar aqui. Olha, ele tá criando o índice. Então ele tá mostrando aqui os índices e nesse caso ele está excluindo, mas eu poderia estar focado ali em um teste, em alguns testes, enfim, e aí em posse dessa informação aqui eu conseguiria pegar aí um postman ou usar o próprio REST Client aqui para poder fazer essas chamadinhas aí e avaliar o documento que foi criado lá, enfim. Então, essa aqui é uma melhoria que nos ajuda demais no desenvolvimento. Outra coisa que eu acabei acrescentando é aquela ideia de diretório temporário. Até eu não fiz aqui a configuração de limitar o tanto de memória que o Elasticsearch está rodando, tanto de memória que o Elasticsearch está rodando, porque a gente está fazendo um uso bem simples, na verdade, dele.

**[04:06]** Poderia colocar aqui também, ah, que o Elasticsearch só vai até 512 de memória. Mas esse diretório temporário aqui, ele ajuda demais na performance, porque a gente já viu isso no curso anterior, inclusive, recomendo que você veja lá a aula que eu configuro o MySQL, acho que não é difícil de achar, ou veja no YouTube que eu já fiz uma aula sobre isso aqui também do Docker. Então, ao invés de a gente ter um diretório do container ali na nossa máquina, ele vai totalmente para a memória. Isso é um recurso que existe nos sistemas operacionais, principalmente no Linux. Então, o diretório é onde ficam os arquivos armazenados ali do Elasticsearch, eles vão totalmente para a memória e esse read-write aqui é para que ele vai poder ser lido e escrevido também. Escrito, né? Então, quando a gente executa aqui os nossos testes, deixa eu tirar esse helperzinho daqui, eles vão ainda com mais velocidade, porque está sendo escrito na memória. Olha a velocidade disso. É muito mais rápido.

**[05:03]** Olha a velocidade disso. É muito mais rápido. Se eu executar sem o diretório temporário, aí vai demorar um pouquinho mais. Enfim, aí é a escolha do que você vai fazer ou não. Na questão de exclusão do índice, aqui no after it, se eu não tiver a opção habilitada, então ele vai retornar. Caso contrário, eu faço a exclusão. E aqui eu coloquei algo importante que é o optional chaining. Porque às vezes pode ser que o sClient aqui não exista porque ele é criado aqui pelo nosso helper. Ele é criado aqui. Mas pode ser que aqui aconteceu algum erro no before all. Mas mesmo que aconteça algum erro no before all, mas mesmo que aconteça um erro no before all, ele vai tentar executar o before it e o after it.

**[05:51]** Então, fica dando aqueles erros lá de... A gente está tentando chamar índices ou delete de undefined, então é bom utilizar esse recurso aqui que nos ajuda demais. Não tem que ficar fazendo if, se tal coisa existe, já faz diretamente dessa forma aqui. Então, isso aqui ajuda a gente a ter uma melhor experiência. Então, agora, pessoal, vai ficar fácil. Toda vez que tiver um teste de integração, só passar isso aqui, eu tenho esse client, tenho o index name, tenho outras informações também. E um outro detalhe que a gente acabou fazendo, mas é que eu não comentei, é que na hora que eu fiz o exposed ports eu não tive que mudar nada daqui pra baixo, porque eu estou pegando aqui o get http url então já foi suficiente pra ter aqui o endereço correto que ele está chamando justamente aqui localhost na porta 9200 melhor localhost na 9300 porque agora a porta está mapeada na nossa máquina.

**[06:46]** Então, isso aqui também ajuda que a gente não fique tendo que ratear na hora de fazer mudanças ali na criação do container. Ficar fazendo mudanças no código. Show de bola. Então, fizemos essa parte aqui. Agora a gente está indo para a parte final do capítulo e a gente vai voltar lá para os use cases depois. Então, é isso aí e até a próxima.

---

← [Reuso de containers - parte 2](../m05-testcontainers/f345-m05-a07-reuso-de-containers-parte-2.md) · [Como parar e remover containers do testcontainers](../m05-testcontainers/f345-m05-a09-como-parar-e-remover-containers-do-testcontainers.md) →
