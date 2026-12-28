---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases categoria"
aula: 5
titulo: "Implementando o caso de uso de criação de categoria"
duracao: "11:20"
status: transcrita
conteudo_id: 8339
video_id: "de36ac2b-1361-415a-9b67-2abef9e2627d"
temas: []
---

# Implementando o caso de uso de criação de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases categoria](f330-m04-usecases-categoria.md)

← [Testes unitários do caso de uso de criação de categoria](../m04-usecases-categoria/f330-m04-a04-testes-unitarios-do-caso-de-uso-de-criacao-de.md) · [Cobrindo com demais cenários de teste o caso de uso de criação de categoria](../m04-usecases-categoria/f330-m04-a06-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) →

## Transcrição

**[00:00]** Olá, então dando continuidade aqui, agora a gente vai criar de fato as implementações. Então, vamos lá. Vamos vir aqui no nosso package main, Java, e o package principal. Eu vou usar o command-n e vou criar o pacotezinho de categoria aqui. Então esse cara, a gente vai começar a criar aqui dentro. Eu vou criar um próximo package que é o do create. Então tudo que for relação a categoria e a parte de criação vai ficar aqui dentro, igual a gente fez aqui no teste. Então, vamos lá. Primeiro de tudo, eu vou criar a entrada e a saída. Então vai ser um record createCategoryCommand, igual a gente declarou lá, que recebe um string name, um string description e um boolean isActive.

**[00:56]** E, inclusive, ele tem um factory method que se chama if, igual a gente declarou lá no teste. Então esse if recebe os três parâmetros, string aName, final string aDescription, final boolean isActive. E aí, a implementação dele é return new createCommandRecord, então aName, aDescription e isActive. Ok, se a gente for dar uma olhada ali no teste, esse cara parou de quebrar. Agora a gente vai criar o segundo cara, que é o retorno. Então ele também é um record e a gente vai chamar de createCategoryOutput.

**[01:49]** Então, string, ou melhor, categoryId, id. Por quê? Porque o nosso output não precisa ter todas as informações. O que ele precisa ter mesmo é o id da categoria recém-criada. Ele também vai ter um factory method, então createCategoryOutput from, e aí vai ser uma categoria. Então, a categoria que ele recebeu ele vai converter aqui para o output, que é basicamente pegar o id e devolver. Beleza, a gente já tem a entrada e a gente já tem a saída. Agora, vamos para o nosso caso de uso. Primeiro, vamos criar aqui uma classe chamada createCategoryUseCase.

**[02:39]** Esse cara ainda não vai ser a implementação. Esse cara é a abstração do nosso caso de uso createCategoryUseCase. O que isso significa? Tem um ditado aqui no mundo do Java, principalmente em linguagens de orientação a objetos, que é o seguinte. Não trabalhe para uma implementação, trabalhe para uma abstração. Ou seja, não acopele seu código na implementação, ensine numa abstração. Isso é muito importante, principalmente para projetos grandes, porque hoje o createCategory vai ser desse jeito. Mas amanhã ele pode ter um novo createCategory que vai ser diferente. Então, eu não vou mudar a interface em todos os lugares que eu uso nesse caso de uso. Eu mudo só a implementação. Então, isso é importante, não vale ter preguiça na hora de fazer esse tipo de coisa.

**[03:29]** E aí a nossa abstração, createCategoryUseCase, estende no nosso useCase. E a entrada é o command e a saída é o output. Agora sim a gente pode criar. Vou até vir aqui, vou copiar o nome para ficar mais fácil. Agora sim a gente vai criar. E ele vai se chamar default, que é o padrão. Cria, createCategoryUseCase, recebendo aqui os nossos parâmetros. Como a gente vai focar muito agora nesse cara, eu vou até colapsar o menu aqui de novo, para a gente ficar focado no centro da tela. Então, basicamente, vamos rodar o comando de indentação aqui. E agora o que eu sempre faço? Eu coloco como final, então esse parâmetro de entrada é imutável e o nome dele é aCommand.

**[04:17]** O que que o nosso caso de uso, a gente sabe que ele já tem uma dependência. É com o nosso repository, ou melhor, o nosso gateway. Então vamos declarar aqui, category Gateway. E aí como ele é final, e pessoal, lembre-se, sempre faça a injeção de dependência via construtor. É uma boa prática e é uma prática muito boa para evitar dependência cíclica, por exemplo. Então, a gente precisa declarar como final e eu vou criar aqui o construtor. E eu vou fazer ainda um double check aqui, ó, ObjectsRequireNonNull, para que a gente não venha ter algum eventual NullPointerException na hora de usar. E sim, algum problema em quem for instanciar esse cara, caso passe algum valor indevido. Beleza, já temos aqui então a nossa dependência.

**[05:05]** Agora a gente vai começar a trabalhar no core aqui, que é o método execute de fato. Primeira coisa que eu vou fazer, eu vou fazer um destructuring deste comando aqui, mas por conta da legibilidade, por conta da aula e legibilidade aqui do método, você em casa não precisa necessariamente fazer isso. Mas vamos lá. A command.name, eu vou pegar todos os valores aqui dentro e vou setar para uma variável, finalVar a name. A mesma coisa para o description e a mesma coisa para o isActive. Ok, então a gente tem a cópia defensiva das três propriedades que a gente vai usar. Agora a gente vai criar a nossa categoria de fato, usando o FactoryMethod newCategory e recebe justamente o nome, uma descrição e um isActive.

