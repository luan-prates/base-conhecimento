---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Infra"
aula: 17
titulo: "Teste de integração do caso de uso de recuperar categoria"
duracao: "10:31"
status: transcrita
conteudo_id: 11158
video_id: "48f387b6-8ebf-4330-8023-85ba1c021bb3"
temas: []
---

# Teste de integração do caso de uso de recuperar categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Infra](f339-m09-infra.md)

← [Isolar datasets](../m09-infra/f339-m09-a16-isolar-datasets.md) · [Testando manualmente o elasticsearch e corrigindo bugs](../m09-infra/f339-m09-a18-testando-manualmente-o-elasticsearch-e-corrigindo.md) →

## Transcrição

**[00:00]** Agora o nosso próximo teste de integração é justamente o teste de integração onde o User Case recupera uma única categoria. Vamos testar isso e fazer algumas melhorias, alguma refatoração no nosso projeto. Então vamos começar aqui o nosso teste, só abrir aqui a nossa class só pra ver onde ela está localizada e tudo mais. Vamos fazer um teste de integração com o nosso User Case. Aqui com ele a gente pega a integração entre todos os nossos componentes, todos os nossos classes. Além de Feature, Core, nós já temos aqui a estrutura pré-definida, User Case, eu vou pegar o nome desse User Case, e eu venho aqui, crio um novo arquivo, User Case, teste, beleza.

**[00:49]** Eu já deixei esse User Case aberto aqui do lado, só pra facilitar a gente testar ele. Então, o que a gente vai testar ele? Vou copiar o nome dele aqui de novo, nome test, vamos testar esse cara. Então a primeira coisa que a gente faz nele aqui é criar um objeto dele. User Case, 7000, User Case, importei ele, aqui a gente tem que passar o repositório, então eu pego o nosso repositório, 1000, repositório, eu pego o repositório, aí nesse cara aqui a gente vai passar um stub, que a gente vai criar esse stub ainda.

**[01:39]** No nosso outro teste, a gente criou um stub com a classe anônima, porém agora, eu até poderia aproveitar esse cara no mesmo, nos dois. Como esse stub a gente pode lidar com ele em vários User Cases, o que a gente pode fazer? Eu posso vir aqui dentro de Feature, criar um novo diretório chamado Stubs, e eu vou chamar esse cara aqui de ElasticSearchStubs. Aí eu posso criar ele como classe, vou passar o Namespace, Namespace dele vai ser Testes, Feature, Feature, e Stubs, com todos os nossos Stubs criando aqui dentro.

**[02:27]** Eu vou criá-lo com a classe, com o mesmo nome do arquivo, e esse cara aqui vai implementar, então implementa a nossa Elastic Interface Client, implementou esse cara, tem que ter o nosso método search, vamos criar esse método search, e por enquanto vai retornar um array vazio. E como a gente vai precisar de dados aqui de forma dinâmica, eu vou definir aqui um construtor, public function, definir aqui o nosso construtor, e nele eu vou receber um array com os dados que é para responder, então DataResponse, eu vou declarar ele como uma propriedade aqui, como protected, toda vez que eu criar um novo objeto desse nosso Stub, precisa automaticamente passar esse carinha.

**[03:22]** E no final aqui, eu vou fazer o retorn, e diz DataResponse. A mesma coisa que a gente fez naquela classe anônima, porém agora a gente está fazendo com o Stub, de forma que eu posso aproveitar esse cara em vários UseCases, essa é a ideia. Beleza, aqui está ok, a gente já tem a dinâmica que eu preciso. Agora aqui, o que a gente faz? Pega o nosso Stub, recebe New, Elastic, Elasticsearch Stub, Elasticsearch Stub, e meus dados, por enquanto eu passo aqui um valor vazio.

**[04:08]** Eu passo aqui, veja que não dá erro, aqui a gente faz um hits, hits, retorna um hit, retorna outro hit, e aqui eu já poderia passar um valor, ou seja, um único registro. A gente tem aqui nesse DataSets, quando passa um único registro, que ele me retorna isso aqui, um número de hits, ele retorna um array com isso. Perfeito. Estou simulando um caso onde ele retorna um registro, depois a gente vai trabalhar com o DataSets para esse caso aqui também. Agora eu faço o UseCase, Execute, aqui a gente passa o New, que é até agora, Input, na realidade é Input, até agora, Passando um ID, e esse ID vai ser esse mesmo ID daqui.

