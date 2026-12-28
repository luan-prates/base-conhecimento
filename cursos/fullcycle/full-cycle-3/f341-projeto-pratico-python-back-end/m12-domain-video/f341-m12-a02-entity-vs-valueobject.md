---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Domain Video"
aula: 2
titulo: "Entity vs ValueObject"
duracao: "05:18"
status: transcrita
conteudo_id: 12593
video_id: "48f3979b-30b8-433d-a740-1c7720a86450"
temas: []
---

# Entity vs ValueObject

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Domain Video](f341-m12-domain-video.md)

← [Entendendo o Domínio](../m12-domain-video/f341-m12-a01-entendendo-o-dominio.md) · [Entidade Video](../m12-domain-video/f341-m12-a03-entidade-video.md) →

## Transcrição

**[00:00]** Antes da gente começar a implementar o vídeo em si, eu queria brevemente falar com vocês sobre o conceito de entidades e Value Objects, ou objetos de valor. Eu acredito que talvez vocês já tenham visto isso em outros cursos, ou até quem já ouviu um pouquinho falar de DDDs talvez já tenha trabalhado com isso. Então eu queria fazer essa aula bem curtinha, com uma breve revisão sobre esse assunto. Então aqui, a gente tem duas classes, né? Eu criei uma classe User e uma classe Monetary Value, para representar um valor de dinheiro. Então você percebe aqui que o User tem, por exemplo, um ID e um nome, enquanto o Monetary Value vai ter um valor, que seria o quanto de dinheiro realmente está representando, e Currency, que seria qual é a moeda daquele valor. Por exemplo, pode ser real, pode ser em dólar, ou peso, ou qualquer coisa assim. E qual é a diferença entre esses dois objetos?

**[00:48]** Então claro que isso vai depender do domínio, de como você modela o seu sistema, mas em geral, quando a gente fala de usuário, o usuário é representado não apenas pelos seus atributos, mas aqui a gente tem, por exemplo, um identificador único daquele usuário, de maneira que eu possa ter dois usuários com o mesmo nome, mas eles não serem necessariamente a mesma pessoa. Isso pensa em qualquer coisa, por exemplo, você pode ter duas pessoas com o mesmo nome e elas não serem a mesma pessoa. Isso significa que a gente pode ter múltiplas instâncias de usuário, que mesmo tendo os mesmos valores em si, eles só vão ser diferenciados pelo seu ID. E é isso que a gente fez com as nossas entidades, eu não sei se você lembra, que inclusive a gente abstraiu para uma entidade abstrata, e nessa entidade abstrata a gente colocou um ID.

**[01:36]** Ou seja, todo mundo que herdar dessa entidade abstrata, essa classe que herdar disso, vai ser considerada uma entidade, e por isso também vai ter um identificador único. E não só isso, especialmente a igualdade entre elas, lembra que a gente implementou o equals do Python, não vai ser considerando todos os atributos, mas apenas o ID. Opa, pera aí que eu voltei demais aqui, então vamos apagar isso aqui. Seria algo assim, claro que a gente também faz aquele teste de classe para ver se os dois são do mesmo tipo, mas em geral, quando a gente fala de entidades, a gente está comparando elas pelo seu identificador. Ou seja, se eu tenho um usuário, por exemplo, o usuário Gabriel, e caso eu vá depois e altere o meu nome, aqui talvez o nome fique estranho, mas suponha que aqui também tem age, que é um inteiro, e caso eu altere a minha idade, por exemplo, fui corrigindo o sistema a minha idade, eu não deixo de ser aquele mesmo usuário, eu continuo sendo a mesma entidade, só com um atributo agora diferente, um atributo que foi alterado, tá bom?

**[02:38]** Quando a gente fala de Value Objects, a história é um pouco diferente, eles até podem ter sim um identificador único, se você quiser, não tem problema nenhum, inclusive os nossos Value Objects a gente vai adicionar um identificador único, especialmente porque a gente vai querer persisti-los no banco de dados, mas o mais importante é que a igualdade entre eles é através do valor de todos os seus atributos, porque, pensa comigo, se eu tenho aqui R$10, e eu tenho uma outra instância que também é R$10, ou seja, a minha Currency é o real e o valor é R$10, elas não são exatamente a mesma coisa? Então é aqui que entra essa questão do Value Object, significa que você pode pegar esses dois objetos e compará-los pelos seus atributos, apenas pelo valor dos seus atributos, e inclusive significa que, se você pega uma dessas instâncias, por exemplo, veja que eu tenho a instância A aqui, Monetary Value, R$10, e eu tenho a instância B, Monetary Value, R$10 também, isso aqui tem que ser verdade, tá bom?

**[03:37]** Então isso aqui tem que ser true, e se eu faço algo como, agora, B.value igual a 20, isso aqui não pode ser mais true, obviamente, isso aqui tem que ser falso. Então é só isso que eu queria falar com vocês sobre Value Objects, porque a gente vai utilizar alguns quando a gente estiver implementando aqui o nosso vídeo, beleza? E vocês vão perceber justamente essa diferença aqui. Aqui neles eu não vou implementar uma igualdade que compara o id, eu vou inclusive utilizar a própria igualdade padrão do Dataclass, que por padrão compara já justamente todos os atributos daquela instância, tá bom? Então ela vai pegar as duas instâncias e vai comparar o atributo delas. E mais do que isso, a gente vai fazer com que os nossos Dataclass, que representem Value Objects, sejam frozen, o que que significa?

**[04:28]** Significa que a gente não consegue fazer isso aqui, por exemplo. Uma vez criada aquele meu Value Object, eu não consigo alterar um atributo dele. Isso garante que a gente cometa menos erros de sem querer acabar alterando o atributo, por exemplo, eu vir aqui, alterar o meu Monetary Value do A, e futuramente eu tentar comparar A com uma outra instância de Monetary Value, que tem 10 e BRL, isso evita que eu sem querer tenha alterado o meu A e agora ele vai dar falso porque ele na verdade estava com o valor 9 ou algo assim. Enfim, então geralmente, quando a gente está falando de Value Objects, a gente normalmente não tem um ID, mas no nosso caso a gente vai utilizar porque a gente vai querer isso para persistência também, mas o mais importante é eles serem imutáveis, que isso facilita você cometer menos erros, e que a igualdade entre dois Value Objects se dá especificamente pelos seus atributos, beleza?

---

← [Entendendo o Domínio](../m12-domain-video/f341-m12-a01-entendendo-o-dominio.md) · [Entidade Video](../m12-domain-video/f341-m12-a03-entidade-video.md) →
