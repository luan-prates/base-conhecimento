---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 8
titulo: "Criando e testando o caso de uso de listagem de todos os planos"
duracao: "06:47"
status: transcrita
conteudo_id: 12792
video_id: "2fbfe6e6-cdea-4e16-b66f-bc44fc7a7251"
temas: []
---

# Criando e testando o caso de uso de listagem de todos os planos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Refatoração criando o dto a partir da entidade](../m07-camada-de-aplicacao-do-plano/f340-m07-a07-refatoracao-criando-o-dto-a-partir-da-entidade.md) · [Definindo o dto de retorno dos planos](../m07-camada-de-aplicacao-do-plano/f340-m07-a09-definindo-o-dto-de-retorno-dos-planos.md) →

## Transcrição

**[00:00]** Continuando, agora o que é que a gente vai fazer? Justamente o nosso próximo caso de uso, a próxima parte da application, que é justamente retornar todos os planos. Então vamos começar aqui pelo teste, dentro de unit, core, tudo dentro de plano, application, use case, então agora vamos criar aqui um novo use case, vou chamar esse use case de get, em espaço, use case, unit test. Beleza. Então a primeira coisa que eu vou fazer aqui é já vou definir o namespace, aliás, já vou usar o nosso use case, vai estar no namespace core, dentro de application, use case, ok, vai ser este use case que a gente até colocou pra mim certinho, use case, get plans, use case. A gente já definiu aqui. Beleza. Aqui vamos fazer um teste só pra ter alguma coisa. Get all plans. Essa extensãozinha que eu estou utilizando aqui está ajudando bastante, essa daqui, aí fica do critério utilizar ou não, pode desabilitar ela, que é essa aqui. Ela tem inteligência artificial e ajuda bastante nesse autocomplete. Algumas vezes ela atrapalha, convenhamos, mas no geral ela é interessante. Beleza. Vamos continuar com a brincadeira, ela abriu várias abas aqui.

**[01:48]** Então o que eu vou fazer aqui, use case, recebe new, get plans, use case. Isso aqui vai dar erro, obviamente, porque esse get plans não existe, então a gente tem que, algumas vezes ela acaba atrapalhando, esse cara não existe, então a gente está na etapa right do nosso código, então nós vamos lá implementar este carinha, o nosso get plans, use case. Então vai ficar dentro de source, dentro de plano, application, exatamente como eu e aqui então o novo use case, que é o get plans, use case. Primeira coisa, a gente defina o namespace, o namespace vai ser exatamente como a gente definiu aqui no nosso use, ou seja, como a gente definiu no nosso teste, o nome da class é get plans, use case. Maravilha. Então aqui eu tenho que parar de dar erro, já parou.

**[02:52]** Se eu rodo esse teste aqui, vamos rodar para ver. Vamos subir aqui nos containers. Beleza. Rodou todos os meus testes, só vou dar um warn ali, se o que eu espero, vamos ver se vai ter o nosso warn, falando que não tem nenhum teste. Deixa o warn aqui, porque a gente não fez nenhum teste aqui, mas pelo menos não deu erro, sinal que aqui já está ok. Beleza. Então o próximo passo, eu vou falar que aqui no construtor desse cara, eu tenho que jantar novamente a nossa interface, a interface do repositório do domínio, que a gente definiu que é justamente aquela interface que diz exatamente como que lida com o domínio. Então vamos fazer isso.

**[03:44]** Eu vou falar que eu preciso ter um panal chamado repositor. E ele vai ser do tipo, como a gente não tem essa interface ainda, eu poderia fazer a implementação, é só que a gente já fez isso antes, ou seja, eu podia criar aquela classe anônima só para implementar o nosso repositório, implementar todos os métodos, mas como a gente já fez isso antes, eu já expliquei isso nas aulas passadas, eu vou vir aqui, não aqui, eu vou vir no meu teste, nesse teste aqui, e já vou pegar esse mock que a gente fez do repositório. Vou copiar aqui, copiar tudo isso, mock do repositório. Beleza. O nosso mock do repositório, vou apoiar aqui essa interface.

**[04:33]** Agora nós vamos utilizar o método findAll. Por enquanto eu não vou verificar nada. Eu simplesmente vou ter o nosso findAll. Na realidade não precisa nem ter o findAll, por enquanto só assim, para deixar o mais enxuto possível. Só para a gente fazer bem baby steps mesmo. E agora aqui começa a dar um erro, porque a nossa, veja que não tem no construtor este parâmetro. Vamos definir aqui, no construtor. Construtor, a gente define o nosso private, nosso repositório interface, com o nome de repositório. Vou atender justamente aqui. Se eu rodo aqui, olha, nem continua passando.

**[05:19]** Vou ver se eu dou um erro, porque eu não importei meu mockery. Vou ver aqui, acho que o mockery não precisa ser importado, é meio estranho, mas nem precisa. Algum erro, olha, beleza. Eu já tenho examinado. Só para finalizar aqui, eu vou definir que ele precisa ter um método exec. Por enquanto ele é um parâmetro sem nada, só para ter alguma coisa. Então o que eu faço? UseCase. Execute. E por enquanto apenas isso, vai dar um erro porque o execute não existe. A gente vem aqui e implementa este método. Vou ver aqui no meu código. Eu vou deixar um retorno void, depois a gente trabalha esses retornos, porque a gente vai forçar no teste isso.

**[06:14]** E está encaminhado. E aqui o que eu faço? Passar aqui um expect. True, should be true. Só para não dar nenhum warning. Vamos rodar aqui então. E voilá, está passando todos os nossos testes. E o nosso procedimento de desenvolvimento está seguindo bem, passo a passo. Explorando e forçando bastante o TDD aqui. E é isso que a gente precisa para continuar. É isso aí e bora continuar.

---

← [Refatoração criando o dto a partir da entidade](../m07-camada-de-aplicacao-do-plano/f340-m07-a07-refatoracao-criando-o-dto-a-partir-da-entidade.md) · [Definindo o dto de retorno dos planos](../m07-camada-de-aplicacao-do-plano/f340-m07-a09-definindo-o-dto-de-retorno-dos-planos.md) →
