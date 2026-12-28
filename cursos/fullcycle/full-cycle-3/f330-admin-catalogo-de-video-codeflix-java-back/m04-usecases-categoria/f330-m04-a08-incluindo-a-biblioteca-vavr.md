---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases categoria"
aula: 8
titulo: "Incluindo a biblioteca vavr"
duracao: "04:28"
status: transcrita
conteudo_id: 8342
video_id: "5ad6ead8-f2f1-411c-8bfd-0c2ce2faa937"
temas: []
---

# Incluindo a biblioteca vavr

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases categoria](f330-m04-usecases-categoria.md)

← [Implementando notification pattern como um validation handler](../m04-usecases-categoria/f330-m04-a07-implementando-notification-pattern-como-um.md) · [Trabalhando com either e notification pattern no caso de uso de criação de categoria](../m04-usecases-categoria/f330-m04-a09-trabalhando-com-either-e-notification-pattern-no.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, a gente vai importar o header no nosso projeto. E esse header, a gente não vai criar um header na mão, tá? A gente vai utilizar uma biblioteca chamada Vavr. Ela se chamava antigamente JavasLang, mudou agora pra Vavr. E esse cara, ele é uma biblioteca que traz comportamentos e classes monadíacos funcionais, muito parecido com o que temos no Scala, aqui pro Java, tá? Porque a gente justamente não tem no Java. Então, deixa eu abrir aqui a documentação do Core deles, aqui ó, Documentation, pra mostrar pra vocês. Então, esse cara, como ele fala, ele formerly called JavasLang, então ele era chamado antigamente, ele é uma biblioteca que traz um comportamento de programação funcional, de data structures funcionais aqui pro Java. Então, ele tem days de monadas, como, por exemplo, o option, que é o equivalente, mais parecido com o que a gente tem já, que é o optional. Ele tem o try, que a gente vai usar bastante, que é tipo um try-catch, mas mais expressivo. Ele tem um lazy, pra fazer lazy evaluation. Ele tem o reader, que é o que a gente quer usar agora. Ele tem um future, ele tem um validator aqui pra gente implementar, né? E é claro, tem muitas outras coisas, como por exemplo, functions, pra gente, através dessas funções que ele gera, ter

**[01:41]** coisas como Listing, Composition, Curring, sabe? Que são coisas muito úteis quando a gente trabalha com programação funcional. Ele também tem tuplas, ele também traz estruturas de dados persistentes, né? Que são estruturas de dados que você, é diferente do imutável, que você não consegue mudar, então você não tem o método add, set, ele é imutável. Diferente do mutável, que você muda uma estrutura em memória, o persistente, ele é o meio do caminho. Ele te permite mudar, mas ele não muda de fato, ele te devolve uma nova estrutura. Então é genial esse cara, e ele também traz pra gente, tirando também as coisas de pattern matching, que ele também traz aqui, junto pro Java, através do match, que é muito poderoso e possivelmente a gente vai usar bastante também. Combinado?

**[02:29]** Então, vamos trazer ele aqui, vamos importar no nosso projeto, vavr-maven, aquilo que eu sempre faço e sempre falei pra vocês, esse carinha aqui, vamos trazer, copiar, e vamos até o nosso application e importá-lo aqui. Vamos ir até o Gradle e fazer o processo de build pra ele importar, e você pode até estar se perguntando, tipo, ah puta, mas a gente tá trazendo uma biblioteca aqui pro nosso application, que é onde em tese tem regras de negócio, a gente não queria isolar regras de negócio de biblioteca, e a resposta é sim, isso é uma preocupação válida, legítima, mas a gente pode considerar que esse vavr é como se fosse um longbok, é algo que é um déficit da linguagem, então a gente acaba precisando dele por conta disso, e ele é uma biblioteca totalmente isolada, ele não é um framework que a gente vai ficar acoplado a vida inteira. Então por isso que a gente faz uma vista grossa aí, mas é uma preocupação muito válida. Então agora a gente em tese já tem aqui o vavr no nosso projeto, pra gente testar, a gente pode ver aqui o nosso createCategory, e a gente fala que o output dele, o retorno do nosso caso de uso, não é mais um output direto, é um either de notification ou categoryOutput, então ou seja, o nosso caso de uso ele recebe um command e o retorno dele é ou um notification no caso de erro, ou um output caso dê sucesso essa nossa operação. A mesma coisa, a gente

**[04:12]** tem que trazer pra cá pra ele não chiar, e a gente vai começar a trabalhar com ele aqui agora na próxima aula junto da correção dos testes, combinado? Então é isso, importamos o vavr e na próxima aula a gente começa a usar. Muito obrigado e vejo vocês na próxima aula.

---

← [Implementando notification pattern como um validation handler](../m04-usecases-categoria/f330-m04-a07-implementando-notification-pattern-como-um.md) · [Trabalhando com either e notification pattern no caso de uso de criação de categoria](../m04-usecases-categoria/f330-m04-a09-trabalhando-com-either-e-notification-pattern-no.md) →
