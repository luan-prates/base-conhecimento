---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Entidade Category"
aula: 8
titulo: "Validação do nome Category"
duracao: "07:12"
status: transcrita
conteudo_id: 12303
video_id: "2397ef3e-1fb2-41cb-a5b0-b94aec33b620"
temas: []
---

# Validação do nome Category

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Entidade Category](f341-m03-entidade-category.md)

← [Implementando Change Category](../m03-entidade-category/f341-m03-a07-implementando-change-category.md) · [Implementando activate Category](../m03-entidade-category/f341-m03-a09-implementando-activate-category.md) →

## Transcrição

**[00:00]** Na última aula, a gente implementou o método UpdateCategory, tá bom? E a gente percebeu um probleminha aqui no final, que a gente tá com a nossa validação de nome, olha só, aqui e duplicada aqui também. E na verdade, eu percebi outra coisa, que a gente esqueceu de uma outra validação do nome, mas que a gente vai ajeitar já já. Então, primeiro, vamos resolver esse problema aqui, simplesmente criando um método Validate, tá bom? Aqui dentro. E esse método, ele vai justamente agregar ou agrupar as validações da nossa entidade. Então, aqui você pode ver que o nosso próprio copylist já resolveu pra gente, olha só, name must have less than 256 characters, na verdade, eu vou até trocar essa mensagem aqui para name cannot be longer than 255.

**[00:46]** Então, só pra ficar mais claro, a gente lê 255, 255, lê 255 aqui também, e agora o que que eu vou fazer? Eu vou chamar esse Validate toda vez que eu fizer uma mutação, ou seja, toda vez que eu alterar a minha entidade de alguma maneira, eu vou chamar o Validate pra garantir que a minha entidade continua íntegra, ou seja, que ela continua sendo uma entidade válida. Então assim, eu consigo agrupar as nossas validações em apenas um lugar. Então aqui eu troquei o meu Validate, tá bom? Desculpa, eu troquei o meu método pelo meu Validate, e teoricamente era pros nossos testes continuarem passando se eu não tivesse alterado o... opa, não é mais roda, clicando aqui, eu tenho que vir aqui em Testing, eu vou executar os nossos testes, e você vai ver que alguns falharam, e é interessante que eles falharam, justamente porque o nosso nome, ou melhor, a nossa mensagem de erro, mudou.

**[01:42]** Vamos ver aqui o que ele tá falando, olha só, o padrão não bateu, ou seja, name must have less than 256, e agora é, na verdade, que o nome não pode ser maior que 255. Então vamos atualizar o nosso teste, com essa mensagem de erro aqui, que bom que ele falhou, significa que realmente eu alterei algo, e ele tem que continuar funcionando, então, desculpa, e era pra ele quebrar, como esperado, eu mudei a minha mensagem de erro, e agora falta eu atualizar também aqui no meu Update Category, vamos lá. Agora, ao invés de name must have less, eu vou dizer que o nome não pode ser maior que 255, vamos executar os nossos testes aqui de novo do projeto inteiro, e verificar que todos passaram, olha só, perfeito, tá bom?

**[02:28]** E lembrando que você pode executar, ou clicando aqui, ou indo no terminal, e digitando o seu arquivo inteiro, tá bom? No fim das contas, clicando aqui no VS Code é só um atalho pra executar o nosso PyTest, passando o nome do nosso arquivo de teste. Então, se você tiver problema configurando, não quiser resolver isso agora, você pode ir para o terminal, PyTest, e passar o nome do seu arquivo que vai resolver o seu problema e vai executar os nossos testes, beleza? E eu falei que faltava um probleminha agora, que o nosso nome tem que ser providenciado, e olha só, vamos fazer o seguinte, vamos verificar aqui, vamos criar aqui embaixo, vamos lá. PyTest cannot create category with empty name, porque se eu disse que o nome é necessário ser passado, significa que isso aqui deveria, vamos lá, PyTest.raiseValueError, exatamente, perfeito.