**[05:09]** Até que é uma variável para duplicar esses valores. Enfim, aqui a gente tem um Response, e por hora, a gente simplesmente dá um DET nesse Response, para a gente ver o que tem de dados aqui. Vamos dar um CTRL J, vamos ver o que aconteceu, olha só, já me devolveu aqui certinho, um DTO de saída com os dados que eu passei lá. No caso, ele converteu a entidade que o repositório me retornou, para um objeto do tipo DTO, num padrão que a gente precisa. Depois fica mais fácil lidar com esses dados, se a gente normalizou os dados. Muito bom isso aqui. Então, o que eu poderia fazer aqui? Eu poderia fazer um EXPECT, faço um EXPECT, então no EXPECT, eu posso pegar aqui o nosso Response, aí eu poderia validar cada valor, verificar se ele realmente criou a categoria certinha.

**[06:09]** Então, eu pego aqui o ID, vê se ele bate com este ID ali, deixa eu só verificar se ele recebe o ID. O ID recebe isso daqui, perfeito? Então, eu passo o ID aqui, respondo com o ID, e aqui eu filtro pelo ID. O ID recebeu esse ID, para verificar se o valor não foi violado. Então, no segundo caso, eu vou pegar o NAME, e o NAME precisa bater com este NAME daqui. No segundo caso, eu pego a DESCRIPTION, verificar se abateu. E neste outro, e por último, nosso EXECUTIVE.

**[07:04]** Eu verifico se ele bate com isto aqui. Cancelar TRUE. Eu poderia também verificar se simplesmente é TRUE. Olha isso aqui, e passou certinho. Todas as nossas seções funcionaram certinho. Então, a gente tem este cenário aqui, onde eu retornei um registro, que é o que vai retornar. Vou pegar agora o segundo cenário, onde a gente tem um EXCEPTION. Para este segundo caso, como é um EXCEPTION, eu até poderia fazer um TRYCAT aqui, para verificar se todo o EXCEPTION é bonitinho. Por quê? Se o repositório dá uma exceção, eu tenho que ter a garantia que no meu USER CASE eu não travei a exceção. Isso significa o quê? Se eu fizer aqui um TRY, mando um TRYCAT aqui, faço um TRY, executo isso.

**[07:50]** E aqui eu travei a exceção, porque eu não deixei a exceção subir. Então, isso aqui está errado. Então, como que eu garanto isso? Eu quero garantir que este USER CASE não está travando isso. Vou dar um CTRL Z, no caso não está, mas eu tenho que ter um teste para garantir que não travou isto aqui. Beleza? Então, como que a gente faz isso? Se eu duplicar este teste aqui, eu acho que vai ser mais simples. Este aqui, deixa ele até em cima. Ou seja, se eu passo um valor inválido, eu não vou retornar nada, ou seja, vai retornar um array vazio.

**[08:53]** Eu posso até alinhar estes hits aqui, para ficar mais fácil esta leitura. Está mais simples isto aqui, né? Hit, retorna em outro hit, retorna um array vazio. Vou fazer o único alíneo. Então, o que é o nosso response para o único alíneo? Então, temos o nosso stub, passamos valores, repositório, beleza. Aqui eu passo um valor que nem existe, fakeId, e eu não preciso de uma assertão, porque aqui eu só espero que ele store um exception. Qual exception que eu espero que ele store? Se eu abrir aqui o nosso repositório, eu espero que ele store esta exception aqui, inclusive eu podia verificar até a mensagem.

**[09:46]** Eu quero verificar se ele store esta exception. No primeiro parâmetro eu verifico a exception, e no segundo a mensagem. Aqui eu quero verificar se ele store esta exception. Como eu estou passando um valor inválido, ele não encontrou, então retorna isto para mim. Vamos rodar este teste daqui. Passou! Funcionou certinho. Estou nesse primeiro cenário que ele store uma exception, caso eu passe o valor que não foi encontrado, e aqui eu passando o valor que foi encontrado, ele está retornando este valor, e com todas as informações corretas. É exatamente isso que a gente precisa. Então, com isso a gente fez o teste de integração, também nos nossos use cases de categoria. Isso aí, e bora para a nossa próxima aula.

---

← [Isolar datasets](../m09-infra/f339-m09-a16-isolar-datasets.md) · [Testando manualmente o elasticsearch e corrigindo bugs](../m09-infra/f339-m09-a18-testando-manualmente-o-elasticsearch-e-corrigindo.md) →
