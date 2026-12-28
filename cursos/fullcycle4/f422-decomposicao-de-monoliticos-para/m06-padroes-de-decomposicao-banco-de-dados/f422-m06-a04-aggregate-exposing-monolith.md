---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Decomposição de monolíticos para microsserviços"
modulo: "Padrões de Decomposição - Banco de dados"
aula: 4
titulo: "Aggregate Exposing Monolith"
duracao: "04:49"
status: transcrita
conteudo_id: 17045
video_id: "4c592cf3-af17-425d-abb0-9cfc48a40a94"
temas: []
---

# Aggregate Exposing Monolith

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Decomposição de monolíticos para microsserviços](../f422-decomposicao-de-monoliticos-para.md) › [Padrões de Decomposição - Banco de dados](f422-m06-padroes-de-decomposicao-banco-de-dados.md)

← [Database Wrapping Service](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a03-database-wrapping-service.md) · [Change Data Ownership](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a05-change-data-ownership.md) →

## Transcrição

**[00:00]** Pessoal, se o nosso banco de dados não é acessado por nenhuma outra aplicação a não ser o nosso próprio Monolith, ou seja, se nós temos controle total sobre aquele banco de dados, então nós podemos pensar na decomposição do mesmo, tá? Nós podemos pensar agora em dividir esse banco de dados. Bom, o primeiro padrão que pode nos ajudar com isso é esse padrão aqui, o Aggregate Exposing Monolith ou Monolith Expositor de Agregados. Vamos tentar aqui entender a ideia desse padrão, tá? Quando nós extraímos um microserviço, muitas vezes é necessário que a gente continue acessando informações, agregados, que continuam sendo gerenciados pelo monolito. Bom, nesses casos, o monolito, ele precisa expor um serviço que ele permita o acesso a esses agregados para que a gente não tenha uma dependência direta do banco de dados do monolito.

**[00:47]** para que a gente converse com essas informações, acesse essas informações via serviço e não via banco de dados, porque é esse o nosso objetivo. Nós não queremos compartilhar aquele banco de dados com nenhum outro serviço, tá? Vamos para um exemplo. Nós tínhamos ali na nossa aplicação, na aplicação prática que nós vimos na sessão anterior, o bounded context de catálogo. Dentro desse bounded context nós tínhamos o serviço de tarifas, né, que calculava o preço de uma determinada hospedagem. Agora eu gostaria de imaginar aqui com vocês se nós fôssemos extrair esse microserviço de tarifas de dentro do de catálogos, tá? Então a gente faria uma divisão desses de catálogos. Agora a gente vai ter um microserviço que simplesmente calcula os valores, calcula as tarifas, já que essa é uma operação um pouco complexa. Mas o que é interessante aqui nesse microserviço é que nós não precisamos persistir informações, tá?

**[01:43]** basta nós consultarmos os tipos dos quartos, as informações relacionadas ao hotel e ao quarto. Então, nós utilizamos as informações que nós temos, as regras de negócios que nós temos para fazer o cálculo. Bom, nesse caso, o microserviço de tarifas precisa acessar informações dos quartos, como eu disse. Porém, as informações dos quartos são gerenciadas pelo monolito. Essas informações estão lá no banco de dados do nosso monolito. Bom, nesse caso a comunicação precisa ser feita através de um JRPC, por exemplo, ou então de uma API REST, precisa ser feita ou ser feita via serviço e não através de acesso direto ao banco de dados, beleza? Então, se o nosso monolito não possui uma API que exponha essas informações, nós vamos precisar, antes de realizar a extração daquele microserviço, nós precisamos de colocar naquele monolito algum serviço que vá expor as informações de quartos da forma como o microserviço de tarifas vai precisar. Beleza? Porque agora o microserviço de tarifas é independente e ele não pode, de forma alguma, acessar aquele banco de dados do monolito.

**[02:56]** Então, nós podemos criar para isso um DRPC. Eu tenho aqui um diagrama que ilustra mais ou menos, né? Nós temos aqui um monolito, temos a API de quartos, que caso não exista, precisa ser implementada. Caso você não tenha possibilidade de trabalhar nesse monolito, você pode, às vezes, pensar em criar um wrapper, igual nós vimos aí na aula anterior, um serviço que faz um proxy, vamos dizer assim, para esse monolito. E o monolito acessa o banco de dados do monolito, né, com todas aquelas informações de todos os agregados, inclusive com as informações do agregado de quartos. E aí o microserviço de tarifas, após ele ser extraído, né, ou durante a extração, vocês precisam pensar aí na refatoração desse microserviço para que agora ele não acesse diretamente esse banco de dados, mas converse com o monolito via API para que não haja esse acoplamento com esse banco de dados. Beleza? Então, em termos de implementação, não tem muito aqui do que a gente possa mostrar, porque nós vimos na sessão anterior algumas técnicas de como a gente pode trabalhar com comunicação entre esses serviços. Nós vimos ali, por exemplo, em Parallel Run, uma forma que nós temos de realizar chamadas HTTP. Então, realmente não tem muito segredo. Essa comunicação entre serviços aqui é algo simples e como ela acontece basicamente do lado do microserviços, somente o microserviço de tarifas que vai ter uma refatoração maior para substituir aquelas queries, aquelas consultas no banco de dados, agora por chamadas HTTP ou gRPC. No monolito, Também não haverão tantas alterações caso já existam as APIs, caso a API de quartos já esteja disponível. Caso não esteja, sim, a gente precisa criar aí essa API para expor as informações necessárias para o microserviço de tarifas.

---

← [Database Wrapping Service](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a03-database-wrapping-service.md) · [Change Data Ownership](../m06-padroes-de-decomposicao-banco-de-dados/f422-m06-a05-change-data-ownership.md) →
