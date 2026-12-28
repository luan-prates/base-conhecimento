---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Castmembers"
aula: 1
titulo: "Camada domínio - Cast Member"
duracao: "06:31"
status: transcrita
conteudo_id: 14810
video_id: "b55df68d-be03-40cb-ba5b-08fc7f5e2457"
temas: []
---

# Camada domínio - Cast Member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Castmembers](f345-m07-castmembers.md)

← [Implementando criteria pattern e scope para repositorios](../m06-use-cases-categoria/f345-m06-a09-implementando-criteria-pattern-e-scope-para.md) · [Camada infraestrutura - Cast Member](../m07-castmembers/f345-m07-a02-camada-infraestrutura-cast-member.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos a passar aqui a nossa API do catálogo. Agora que a gente já viu essa implementação toda de categoria, já mexemos com o Lasticsearch, teste containers, nós vamos fazer essa camada de aplicação para os outros agregados, diferente do modo que a gente trabalhou no curso anterior, a gente fez toda a API ali e depois foi fazendo para os outros agregados. O que a gente já sabe é trabalhar com reposit fazendo para os outros agregados. O que a gente já sabe trabalhar com repositórios, com agregados, a gente já trabalhou com bastante conceitos disso no curso, então a gente vai terminar essa parte toda ali das regras de negócio, depois a gente parte lá para a camada de infraestrutura que vai ter o HTTP, GraphQL e Apache Kafka. Mas na verdade, essas regras de negócio para os outros agregados, principalmente para gênero e para vídeo, vão ter coisas bem interessantes relativas a como a gente manipula, toma certas decisões com o Domain Dream Design e faz certas implementações com o Elasticsearch.

**[00:59]** Mas eu não vou adiantar no momento. Então, nesse capítulo aqui, nós só vamos fazer uma revisão em relação à questão do Cast Member, que vai ser a mesma coisa que a gente já viu no curso anterior, e utilizando os mesmos conceitos em cima da categoria aqui. Nós temos um modelo mais voltado para a leitura, que vai contemplar o ID do Cast Member, o nome dele, qual é o tipo, se é diretor ou se é um ator e a data de criação. São essas informações que são necessárias. Então, a gente vai ter ali o agregado, o test, data build, repositório, repositório em memória e também do Elasticsearch e os casos de uso. Então, bora aqui pessoal. Eu quero começar nessa aula, eu vou passando aqui aos poucos, eu quero me concentrar apenas no domínio. Então aqui no core, isso também vai estar no commit, todas as modificações que eu fiz acabei criando aqui então o meu agregado, lembrando que todas as informações acabam sendo obrigatórias na hora de passar no construtor, exceto se ele está excluído ou não, que é a informação que nós vamos acabar manipulando. Então tem o id do cast member, o nome dele, o tipo e o tipo eu estou utilizando o mesmo conceito que a gente trabalhou no curso anterior, tá? Então tem aqui um objeto de valor para poder fazer a validação dele a data de criação.

**[02:26]** Então daqui para baixo nós vamos ter os métodos aqui, lembrando que aqui no caso eu posso mudar a data de criação, posso mudar as outras informações, tem ali se ele está excluído ou não, o teste da AirBuilder e o JSON, não vale nem a pena a gente fazer isso aqui do zero. Aí tem o teste também, em relação ao agregado, verifica as informações, validações e etc. Mesmo sistema que a gente já estava trabalhando. Para o caso do test data builder não teve mudanças também, vamos ter as informações, aí tem os métodos estáticos para poder criar um diretor, criar um ator, criar vários atores, criar vários diretores ou criar cast members que acaba sendo o ator, porque o ator é o padrão, né? Está definido aqui enfim, tem os métodos também para poder ir mudando cada propriedade pronto. Temos as validações também a mesma história em relação ao repositório, nós vamos fazer uma, nós vamos poder fazer uma pesquisa de nome e por tipo também, vai ser a pesquisa idêntica ao que foi feito no microserviço anterior, porque no caso do Cast Member, vamos pensar ali na aplicação do assinante, vai ser muito importante que a gente tenha uma parte lá que permita que o assinante consiga pesquisar, às vezes ele não lembra o nome do filme, não lembra o nome do conteúdo, mas ele sabe ali o nome do ator, né?

**[04:02]** Então, pesquisar aqui pelo nome do ator vai ser interessante. Então a gente vai ter aquele search params especializado, que recebe as informações, faz a validação, trabalhando lá com aquele ID que nós criamos e pronto. Então a diferença do cast member para a categoria é que ele vai ter um, no caso do repositório, vai ser um repositório que vai ter lá o método de busca, né? E no caso do método de busca, eu vou ter até a implementação do Search by Criteria, tá? Beleza. Então, já vimos toda essa partezinha aqui. Eu vou deixar para as próximas aulas a gente ver a parte de infraestrutura depois de aplicação, mas aqui eu já quero aproveitar para poder mostrar uma mudança que eu fiz.

**[05:03]** de paginação, mas eu achei interessante que a gente passasse tanto por conta da questão do sort e da paginação usasse o sort para uns default que nós já temos então faz com que a gente consiga implementar aqui essa busca com os critérios, fazendo ordenação e paginação no repositório em memória a busca com os critérios, fazendo ordenação e paginação. No repositório em memória, eu fiz algumas mudanças também, essas mudanças estão aqui para baixo. Eu não tinha aplicado aqui no método delete o scope, e aqui, na verdade não era isso, porque eu não tinha acrescentado tanto aqui quanto ali embaixo qual era o tipo de dado.

**[05:53]** A mudança é essa. Na verdade já estava certo. Porque na hora que eu fui rodar o TSC no emit, opa, deixa eu voltar aqui. Na hora que eu fui rodar o TSC no emit, ele ficou chiando aqui por conta disso, eu não tinha visto então é uma mudança simples também mas a mudança em relação ao contrato repositório foi essa show de bola pessoal, então terminamos aqui o domínio e vamos para os outros depois a gente ir dando andamento aqui, que a gente vai ter uma aplicação bem bacana já está ficando bem legal com tudo isso que a gente viu, mesmo utilizando o mesmo framework a gente vai ter muitas coisas novas aí. Então é isso aí e até a próxima.

---

← [Implementando criteria pattern e scope para repositorios](../m06-use-cases-categoria/f345-m06-a09-implementando-criteria-pattern-e-scope-para.md) · [Camada infraestrutura - Cast Member](../m07-castmembers/f345-m07-a02-camada-infraestrutura-cast-member.md) →
