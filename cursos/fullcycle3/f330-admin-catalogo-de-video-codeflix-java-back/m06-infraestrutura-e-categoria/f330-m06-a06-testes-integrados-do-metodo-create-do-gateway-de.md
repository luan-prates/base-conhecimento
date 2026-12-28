---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infraestrutura e categoria"
aula: 6
titulo: "Testes integrados do método create do gateway de categoria"
duracao: "06:12"
status: transcrita
conteudo_id: 8421
video_id: "5a68bb32-788d-4261-98de-c7e021984bd8"
temas: []
---

# Testes integrados do método create do gateway de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infraestrutura e categoria](f330-m06-infraestrutura-e-categoria.md)

← [Criando a estrategia para testes integrados de banco de dados](../m06-infraestrutura-e-categoria/f330-m06-a05-criando-a-estrategia-para-testes-integrados-de.md) · [Implementando o método create do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a07-implementando-o-metodo-create-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai começar a criar os testes e depois a implementação de cada método do nosso MySQL Gateway de categoria. Bora lá? Bom, então eu vou abrir aqui a minha project. Vou expandir o meu projeto. Infrastructure, Search, Test, Java, Category. E a gente tem aquele arquivo que a gente criou nas últimas aulas. Então, ele por enquanto só tem uma informação do Gateway, a informação do Repository e aqui um teste de que injetou as dependências corretamente. E a gente vai criar um novo teste aqui. A gente até pode deixar esse teste das dependências. Não é muito comum, mas não tem problema. Vamos deixar ele aí.

**[00:46]** Vamos remover esse teste e vamos começar com o primeiro teste que é Given a valid category when calls create should return a new category. Beleza, então o primeiro de todos a gente vai criar uma categoria. Então, aqui é a receitinha de bolo. A gente já fez bastante desses testes lá na parte de caso de uso. Então, expected name, you miss expected description, a categoria mais assistida e final var expected is x.

**[01:48]** Acertou. Beleza, então a gente vai chamar agora o category newCategory passando os nossos parâmetros, identar o código, assinalar para uma variável e final var. Então, agora a gente tem aqui a nossa categoria e o que a gente precisa fazer é, antes de chamar o nosso MySQL Gateway, a gente vai fazer uma verificação assert equals. De que a gente não tem nada persistido no banco. É obrigatório essa verificação? Não, mas é interessante para garantir que nenhum side effect vai afetar o nosso teste.

**[02:40]** Então, primeiro a gente verifica que a gente não tem nada no banco, depois a gente chama o nosso category gateway passando a nossa categoria e esse gateway ele gera uma variável. Então, var actualCategory e essa variável a gente vai usar para acertar as informações que foram retornadas do gateway. Então, por exemplo aqui, assert equals 1, então agora a gente deveria ter 1 informação já no banco e não mais 0 e agora a gente vai começar a fazer os assert equals com base em cima do nosso actual gateway aqui. Então, por exemplo, getName deveria ser a mesma coisa. Opa, getName, o getDescription, agora a gente tem aqui o isActive, beleza.

**[03:48]** Agora a gente tem a category.createdJet igual ao createdJet que voltou, o getUpdatedJet também deveria ser a mesma coisa e o getDeletedJet deveria ser a mesma coisa. E a gente faz um assert de NULL aqui. Então, eles são iguais e a gente acerta aqui um NULL, beleza. Bom, com isso aqui a gente já está acertando, faltou o id, então waycategory.getId deveria ser o mesmo que o id que voltou da chamada para o gateway e essa aqui é uma parte dos asserts.

**[04:42]** Como não vamos fazer um teste específico para conversão do nosso querido aCategory para entidade e retorno, a gente já vai testar tudo aqui. Então, uma coisa é o teste que voltou da chamada do gateway, outra coisa é o teste do que foi persistido de fato. E aí isso aqui a gente vai testar também, vai fazer também aqui agora o assert dele. Então, findById e category.getId, .get porque ele retorna um óptimo, mas pra gente é indiferente. AnEntity, a gente já pode colocar actualEntity, e aqui é getId, .getValue, beleza.

**[05:39]** Agora a gente vai fazer os mesmos asserts aqui, vou até copiar e colar, a gente não precisa ficar fazendo na raça, vou colocar aqui e aqui só aponto .getValue porque a comparação é do valor. E aí beleza, agora sim a gente tem uma switch de teste com bastante assertions, vamos executar esse teste que vai falhar porque a gente ainda não implementou. E na próxima aula a gente começa a implementação do método create de fato, combinado? Vejo vocês na próxima aula.

---

← [Criando a estrategia para testes integrados de banco de dados](../m06-infraestrutura-e-categoria/f330-m06-a05-criando-a-estrategia-para-testes-integrados-de.md) · [Implementando o método create do gateway de categoria](../m06-infraestrutura-e-categoria/f330-m06-a07-implementando-o-metodo-create-do-gateway-de.md) →