**[06:00]** Então, aCategory. A gente também vai utilizar a finalVar aqui, então já vamos tirar tudo do Java 17, não vai vir do 11, mas para cima. Então, aCategory. E agora o que a gente precisa fazer? Seguindo a nossa lógica, é chamar o Validate. Opa, Validate aqui. E a gente vai passar a única implementação que a gente tem por enquanto, que é a do throwsValidationRender. Então, basicamente, no primeiro erro que vier, ele vai lançar como uma exceção. Depois disso, o que a gente vai chamar? A gente vai chamar dis.categoryGated.create, passando a categoria que a gente acabou de criar. Beleza? E depois disso? Depois disso, a gente não tem mais nada para fazer, a gente só vai retornar.

**[06:48]** Então, a gente pode passar aqui para o return.categoryOutput.from. E aí, esse cara que o nosso Gateway retorna ele mesmo. Então, a gente já retorna esse cara para o frontChange. Melhor, retorna esse cara do nosso caso de uso. Agora, vamos dar uma olhada aqui no nosso teste. O nosso teste não ficou 100%, porque aqui a gente trabalhou com a abstração, mas vamos usar a implementação. E aqui, a gente deu o nome de getId, mas como ele é um record, ele é só id direto. Beleza. Vamos rodar o teste para ver se passou, primeiro de tudo. Vamos executar, ver o que está acontecendo aqui. Ficou de bola, o teste passou. Agora, eu vou explicar para vocês isso aqui do Moquito com mais calma, para vocês conseguirem enxergar melhor o que a gente está fazendo aqui com o Moquito.

**[07:42]** Primeiro, eu vou colocar um breakpoint aqui no return, e vou colocar um breakpoint aqui neste outro return, que é nesta lambida aqui. E agora, eu vou executar o teste com debug. Beleza. Executando com debug, então. Vamos lá. Ele caiu aqui no nosso primeiro caso de uso, na última instrução, na linha 26, que é a instrução de chamar o gateway e depois passar o retorno do gateway para o output. Perfeito? Então, vamos ver quem é o gateway aqui. Olha que bacana, galera. O gateway é uma implementação dinâmica criada pelo Moquito Mock. Está vendo? Mock for Category Gateway com o hashcode tal.

**[08:29]** Ou seja, ele não é uma implementação de fato. Ele é um mock. E qual que vai ser o comportamento desse create aqui? O comportamento desse create é o que a gente colocou aqui em cima. Está vendo? O when create, passando qualquer coisa, ele vai retornar o primeiro argumento. Quer ver? Eu vou colocar um breakpoint aqui e vou executar. Opa, ele passou direto porque era uma implementação. Ok. Ele passou direto, mas não tem problema. E aqui agora ele caiu no nosso verify. Está vendo? Por quê? Porque agora é a última instrução do método que é justamente verificar o que foi passado como parâmetro. Aqui no create, que seria o equivalente a este n, a gente vai verificar se esse cara está condizente com o que deveria ser passado.

**[09:22]** Ou seja, isso aqui nada mais é que uma dezena de assertions. Ok? Então, o que a gente está verificando? Esse categoria, está vendo? Ele é o mesmo objeto que a gente criou lá. Então, esse mesmo cara está sendo retornado. E a gente vai verificar se faz sentido igual a gente fez os asserts do nosso domênio. E ele passou. Está vendo? Então, ele está tudo fazendo sentido. Combinado? Vamos fazer o seguinte. Então, agora que vocês já têm mais um conhecimento do Mockito, eu vou fazer um importe estático aqui de tudo para que fique um pouco mais fácil de ler. Então, aqui já está o primeiro cara. Está vendo? Então, responda o primeiro argumento.

**[10:10]** Aqui é a mesma coisa. Eu vou deixar o Mockito só para verificar e o resto eu vou fazer um importe estático. Para o times, para o arg.dat. E aqui eu vou tirar esse body. Eu vou jogar lá para cima e vou quebrar uma linha aqui na nossa lambda para ficar um pouco mais claro. Então, depois de fazer o assert not null desse cara, depois de fazer o assert que ele retornou um id, eu estou fazendo um terceiro assert que é utilizando o verify do Mockito de que o que foi passado para o nosso gatory contém essas propriedades. Então, ele é um baita de um assert também. E é por conta desse assert aqui, que aqui em cima eu coloquei n. Eu poderia até ter movido esse assert aqui para cima. Daí ele retornaria um valor errado.

**[10:55]** Ele falaria que o Mockito não é eficiente. Mas para simplificar e para deixar menos redundante, aqui em cima a gente deixa como n. O que vier retorna. E aqui sim a gente verifica se o que vier que veio alguma coisa correta, junto com os demais asserts. Combinado? Bom, espero que vocês tenham gostado. Qualquer dúvida de Mockito, fique à vontade para perguntar. E vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de criação de categoria](../m04-usecases-categoria/f330-m04-a04-testes-unitarios-do-caso-de-uso-de-criacao-de.md) · [Cobrindo com demais cenários de teste o caso de uso de criação de categoria](../m04-usecases-categoria/f330-m04-a06-cobrindo-com-demais-cenarios-de-teste-o-caso-de.md) →
