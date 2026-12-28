---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Value Objects"
aula: 1
titulo: "Introdução aos objetos de valor"
duracao: "04:12"
status: transcrita
conteudo_id: 7643
video_id: "b55f69b1-472e-478d-9e62-b34ee04a39a7"
temas: []
---

# Introdução aos objetos de valor

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Value Objects](f319-m04-value-objects.md)

← [Entidade vs ORM](../m03-entidades/f319-m03-a07-entidade-vs-orm.md) · [Entendendo Value Objects](../m04-value-objects/f319-m04-a02-entendendo-value-objects.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Neste vídeo aqui a gente vai falar sobre algo que é realmente importante e que de fato vai diferenciar o que a gente aprendeu no capítulo anterior falando sobre entidades, tá? Vamos lá, deixa eu contextualizar isso aqui e depois a gente vai pro assunto que a gente vai tratar hoje aqui, beleza? Então vamos lá, primeira coisa que a gente tem que pensar é que todas as vezes que nós vamos trabalhar ali para modelar os nossos dados, para criar ali as nossas entidades, etc, nós temos uma mania muito grande de trabalhar com tipos primitivos. Como assim, Wesley? Vamos imaginar o seguinte, eu coloco ali meu nome, meu e-mail, meu CPF, meu endereço, tá? Então olha só que coisa interessante, aí como que você vai colocar ali? Você vai colocar que o seu nome é uma string, você vai colocar que o seu e-mail é uma string, aí você vai colocar o seu CPF, aí você pode pensar, bom, eu posso tratar meu CPF como inteiro e não botar a máscara, os tracinhos, ou eu posso trabalhar com meu CPF como uma string, aí o meu endereço, eu posso, como que eu vou fazer? Eu vou falar que ele é uma string, mas daí eu tenho a rua, então eu vou colocar rua, aí eu vou colocar número, cidade, bairro, CEP, e daí quando você vai ver, você vai falar, bom, o número o que que ele é? Ah, é um inteiro.

**[01:32]** O CEP o que que ele é? Ele pode ser inteiro ou pode ser uma string. Então perceba, a gente tem essa mania de tudo que a gente olhar, a gente utiliza tipos primitivos, né? Ah, isso aqui é boolean, isso aqui é string, isso aqui é inteiro. Então quando a gente começa a fazer isso, a gente começa a fazer com que a modelagem do nosso sistema, ou a forma como a gente olha esse sistema, ela seja reduzida ao ponto de isso ficar muito pobre, né? O Uncle Bob, normalmente, ele fala ali pra gente muito de Screaming Architecture, ou seja, o sistema, a arquitetura do sistema, ela tem que gritar pra você falando, poxa, isso tem que ser dessa forma. O que eu tô querendo dizer é que nós desenvolvedores, muitas vezes a gente não é expressivo, o nosso software, ele não necessariamente expressa o que realmente ele é. O nosso software, ele fica apenas expressando, né, um conjunto de variáveis, e esse conjunto de variáveis, eles têm um tipo, mas internamente, isso não quer dizer nada, legal? Como que a gente consegue resolver esse problema, e como que a gente consegue resolver esse problema, principalmente pra nos ajudar a modelar o domínio da nossa aplicação de forma rica, lembra? A gente tá falando, né, principalmente aqui em DDD, e DDD é como que você resolve o problema de negócio, é como você enxerga a aplicação,

**[03:14]** e pra você enxergar essa aplicação, você precisa modelar o coração dela da forma mais expressiva possível, da forma mais rica possível, da forma que ela realmente expresse o que ela é com as suas características, e não mais com características totalmente genéricas, como um CEP poderia ser a mesma coisa que um CPF, né? Então, olha só que interessante tudo isso. Então, nesse capítulo, a gente vai falar especificamente sobre essas características, e nós vamos falar sobre um camarada que nos ajuda em relação a isso, que de forma geral é bem simples, mas que vai fazer muita diferença no seu dia a dia. A gente vai falar sobre os famosos Velho Objetos, ou Objetos de Valor, ou os famosos VOs. Maravilha? Então, vamos lá pro nosso próximo vídeo, pra gente entender um pouquinho mais como é que tudo isso funciona. Bora lá!

---

← [Entidade vs ORM](../m03-entidades/f319-m03-a07-entidade-vs-orm.md) · [Entendendo Value Objects](../m04-value-objects/f319-m04-a02-entendendo-value-objects.md) →
