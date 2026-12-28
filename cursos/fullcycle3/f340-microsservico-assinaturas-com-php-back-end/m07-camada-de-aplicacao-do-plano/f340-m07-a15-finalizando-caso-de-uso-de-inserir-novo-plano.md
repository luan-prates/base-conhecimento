---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 15
titulo: "Finalizando caso de uso de inserir novo plano"
duracao: "08:39"
status: transcrita
conteudo_id: 12799
video_id: "f023bfaa-3994-4187-a407-943da22c6615"
temas: []
---

# Finalizando caso de uso de inserir novo plano

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Criando o caso de uso de inserir novo plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a14-criando-o-caso-de-uso-de-inserir-novo-plano.md) · [Criando caso de uso de editar um plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a16-criando-caso-de-uso-de-editar-um-plano.md) →

## Transcrição

**[00:00]** Continuando aqui, um ponto importante, por exemplo, se a gente pegar essa interface aqui, quem definiu que nessa interface eu vou passar o plano que é pra ser persistido, ou seja, a entidade que é pra ser persistida, não precisaria necessariamente ser a entidade, eu poderia passar um Ditto, sem problema algum, funcionaria, daria certo, não estaria errado. O que importaria pra mim é que ele retornasse esse plano, porque no caso aqui eu estou obrigando o plano, ele criar um objeto de plano no use case e retorne esse plano. Como disse, não estaria errado de forma alguma se você simplesmente passasse um Ditto aqui, estaria certinho. Beleza? Então, feita essa consideração, bora continuar aqui pra esses pontos.

**[00:47]** Isso é mais pra se eventualmente você ver algum lugar que passa Ditto, transferir o Ditto de um lugar pro outro, tá super certo também. Às vezes até menos verboso. Então agora eu vou definir o parâmetro desse execute, vou chamar ele aqui de input, e aqui no input eu vou passar um new, esse Ditto ainda não existe, vou chamar ele de createPlanDitto e aqui eu vou passar os parâmetros desse Ditto. Vou criar aqui em cima uma variável chamada Ditto, recebe new, esse Ditto ainda não existe, eu já vou definir os parâmetros dele, então ele vai ter o nome do plano que vai criar, o nome do plano que vai criar, new, vai ter a description.

**[01:53]** Vamos criar primeiramente esse Ditto aqui. Vou criar esse Ditto. Então aqui dentro de Dittos, eu vou criar um Ditto pra criação do novo plano. Então, createPlanDitto, vou tirar com um maiúsculo assim, vou encher o nome do teste, vou seguir os padrões. Dependendo da versão do PHP que você tiver, você pode colocar um region na própria class. Aqui então a gente define as nossas propriedades, então public stringName, vou definir isso como region.

**[02:56]** Ditto.createOn. Perfeito. O nosso Ditto que está criado bonitinho. Aqui no nosso teste, só vou ajustar o nome dele. Importa esse Ditto também. Beleza? Então Ditto criado. A gente já definiu o input, o tipo que tem que ser no Ditto. E agora então aqui a gente declara o nosso createPlanDitto com o nome de input. Ou simplesmente Ditto. Acho que fica até melhor, né? Ou createPlan. Enfim, whatever o nome aqui. Beleza.

**[03:41]** Definido. Esse erro aqui já vai passar. Embora tenha uma pegadinha aí. Você já deve ter notado. Qual que é a pegadinha? Veja aqui que o nosso plano, ele simplesmente está passando valores fakes. Não está pegando o nosso Ditto, nem utilizou o Ditto. Então o que a gente vai fazer? Eu vou passar esse Ditto aqui pra cima. Certo? Aí aqui nos valores eu passo o Ditto. Seja pra que é o plano. Ditto. Name. E aqui eu passo um Ditto. Description.

**[04:31]** Beleza? Aqui entra um ponto bem importante em questão do space. Por quê? Olha só. O que que pega agora? O que vai pegar? Por mais que... Se eu passo aqui e falo que tem que passar esse cara aqui. Esse plano. Como parâmetro. No nosso meta.insert. Não vai dar certo por conta do id. Porque aqui, como eu estou dando um new. Ele vai criar um novo id. Então já bugou esse ponto. Essa é a desvantagem de a gente passar a entidade. Se a gente tivesse passando o Ditto eu conseguiria validar tudo. Beleza. Então eu vou remover esse cara daqui. Mas qual que é o ponto agora?

**[05:18]** O que que eu consigo validar aqui? Eu vou garantir que... Deixa eu colocar o nome aqui de frente. O que que eu vou garantir? Neste response eu consigo validar essa informação. Então eu faço um expect. Nesse expect a gente pega aqui o nosso... Aqui vou lembrar também que você pode dar um dump pra verificar nos valores o que que tem. Então se você for dar um dump, um dd. Não um dd. Dd não está disponível ainda não. Um die. Um var dump. Então se você for dar um var dump aqui. Nesse response você vai ver que a gente tem o nosso Ditto de saída. Vamos ver se eu garantir que a gente tem o Ditto de saída.

**[06:05]** Eu vou ter aqui o name. Certo? Eu verifico se o valor... Está condizente com o que a gente tem aqui neste show. Isso eu consigo garantir. Beleza. E aqui eu verifico também a description. Isso aqui vai falhar. E tem que falhar mesmo. Porque... Aqui veja que o Enem utilizou os valores do nosso show. Então vai retornar name e description. Porém aqui é para retornar plain name e plain description. Vamos ver falhar. Opa. Vamos entender por que.

**[06:52]** Deixa eu dar um var dump nesse response. Vamos ver que aqui a gente tem o nosso response. Aqui é o nosso response. E retorna um plain name e um plain description. Vamos entender por que. Ah tá, porque o nosso mock aqui a gente definiu. O retorno vai ser o próprio plano. Beleza, aqui está ok. Tá. A gente passou exatamente o que tem que retornar. Então ele no caso simplesmente aceitou.

**[07:38]** No teste de integração a gente conseguiria pegar esse ponto. Deixa eu ver o que a gente pode fazer. Aqui no final da sessão a gente já deixa do jeito certo. Plain name. Plain description. Beleza. Esse é o ponto. Porque quando a gente chamou o insert ali a gente mockou o retorno. Então a gente não conseguiu pegar exatamente o que retornou. No teste de integração sim. A gente conseguiria verificar o que retornou exatamente. Beleza. Agora a implementação está ok. E vai continuar passando da mesma forma para a implementação ok. Aí no teste de integração a gente pega esse pequeno detalhe. Um detalhe bem importante.

**[08:24]** Aqui a gente roda de novo. E vai continuar tudo passando. Porém agora a implementação está ok. A gente olhou bem precisamente para esse detalhe. E está tudo ok. É isso aí. E bora continuar.

---

← [Criando o caso de uso de inserir novo plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a14-criando-o-caso-de-uso-de-inserir-novo-plano.md) · [Criando caso de uso de editar um plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a16-criando-caso-de-uso-de-editar-um-plano.md) →
