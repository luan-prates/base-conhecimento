---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Entidades"
aula: 6
titulo: "Princípio da autovalidação"
duracao: "09:15"
status: transcrita
conteudo_id: 7640
video_id: "90f28323-c818-49bd-811d-a44e35ee6193"
temas: []
---

# Princípio da autovalidação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Entidades](f319-m03-entidades.md)

← [Consistência constante em primeiro lugar](../m03-entidades/f319-m03-a05-consistencia-constante-em-primeiro-lugar.md) · [Entidade vs ORM](../m03-entidades/f319-m03-a07-entidade-vs-orm.md) →

## Transcrição

**[00:00]** Bom pessoal, uma das coisas que a gente falou no vídeo anterior, e eu tô indo bem passo a passo, não sei se tá percebendo galera, talvez possa tá parecendo tudo muito básico pra você, a gente tá numa classe de 20 linhas, mas acredite, as coisas vão começar a se encaixar porque a gente logo logo vai começar a falar de outros elementos, mas esses conceitos eles são extremamente importantes. Então o que acontece é o seguinte galera, lembra que eu falei pra você que os dados eles precisam estar consistentes todo o momento? Então vamos lá, vamos pensar na seguinte coisa, como que eu consigo garantir que os dados eles estão consistentes a todo momento? Eu posso chegar e fazer o seguinte, por exemplo, vamos imaginar que o endereço não é obrigatório, eu vou chegar aqui e vou colocar um name, vou falar que ele é uma string aqui pra mim e tá tudo bem, eu vou falar que diz name igual name, então aqui toda hora que eu for criar o meu cara, eu vou ser obrigado a passar o meu nome, e aí eu tô tranquilo, correto?

**[01:03]** Vamos lá, na realidade galera, eu não tô tranquilo, por quê? Porque eu posso chegar aqui e fazer isso, e mais uma vez eu estou dando a oportunidade do meu nome ficar vazio. Então a regra de ouro, uma outra regra de ouro, pra você manter consistência dos seus dados, é a seguinte, uma entidade por padrão, ela sempre, sempre, olha lá, uma entidade por padrão, ela sempre, ela sempre vai ter que se auto-validar.

**[01:49]** Se uma entidade ela não se auto-validar, e ela deixar essa responsabilidade pra qualquer outro objeto, pra qualquer outra rotina do sistema, ela está correndo risco de algum momento, por um erro externo, ela ficar com estado inconsistente, legal? Então nesse momento aqui, o que eu poderia fazer? Sei lá, eu poderia chegar aqui, e daí você vai usar a biblioteca, que mais faz sentido pra você, mas eu posso criar aqui, validate, e eu posso fazer o seguinte, if name esse cara for vazio, o nome, eu dou um throwError em branco, if this.id for vazio, esse cara vai falar que o id é required, e aí o que vai acontecer?

**[02:51]** Quando eu termino passar no construtor, eu vou dar um validate aqui pra mim. Então nesse momento, no momento da construção desse objeto, ele já está se auto-validando. Então isso aqui vai garantir pra mim que todas as vezes que eu for tentar criar um objeto errado, ou eu não atender as regras de negócio, que nesse meu caso é uma simples validação, mas poderia por exemplo ser uma taxa de juros, vamos imaginar que eu tenho uma regra ali que fala o seguinte, se a taxa de juros for maior que 20, eu não deixo ele nem iniciar esse meu financiamento. Olha só que muito louco. Então eu não posso correr o risco que em um momento sequer, a taxa de juros seja 21.

**[03:41]** E a única forma de você garantir isso, é na entidade ela se validar. Por que? A gente não pode ter o risco de fazer isso aqui, e por isso que os getters e setters, na maioria das vezes, eles são os nossos vilões. Eu não posso ter o risco de fazer isso aqui, galera. Eu não posso ter o risco. O risco de fazer isso aqui, é você passar por cima de qualquer regra de negócio que existir. E aí você está deixando o seu software de lado para atender outras necessidades. Já pensou se na sua conta bancária você tivesse algo desse tipo, sei lá, sete saldo, eu vou colocar aqui que é um saldo que é um number, e eu fazer alguma coisa desse tipo, jamais eu vou poder fazer isso.