**[03:28]** Então vamos lá, significa que isso aqui deveria lançar uma exceção, certo? Porque não era pro nome ser criado vazio. Vamos rodar? Falhou, não lançou essa exceção. Por quê? Porque eu disse que o nome, ou melhor dizendo, quando eu coloco o name aqui no meu init, eu estou falando o seguinte, esse argumento tem que ser passado, mas em momento nenhum eu estou validando que esse argumento é realmente algum valor. Então eu vou fazer o quê? Eu vou vir no meu validate e vou dizer, olha, len self.name maior que 255, o nome não pode ser maior que 255, ou if len self.name igual ou igual a zero. Eu vou colocar name cannot be empty. Você pode fazer isso se você quiser verificar se o valor do nome é só um valor, digamos, false, com um y no final, ou seja, se ele for none, se ele for vazio, se ele for zero, coisa assim, você também pode dizer if not self.name, ok?

**[04:28]** Essas duas opções são válidas, ou você pode colocar aqui len self.name igual a zero. Essa da direita é um pouco mais específica para uma string, e essa outra é bom porque ela vai funcionar tanto se for uma string vazia, quanto se for o objeto nulo, tá bom? Então o not nulo vai retornar true, ou seja, isso aqui vai lançar uma exceção. Então se o name não for providenciado, teoricamente, ou melhor, se ele for um valor vazio ou for um valor nulo, ele é para retornar um value error dizendo que o name não pode ser vazio. Então vamos rodar o nosso teste aqui de novo e verificar que ele passou. Perfeito, olha só, verdinho, terminou de rodar os nossos testes, e a gente sabe que a gente agora tem isso aqui consolidado no validate, tá bom?

**[05:14]** Então quando eu crio meu nome, isso aqui vai acontecer, ou desculpa, quando eu tento criar uma entidade, categoria, com o nome vazio, esse erro vai acontecer, e eu vou dizer que também, olha só, testCannotUpdateCategory, vamos trocar aqui, withEmptyName, e como o nosso método changeCategory aqui embaixo, ou melhor, updateCategory, desculpa, já está chamando o validate, significa que aqui também é para esse teste passar, vamos ver? Perfeito, passou, significa que tanto a criação quanto a atualização da nossa categoria estão criando categorias válidas, estão rodando as nossas validações, beleza? E um ponto importante é que a gente vai ver mais pra frente como extrair essas validações de uma maneira mais específica, mas não precisa se preocupar com isso agora, tá ótimo deixar essas validações aqui, tá bem claro o que está acontecendo, e é interessante inclusive que você tenha testes para o seu método validate, tá bom?

**[06:13]** Aí você garante o que? O princípio da responsabilidade única até para os seus testes, os seus testes ficam muito mais claros e você não precisa ficar validando todas as suas condições em todos os testes. Por fins didáticos, a gente acabou fazendo isso tanto no create quanto no update, mas normalmente a gente teria o create e o update só verificando que o validate está sendo chamado, ou seja, você poderia verificar que só alguma validação está acontecendo, mas se aqui a gente tivesse 10 validações, a gente não precisaria ficar testando as 10 validações tanto no update quanto no create, a gente poderia ter todos esses testes concentrados no método validate, beleza? Mas enfim, como eu disse, isso é uma questão até mais de design, de quem está escrevendo os testes, como essa pessoa prefere, se ela prefere ter mais testes explícitos ainda que redundantes ou ter testes mais enxutos ali, não é um grande problema se você quiser seguir um caminho ou outro, tá bom?

**[07:03]** Então com isso a gente viu como escrever testes para a nossa categoria, ela está ficando mais interessante, mas ainda tem outro comportamento que a gente vai adicionar a ela na próxima aula.

---

← [Implementando Change Category](../m03-entidade-category/f341-m03-a07-implementando-change-category.md) · [Implementando activate Category](../m03-entidade-category/f341-m03-a09-implementando-activate-category.md) →
