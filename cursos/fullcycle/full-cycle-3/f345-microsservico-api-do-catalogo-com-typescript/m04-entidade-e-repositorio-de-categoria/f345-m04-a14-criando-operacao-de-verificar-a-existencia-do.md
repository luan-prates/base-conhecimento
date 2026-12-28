---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Entidade e repositório de Categoria"
aula: 14
titulo: "Criando operação de verificar a existência do documento no ES"
duracao: "06:15"
status: transcrita
conteudo_id: 13784
video_id: "b66813f1-0936-4a18-919a-3981968f3a92"
temas: []
---

# Criando operação de verificar a existência do documento no ES

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Entidade e repositório de Categoria](f345-m04-entidade-e-repositorio-de-categoria.md)

← [Construindo todas as consultas do repositório de categoria](../m04-entidade-e-repositorio-de-categoria/f345-m04-a13-construindo-todas-as-consultas-do-repositorio-de.md) · [Criando operação de atualização e exclusão de categorias](../m04-entidade-e-repositorio-de-categoria/f345-m04-a15-criando-operacao-de-atualizacao-e-exclusao-de.md) →

## Transcrição

**[00:00]** Salve, beleza? Continuamos com a nossa API do catálogo. Agora vamos implementar o método ExistsByIDs. Esse método foi feito no microserviço anterior e agora no contexto do Elasticsearch vai ter algumas configurações da consulta que vão ser interessantes para a gente continuar aprendendo mais coisas do Elasticsearch. Então, bora lá. O objetivo desse método, como foi feito lá no microserviço, no outro microserviço, é passar uma coleção de IDs como objetos de valores e ele retornar os IDs que existem e os que não existem. A gente sabe, quem consultar sabe muito bem o que existe e o que não existe. Então, nós temos aqui uma consulta que é idêntico ao que a gente já fez na aula anterior, então eu estou passando essa lista de IDs aqui para IDs com values é como se fosse um R-Indy, um banco tradicional, e também colocando aqui de praxe apenas que os documentos tem que ser do tipo category usando must, então isso aqui é um end, só vai retornar os documentos se isso aqui for, as duas critérios forem verdadeiros, e aqui embaixo vou pegar os documentos, e aí inclusive, isso aqui eu até peguei de outra coisa que eu tenho, vou até mudar aqui pra, agora que eu tinha visto, de gênero para categoria e aqui também para categoria.

**[01:38]** Então, aqui eu faço um mapa de todos que existem, pegando os documentos consultados. Então, converto aqui para o objeto de valor, passando aqui a gente vai resolver esses errinhos aqui na aula, e depois eu filtro, a mesma lógica do findById que a gente fez na aula passada, a gente usa ali o sum negado, para que eu filtre os que não são existentes, ou seja, que ele não encontrou nada aqui, então ele vai ser incluído aqui nessa variável e a gente retorna as duas. Primeira coisa, se eu deixar a consulta sem esse source igual a falso, ele vai acabar retornando os dados do documento. A gente só quer ver se existe ou não.

**[02:24]** Então a gente está falando aqui sobre performance. Então estou carregando esses documentos, isso tem um custo de memória, tem custo de processamento, então se eu não carrego o source que são os dados, acaba ficando mais leve. E aqui quando eu coloco esse source igual a false, ele dá um erro de TypeScript aqui, inclusive são aqueles erros que são difíceis de identificar, mas o que de fato está acontecendo aqui? Ele está falando que o source, se eu olhar o tipo dele, ele é uma string ou uma coleção de strings. Aqui no source eu consigo falar assim, eu quero que você retorne apenas tais campos ali do documento. Então ele pega somente aqueles campos, como se você estivesse fazendo um select lá com os campos que você quer. Mas ele aceita também o false. E tem um erro de tipagem ali.

**[03:19]** Então a gente se recorre mais uma vez ao n, ou eu posso simplesmente também colocar aqui um expectError source nb.AbulionType aqui caso teria que ser aqui em cima isso aqui não seria legal porque se tivesse algum outro erro aqui ele acabaria o caso seria colocar um N aqui mesmo a gente testa pra ver qual seria a melhor solução agora aqui ele está falando que o ID pode ser string como pode ser undefined, que a gente vai receber ele?

**[04:06]** Então, na verdade aqui eu tenho que converter ele para string. Eu não posso fazer o assertion no ali porque a gente tem que forçar aqui para string. Beleza. Então nós temos aqui o nosso método e aqui já tem o teste também, que é algo que a gente já fez lá no microserviço anterior. Cria-se aqui uma categoria com... Test Data Builder. Aí eu estou fazendo a inserção dela aqui duas vezes. Aí eu faço a consulta aqui... Do Categor ID. do categor id, ele vai falar, na verdade esse aqui não tem, porque eu inseri duas vezes, né? Eu vou inserir uma vez só.

**[04:56]** Aí eu faço aqui a consulta, ele vai ter que ter aqui o exist 0, aí depois a gente vai acabar criando aqui dois IDs, ele vai falar que existe Z0, se eu estou fazendo aqui a consulta desses dois que não correspondem a categorias. E aí já tem aquele toBeValueObject, para ver se os dois valores aqui correspondem aos dois valores, os objetos de valores. E agora se eu fizer a consulta aqui de um existente e de um não existente, então vou ter que ter uma posição no Exists e uma posição no Not Exists. Então vamos rodar aqui. Beleza. Inclusive eu acho que eu esqueci um console.log aqui. Algum console.log perdido? Não. E tem esse carry que estava aqui em cima. Show de bola. Então nós já temos essa parte aqui pronta. O que está faltando para a gente poder fechar? Nossa opositor foi criado aí bem rápido. Está faltando aqui o Update, Delete e o Get Entity. Vou até aproveitar e já colocar aqui o próprio Category.

**[06:06]** Faltam esses dois aqui também que, com o que a gente já sabe, já fica mais fácil de fazer. Então, pessoal, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Construindo todas as consultas do repositório de categoria](../m04-entidade-e-repositorio-de-categoria/f345-m04-a13-construindo-todas-as-consultas-do-repositorio-de.md) · [Criando operação de atualização e exclusão de categorias](../m04-entidade-e-repositorio-de-categoria/f345-m04-a15-criando-operacao-de-atualizacao-e-exclusao-de.md) →
