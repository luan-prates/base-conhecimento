---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases categoria"
aula: 12
titulo: "Corrigindo a comparação do updatedAt com clone"
duracao: "06:31"
status: transcrita
conteudo_id: 8346
video_id: "26bed391-8047-4980-bcbe-d7122da871e6"
temas: []
---

# Corrigindo a comparação do updatedAt com clone

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases categoria](f330-m04-usecases-categoria.md)

← [Implementando o caso de uso de atualizacao de categoria](../m04-usecases-categoria/f330-m04-a11-implementando-o-caso-de-uso-de-atualizacao-de.md) · [Cobrindo com demais cenários de teste o caso de uso de atualização de categoria](../m04-usecases-categoria/f330-m04-a13-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E dando continuidade a aula anterior, a gente fez esse teste, a gente fez da maneira correta, mas viu que ele estava quebrando por conta de um problema que eu te disse previamente. E agora a gente vai entender como que a gente faz para corrigir esse teste de uma maneira correta. Então, qual que é a maneira correta? A maneira correta é que essa categoria que já existe aqui, ela tenha um updatedJet antes da categoria nova, antes da categoria atualizada, afinal, a gente atualizou a categoria. Então, como que a gente faz para esse teste passar? Eu vou executar ele de novo aqui com o assert correto, ele vai quebrar. Então, como que a gente faz para ele passar? Existem algumas maneiras de execução, mas o que a gente precisa fazer é basicamente fazer um clone, que é copiar essa entidade, e na hora de devolver aqui no findById, devolver só uma referência dela, devolver um outro cara, não devolver este daqui.

**[01:04]** Essa é a maneira mais completa de fazer. E como é que a gente vai fazer então? A gente vai entrar aqui dentro de categoria, e a gente vai falar que essa categoria, ela implementa clonable. Quem que é esse clonable? Esse clonable, ele até precisa gerar aqui o método clone, então a gente vai utilizar IDE para fazer isso para a gente. Esse clonable é basicamente um comportamento da JVM de pegar os atributos desse objeto, criar um novo objeto e copiar os atributos para esse novo objeto gerado. Então, eu vou ter dois objetos diferentes aqui. E ele até fala aqui do copyMutableStateHere, ou seja, lembra que eu falei? Ele vai gerar um novo objeto, mas vai copiar todos os atributos para o novo objeto?

**[01:55]** Então, se a gente tem algum atributo mutável, como por exemplo uma lista, a gente precisa fazer o copy dessa lista também. Então, tem que tomar muito cuidado com isso, porque senão você acaba tendo um side effect, do tipo você alterou o objeto novo, achando que estava só alterando ele, mas na verdade você também alterou o anterior por conta da mutabilidade de por referência. Só que aqui no nosso caso, como a gente não tem nada mutável, o instance é um cara imutável, o boolean é um cara imutável, a string é imutável, o nosso valueObject é imutável, a gente não precisa se preocupar com isso. A gente pode usar o clone padrão, e aí a própria JVM já se encarrega de fazer o clone para a gente.

**[02:46]** Então, aqui o que a gente vai fazer agora? Aqui no off, ao invés de a gente passar apenas um aCategory, a gente vai passar o aCategory.clone. E aí ele vai passar uma nova instância, vou até pôr o breakpoint aqui, e vou pôr o breakpoint aqui, para vocês compararem o hashcode do objeto e ver como é diferente. Então, beleza, parou aqui no primeiro breakpoint, aCategory, o hashcode dele é 3769, e aí eu vou vir até aqui, quem que é o hashcode disso aqui? 3906, tá vendo? É diferente. Então agora, se eu pôr um breakpoint aqui na comparação, eu consigo ver que esse objeto é o 3906, o novo, e eu consigo ver que o meu anterior aqui, que a gente está usando para referência, é o 3769.

**[03:43]** Então agora sim, eu tenho um novo objeto, eu posso alterar o estado do meu novo objeto, que eu não vou interferir nesse aqui que já está persistido. Então é uma maneira de a gente, não é fazer um freeze, mas de a gente clonar para ter uma nova referência, e a gente não ter que mutar esse cara. Uma outra alternativa que a gente pode fazer também, que é interessante inclusive, é criar um construtor, seja um factory method também, clone, ou copy, sabe? Clone, e aí recebendo um category. Então esse cara vai basicamente dar um return e category.clone, tá vendo?

**[04:34]** Ele vai chamar o próprio clone, mas de maneira como se fosse um static method. Aí aqui eu passaria clone, tá vendo? Ou então algum nome que represente mais alguma coisa, sei lá, um new category. Só que você pode optar, existem várias maneiras. Então essa é a maneira que eu te ensinei, a maneira de fazer clone. Aqui eu também não preciso implementar o clonable, a gente poderia fazer na raça, então return new category, e aí passa a id, a category.name, a category.description, a category.executive, a category.createdJet, a category.updatedJet, a category.deletedJet.

**[05:31]** Beleza, e aí retornar esse cara, tá vendo? Então essa também é uma maneira. Eu peguei uma categoria já existente e clonei pra uma nova, fiz um novo cara aqui. Então são várias alternativas, você pode escolher aqui, mas se encaixa. Por hora eu vou deixar também esse construtor aqui, esse factory method mais recente. Deixa eu ver se dá pra encaixar tudo, não dá, vai ficar muito grande. Então por hora eu também vou deixar esse factory method aqui. A gente até pode colocar, renomear, pôr um nome um pouquinho mais semântico. Então pô, ao invés de ser clone, ele é categorywith, simulando uma cópia.

**[06:20]** E se a gente rodar o teste ele vai funcionar da mesma maneira, porque ele simplesmente copiou de um cara pro outro. Combinado? Espero que vocês tenham gostado, vejo vocês no próximo vídeo.

---

← [Implementando o caso de uso de atualizacao de categoria](../m04-usecases-categoria/f330-m04-a11-implementando-o-caso-de-uso-de-atualizacao-de.md) · [Cobrindo com demais cenários de teste o caso de uso de atualização de categoria](../m04-usecases-categoria/f330-m04-a13-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) →
