---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade categorias"
aula: 9
titulo: "Refinando nossas exceptions"
duracao: "05:45"
status: transcrita
conteudo_id: 8274
video_id: "e6658ea7-fff3-4b49-baa5-008a64daef47"
temas: []
---

# Refinando nossas exceptions

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade categorias](f330-m03-entidade-categorias.md)

← [Implementando o category validator](../m03-entidade-categorias/f330-m03-a08-implementando-o-category-validator.md) · [Implementando demais validações com TDD](../m03-entidade-categorias/f330-m03-a10-implementando-demais-validacoes-com-tdd.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer um parênteses aqui na timeline para corrigir e especializar melhor as nossas exceções que a gente começou a criar na aula passada. Então, o que eu vou fazer? Aqui, nessa única exceção que a gente tinha criado, a gente tinha estendido ela de uma RuntimeException. Então, no Java existem dois tipos de exceções, as Runtimes e as Checked. As Checked são aquelas exceções que é obrigado a você adicionar um tratamento nela. Então, você precisa colocar um TryCatch ou um Trolls no seu método. Você lida ela passando pra frente ou escondendo ela e emitindo uma nova. A Runtime, a gente não precisa declarar as exceções. Elas acontecem e a gente pega elas em tempo de execução.

**[00:52]** É importante saber que existe um grande conflito entre as Checked e Exceptions. Na verdade, hoje, a literatura e todos os Java Champions consideram as Exceptions Checked como algo depreciado. Como algo que não deveria ser mais utilizado. Justamente por toda a parte de programação funcional que veio sendo incluída no Java nesses últimos tempos. Então, o Stream, as interfaces funcionais. Esses caras não suportam Exceptions do tipo Checked. Então, a gente precisa fazer um TryCatch e lançar uma Runtime. Então, por isso que a gente não vai usar Checked Exception aqui. E eu recomendo que você também não utilize. Existem vários conteúdos na internet falando justamente isso. Então, a gente vai trabalhar com as Runtimes. Dito isso, existe um outro conceito que é o seguinte. A Runtime Exception tem este construtor aqui.

**[01:46]** Ele recebe esses últimos dois parâmetros que pouca gente fala sobre eles. E esses dois parâmetros são muito importantes porque eles impactam muito a performance da sua aplicação. Por que? Porque esses dois caras são os caras que a gente vai utilizar para não colocar Stack Trace dentro da nossa Exception. Porque calcular a Stack Trace, que é basicamente todas as chamadas de métodos que estão envolvidas até este certo momento, é muito custoso para o JVM. Porque ela precisa fazer um Stop naquela Thread, coletar a Stack inteira e colocar na Exceção. E isso, quando a gente está falando de aplicações de alta performance que envolvem muitas chamadas, que envolvem muitas Threads, acaba sendo muito custoso. Por isso que a gente vai criar aqui uma nova Exceção chamada NoStackTraceException.

**[02:50]** E esse cara estende de RuntimeException e aí ele vai ter dois construtores, que são justamente esses dois aqui. Recebendo uma mensagem, recebendo uma mensagem e um Cause. E a diferença é que aqui a gente vai passar, a gente pode chamar de Reutilizar, esse aqui, Dis, passando Message, passando Null. E aí esse de baixo a gente vai passar True para EnableSuppression e False para ReutableStackTrace. Então a gente não vai colocar Stack Trace aqui. E por que a gente não quer colocar? Justamente por conta da performance e como a gente vai passar a lançar Exceções que dizem o que elas fazem, que dizem quem elas são, a gente não precisa ficar nesse nível de granularidade para ficar vendo Stack Trace inteira.

**[03:45]** Então vamos lá para o nosso DomainException e mudá-la para estender a NoStackTraceException. Agora a gente não precisa mais desses dois caras aqui. A gente vai estender só Super com uma mensagem. Além disso, o que mais a gente pode fazer aqui? A gente pode adicionar FactoryMethods que são mais úteis para a gente. Então a gente pode colocar um FactoryMethod que recebe um único erro e aí aqui ele encapsula a chamada do ListOf, passando esse erro. E por que ele é útil? Porque lembra que aqui no Trolls a gente ficou usando esse ListOf? Então agora a gente não precisa mais. A gente criou um FactoryMethod que já é mais inteligente.

**[04:34]** E justamente aqui no DomainException a mensagem não é importante para a gente, mas a gente pode também declarar aqui. Então vamos colocar aqui uma AMessage e passar para cima. E aí aqui sim a gente passa uma String vazia e a mesma coisa aqui. Porque para a gente ainda não importa. Ou então a gente até pode pegar o Message daqui. Fica mais útil ainda. Só que do ponto de vista da Exception a gente não está usando a mensagem para nada. O que importa mesmo é os erros que estão contidos nela. Vamos executar todos os nossos testes para garantir que nada quebrou.

**[05:30]** Beleza, e agora a gente já começa a ter uma especialização melhor nas Exceções. Então o conceito muito chave do Readable Stack 3. Bom, espero que vocês tenham curtido e vejo vocês na próxima aula.

---

← [Implementando o category validator](../m03-entidade-categorias/f330-m03-a08-implementando-o-category-validator.md) · [Implementando demais validações com TDD](../m03-entidade-categorias/f330-m03-a10-implementando-demais-validacoes-com-tdd.md) →
