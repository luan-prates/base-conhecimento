---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 5
titulo: "Refatorando teste com mock"
duracao: "06:18"
status: transcrita
conteudo_id: 12789
video_id: "f3e54842-3760-4f66-b5ca-ccf93f1c3df6"
temas: []
---

# Refatorando teste com mock

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Validando retorno do use case com TDD](../m07-camada-de-aplicacao-do-plano/f340-m07-a04-validando-retorno-do-use-case-com-tdd.md) · [Refatorando teste com mock da entidade](../m07-camada-de-aplicacao-do-plano/f340-m07-a06-refatorando-teste-com-mock-da-entidade.md) →

## Transcrição

**[00:00]** Continuando então, agora o que a gente vai fazer? Nós vamos refatorar esse teste para deixar ele mais simples. Eu não preciso necessariamente de um stub, que é esse objeto burro que a gente criou aqui. E o objetivo dele é simplesmente implementar unicamente o nosso method findById. Para isso, eu posso remover tudo isso, vamos remover toda essa classe, e a gente agora vai criar um mockery. Vou chamar aqui de DoubleBle, enfim, chama-se mockRepository, para a gente utilizar aquele mockery que a gente fez a instalação dele, mockery, exatamente mockery, e chamo o método mock, mock mesmo é isso, mock.

**[00:47]** Aqui no mock, eu simplesmente passo a nossa interface, que é a planRepositoryInterface, e agora, lembrando que existem várias formas de trabalhar com esse carinha aqui, eu passo ela aqui. Esse mock aqui tem várias formas de trabalhar com ele, como eu estava dizendo, essa é uma das formas mais verbosas, mas é a forma que eu estou acostumado a trabalhar, a forma funciona muito bem. Esse aqui já vai falhar, porque não tem mais aquele method findById, olha só, falhou, porque aquele method findById que o nosso SK chamou, ele não existe mais. Então a gente tem que implementar esse method findById, uma das formas de fazer isso é vir aqui, pegar o nosso mockery, e implementar nele um method, eu falo que ele tem que ter show, show, como eu já estou completando aqui, save, caso, save, eu faço o nome do method que precisa ter, que é o findById, então eu falo que precisa ter esse method findById, e beleza, ele vai dar um outro erro agora, por conta do retorno, que eu não especifico o que esse method precisa retornar, mas veja que vai mudando o erro, é importante entender isso, olha só, vai dar um erro aqui, porque em algum momento a gente fez aqui, eu peguei o retorno dele e tentei pegar esse id, e esse methodid não encontrou, porque eu não implementei um retorno nesse cara, então nesse retorno aqui, o que a gente pode fazer?

**[02:27]** posso encadear aqui mesmo, vou fazendo aos poucos, and return, e no retorno eu digo exatamente o que eu quero retornar, então eu preciso retornar um nil pleno, lembrando que esse pleno, ele é algo de outra camada, então quando eu faço um nil dentro de um teste unit, eu estou testando coisas de outra camada, embora já foi testado, então tem um pequeno ponto que a gente tem que se atentar, aqui ó, é tranquilo fazer isso, tranquilo mesmo, porque eu estou testando algo que está dentro da mesma camada, quando eu testo algo de outra camada, um nil em outra camada, aí já para de ser um teste unit, então tem que tomar bastante cuidado com isso, então feito esse disclaimer, então vamos criar aqui o nosso nome, nome pleno, e description pleno, para bater justamente com os valores que estão aqui, maravilha, então é isso que eu preciso, já falei que vai retornar a nossa entidade, e agora teoricamente vai passar, maravilha, então veja que já passou, já funcionou certinho, e exatamente como tem que ser, aí o que que a gente pode fazer também, para deixar esse crack bem interessante, e ainda dar tempo, a gente pode utilizar aqui um SPICE, o que que esse SPICE é, a gente vai espiar, a gente vai verificar se realmente está chamando esse método FIND BY ID, porque, você vê que agora ele chama o método FIND ALL, com um erro nessa implementação, mas como que eu garanto que aqui está chamando o método

**[04:10]** correto? Então para isso eu vou espiar, então vou verificar aqui ó, eu vou falar que existe várias formas de fazer isso, eu vou falar que ele chamou este método, tem que chamar esse método, aí eu posso passar um TIMES, posso passar um ONCE, para explicar que chamou apenas uma vez, um TIMES, passa um TIMES, tem que chamar pelo menos uma vez, esse TIMES ele é mais dinâmico, eu posso falar quantas vezes foi chamado, eventualmente tem um método que chama mais de uma vez, duas, enfim, então aqui eu garanto que esse método foi chamado, vou espiar até espiar, não tem problema, porque ele realmente foi chamado, e eu ainda consigo validar qual parâmetro que ele passou, que por exemplo, se eu vier aqui agora e passa um parâmetro, isso aqui ó, vamos ver que passa um TEST, isso aqui vai continuar funcionando, ou seja, meu TEST não pegou isso aqui, vai continuar funcionando mais o comportamento errado, então eu tenho que garantir que realmente está passando o valor correto, então para isso, eu vou falar aqui ó, é uma das formas, passo um IF, e garanto que está passando, então o que eu espero que passe, eu espero que passe este valor, deste MOC aqui ó, deste nosso DTO, eu quero ele aqui para cima, deste DTO aqui para cima, então eu espero que passe o nosso DTO ID, maravilha, então é isso, isso aqui já vai falhar, porque eu não vou passar no valor do nosso DTO, não dou a coerência nesses valores, maravilha, então agora eu venho aqui ó, dou um CTRL Z, e agora vai passar, muito bom, então veja que a gente

**[05:53]** conseguiu dar uma enxugada bem interessante aqui no nosso TEST, e a gente fez um MOC, a gente criou um Dublê, para justamente dublar o nosso repositório assim como tem que ser, olha que legal ficou aqui que a gente garantiu, e não só chamou o método correto, como chamou ele uma vez, passou os parâmetros corretos, e o retorno também é exatamente como a gente espera, então é isso aí, e bora continuar.

---

← [Validando retorno do use case com TDD](../m07-camada-de-aplicacao-do-plano/f340-m07-a04-validando-retorno-do-use-case-com-tdd.md) · [Refatorando teste com mock da entidade](../m07-camada-de-aplicacao-do-plano/f340-m07-a06-refatorando-teste-com-mock-da-entidade.md) →