**[04:43]** Então imagina se eu tenho uma entidade de uma conta corrente, onde eu tenho a opção de dar um sete saldo, eu não posso dar, ela usa uma outra regra de negócio, provavelmente ela tem um método de depositar, e aí o depósito, o saldo, ele é calculado, baseado na quantidade de depósitos e retiradas, mas ele jamais vai poder ter um sete. Então galera, toda vez que você ver um sete na sua frente, desconfie. Eu inclusive recomendo que você troque semanticamente para outro nome, como change name, ou qualquer coisa desse tipo, exatamente para você não confundir com a possibilidade de você trabalhar com isso. Aqui no change name, por exemplo, o cara mudou o nome, não mudou?

**[05:29]** O que eu posso fazer aqui nesse meu caso? Logo embaixo eu já rodo um validate, porque aqui eu vou ter a plena certeza de que se alguma coisa acontecer, o que acontece simplesmente? Esse cara aí não vai ter a mínima chance de entrar com o nome errado. E aí eu poderia validar se o nome do cara tem tantas casas, se é um nome completo, ou qualquer coisa desse tipo, mas o grande ponto aqui é que eu não estou dando chance para a minha entidade ficar inválida. Uma outra coisa importante aqui é, eu poderia ter uma regra bem interessante, eu poderia, por exemplo, ativar um cliente somente se esse cara tivesse o endereço.

**[06:23]** Então olha só que interessante, vamos deixar que o meu cliente, ele é falso, porque como que eu vou ativar um cliente, por exemplo, se para ele comprar algo, eu preciso emitir uma nota fiscal, e para eu emitir uma nota fiscal para ele, ele precisa ter endereço. Se ele não tiver endereço, o que vai acontecer? Ele não tem nota fiscal. Então o que pode acontecer nesse momento? Eu posso até criar ele no sistema, mas eu não posso ativá-lo se o endereço dele for em branco. Então aqui eu vou fazer uma regra para ativar, se this.address for igual em branco, aqui para mim, o que eu vou fazer aqui para mim, na hora, é retornar um erro e falar.

**[07:19]** Address is mandatory to activate a customer. E acabou galera, e aqui se ele passar por isso, eu dou um activate igual a true. Então eu não sei se você consegue perceber, apesar de parecer uma validação simples, apesar de ser um método que eu poderia dar um set active igual a true, o que eu estou dizendo aqui é que eu estou expressando uma regra de negócio de uma empresa. Podem ter outras empresas que eu posso cobrar o cara por algum motivo, ou que o meu processo de compra, o endereço vai ser colocado somente na nota e não no cliente.

**[08:07]** E aí o que vai acontecer nesse nosso caso? É que simplesmente esse active igual a true, ele pode ser colocado e eu não preciso disso, mas dependendo do negócio você precisa. Agora eu não sei se você consegue perceber que o que a gente está construindo aqui, é bem diferente de getters e setters, você consegue sentir isso? Você consegue sentir que nesse momento aqui, a gente está modelando realmente um domínio de forma expressiva para atender os requisitos de negócio e não simplesmente atender setters e getters de bancos de dados, mesmo que a maioria desses métodos sejam validações simples e ridículas, que pudessem ter inclusive as mesmas funções de dar um set ou um get em muitos momentos.

**[09:02]** A grande diferença aqui para a gente é o seguinte, a gente está focando no cliente, a gente está focando no negócio. É isso aí galera, vamos que vamos!

---

← [Consistência constante em primeiro lugar](../m03-entidades/f319-m03-a05-consistencia-constante-em-primeiro-lugar.md) · [Entidade vs ORM](../m03-entidades/f319-m03-a07-entidade-vs-orm.md) →
