---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Entidade Category"
aula: 11
titulo: "Refatoração com dataclasses"
duracao: "05:25"
status: transcrita
conteudo_id: 12296
video_id: "680a858a-0080-426b-b7d6-790f5ae8d4a5"
temas: []
---

# Refatoração com dataclasses

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Entidade Category](f341-m03-entidade-category.md)

← [Identidade da nossa entidade](../m03-entidade-category/f341-m03-a10-identidade-da-nossa-entidade.md) · [Código-Fonte](../m03-entidade-category/f341-m03-a12-codigo-fonte.md) →

## Transcrição

**[00:00]** A gente passou bastante tempo escrevendo testes pra nossa classe e agora a gente pode finalmente colher os benefícios disso. Um desses benefícios é que a gente pode refatorar a nossa classe com muito mais confiança, porque a gente garantiu que o comportamento dela continua funcionando por causa dos nossos testes. E uma das pequenas refatorações, mas que vai ajudar muito a gente, principalmente quando a gente começar a escrever mais entidades ou Value Objects ao longo do curso, é utilizar o Data Class ao invés de utilizar o construtor padrão do Python, digamos assim. E você vai ver que utilizar o Data Class é muito simples e, na verdade, ele é o que a gente chama de Synthetic Sugar, que nada mais é do que uma, aqui a tradução seria açúcar sintático, e ele significa que ele só muda como você escreve, mas o comportamento continua sendo o mesmo. Então, geralmente, é só uma facilidade pra gente escrever a mesma linha de código, mas que no fim das contas o compilador transforma no mesmo resultado final, beleza?

**[00:54]** Então, pra utilizar o Data Class, você simplesmente vai decorar a sua classe colocando esse arroba, Data Class, aqui em cima dela, e vamos importar do módulo Data Classes, então vou adicionar from Data Classes import Data Class, e agora a gente pode tirar esse init e mudar tudo isso, na verdade, pelo seguinte, eu vou deixar comentado só pra gente ver depois a diferença, a gente vai aqui, ao invés de colocar self, name, id, e depois atribuir cada um desses valores ao meu atributo, eu vou simplesmente declarar aqui direto assim. Olha só, name é uma string, ou seja, name dois pontos string, eu vou colocar coisas como descrição, por exemplo, é uma string também, e por padrão recebe ela como string vazia, eu vou colocar isActive é um booleano, então é um bool, e por padrão recebe true, e aqui a gente tem o nosso id, e ele vai ser um pouquinho diferente porque a gente não pode simplesmente colocar algo como igual essa função, porque isso significa que essa função vai ser executada apenas uma vez quando o Python estiver importando essa nossa classe, ou esse nosso módulo, e isso não é o que a gente quer, a gente quer que toda vez que uma instância da categoria é criada, a gente precisa chamar essa função aqui, então pra fazer isso, a gente precisa utilizar o default factory, então na verdade ele vai ser o seguinte, deixa eu consertar aqui a sintaxe, ele vai ser um field, que é um outro atributo do nosso data classes, e aqui você vai falar default factory igual, e você passa a referência da sua função, sem chamar a sua função, isso é importante, e esse comportamento é o mesmo que você precisa pra quando você estiver declarando um atributo

**[02:38]** como uma lista, ou algo assim, que no seu construtor você quer que seja uma nova lista criada, e não quando a classe está sendo importada, mas quando o seu construtor está sendo chamado, e esses detalhes, eu não vou ficar entrando muito aqui, eu então preciso que vocês confiem em mim agora, mas eu vou deixar o link pra documentação do dataclass, e até explica também um pouquinho mais sobre esse default factory, recomendo que vocês leiam, explica um pouco sobre até como a inicialização do Python funciona, quando a gente estiver fazendo por exemplo, injeção de dependência, a gente não chama a função diretamente no construtor, a gente pode passar uma referência naquela função, enfim, vários detalhes que a gente não precisa entrar agora aqui, beleza? Então com isso, eu espero que ao executar os meus testes, a nossa classe continue passando os testes, deixa eu rodar aqui, opa, não é assim que executa, eu vou abrir aqui a nossa seção de testes, tá bom?

**[03:27]** E vou executar todos de novo aqui, no meu projeto, e olha só, alguns falharam, vamos ver o que aconteceu? Deixa eu voltar, ó, did not, por exemplo, aqui, teste, qual que é isso aqui? Test name must have less than 255 characters, tá bom? Então isso falhou, por que isso falhou? Porque agora, a gente antes tinha esse init, chamando o self.validate, e agora eu não tenho mais aqui, porque você está vendo que eu estou declarando os atributos diretamente na minha classe. Então, o que eu preciso, na verdade, é chamar o post init, que é um método especial dos nossos data class, tá bom? Que vai ser literalmente chamado após o init ser chamado, então aqui sim eu chamo o self.validate, e eu vou agora executar os meus testes de novo, e eu espero bastante que eles estejam passando.

**[04:15]** Olha só, todos os testes passaram, então assim a gente conseguiu utilizar uma sintaxe muito mais simples, olha só, temos aqui, sei lá, 7 linhas de código, talvez, e geralmente quanto menos código, melhor, esse tipo de coisa, e que vai facilitar a nossa vida, no fim das contas, tá bom? Quando a gente estiver escrevendo mais entidades, a gente vai sempre tentar buscar essa sintaxe pra data class, tem diversas outras coisas que a gente pode mudar aqui no data class, a gente pode fazer ela ser imutável, por exemplo, pode fazer ela ter um hash por padrão, mas mais uma vez, aqui o foco é a gente primeiro aprender essa sintaxe, pra mais pra frente, quando a gente for precisar, a gente vai introduzindo mais e mais conceitos sobre ela. E com essa pequena refatoração, a gente conclui, finalmente, a nossa entidade de categoria, mas ainda falta muita coisa sobre o nosso domínio de categoria, a gente simplesmente se preocupou com a nossa entidade, mas a gente ainda tem, justamente, interações que acontecem com essa entidade, por exemplo, como que eu vou criar uma nova categoria, como que eu vou listar nossas categorias, como que eu vou buscar categoria de acordo com um certo nome, por exemplo, ou com uma certa oceana atativa ou não, como eu vou deletar e editar, a gente vai começar a ver tudo isso no próximo módulo, e aí sim nosso projeto vai ficar ainda mais interessante.

---

← [Identidade da nossa entidade](../m03-entidade-category/f341-m03-a10-identidade-da-nossa-entidade.md) · [Código-Fonte](../m03-entidade-category/f341-m03-a12-codigo-fonte.md) →
