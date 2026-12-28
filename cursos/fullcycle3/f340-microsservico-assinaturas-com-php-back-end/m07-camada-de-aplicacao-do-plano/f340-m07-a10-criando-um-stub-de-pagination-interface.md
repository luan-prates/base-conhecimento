---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 10
titulo: "Criando um stub de pagination interface"
duracao: "08:24"
status: transcrita
conteudo_id: 12794
video_id: "da2fc0ef-a605-4fea-8bdd-d65365e5d0d4"
temas: []
---

# Criando um stub de pagination interface

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Definindo o dto de retorno dos planos](../m07-camada-de-aplicacao-do-plano/f340-m07-a09-definindo-o-dto-de-retorno-dos-planos.md) · [Spies dos parâmetros enviados para o repositório](../m07-camada-de-aplicacao-do-plano/f340-m07-a11-spies-dos-parametros-enviados-para-o-repositorio.md) →

## Transcrição

**[00:00]** Bom, continuando aqui, agora a gente vai fazer um procedimento que é complexo, aliás, bem complexo, que é o seguinte, esse cara aqui, o nosso paginate, ele precisa tornar algo que implementa aquela interface pagination interface, e se ele implementar aquela interface, então automaticamente ele vai ter esses carinhas aqui, para isso, eu vou criar aqui um stub, por ora eu vou criar ele aqui mesmo, pode ser aqui, tanto faz, chamar aqui de stub pagination, tem como a gente vai reutilizar ele, ou depois pode jogar esse stub pra um outro lugar, enfim, alé, já vamos fazer isso, então o que a gente pode fazer, aqui nos nossos testes, posso vir aqui, também de testes, eu vou criar aqui um new folder, chamado stubs, por isso que eu vou chamar de pagination stubs, não precisa colocar o sufixo test nele, deixa eu ver se o lugar ficou certinho, testes, stubs, pagination stubs, perfeito, basicamente o que esse cara vai ter, posso definir um namespace pra ele, namespace, também de testes, e stubs, ele vai ser uma class, chamada pagination stubs, que implementa aquela nossa interface, pagination interface, lembrando que essa interface ficou dentro de plano, mas a gente vai utilizá-la depois, depois a gente tem que mover ela pra seedworks, por enquanto vou deixar assim, só pra gente ter um bom trabalho aí, e agora eu preciso implementar todos os métodos aqui, deixa eu ver se ele me ajuda a completar, vamos pegar aqui, eu tenho que retornar todos esses métodos aqui, por enquanto, é tudo mocado, aliás, tudo

**[01:45]** mocado não, tudo com valores fixos, é exatamente essa ideia de um stub, beleza, vamos topar o que eu posso, o que a gente pode fazer também, uma ideia interessante, um stub, posso ter um construtor, que vai além do stub, deixando mais inteligente, aí eu posso receber nesse construtor, opcionalmente, um array de itens, eu receber esse array de itens, o que eu posso fazer aqui, nesse itens aqui, eu posso retornar os próprios itens, posso aqui, return itens, o que a gente tem ali, diz itens, vou declarar isso aqui, essa propriedade, eu posso retornar nossos itens, ou eu retorno alguma coisa, um array vazio, alguma informação, enfim, vamos por hoje assim, depois a gente pensa como implementa, aqui no count, eu posso retornar aqui, return, count, nossos itens, no last page, vou retornar 1, first page, mesma coisa, como é um objeto burro, só para ter alguma coisa, total per page vou deixar com 15, 15 itens por página, next page vou deixar com 1, e o previous page é 1 também, perfeito.

**[03:35]** Vou identar ele aqui, e pronto, a gente já tem o nosso stub criado, e ele implementa a interface, então agora o que a gente pode fazer, eu pego aqui o nosso stub, stub generation, recebe new imagination, se eu colocar alguma coisa errada naquilo, stub, imagination, stub, não foi tão bonitinho para mim, maravilha, aí eu posso opcionalmente passar os itens, no caso eu não vou passar nada, e aqui, eu falo que o nosso método get, ele vai retornar, o nosso stub com isso, ele já passa a ter todos os métodos que a gente tem no nosso stub, então teoricamente, isso aqui já para de quebrar, vamos rodar aqui para ver, não esqueceu nada, pelo menos para de quebrar, está dando um erro aqui ainda, test, stub, imagination, stub, not found, não encontrou esse cara aqui, pode ser o nome do arquivo errado, pode ser o nome da classe errada, imagination, stub, imagination, stub, beleza, esse é o nome do arquivo que está certo,

**[05:23]** vamos ver aqui, nosso unit test, imagination, stub, está batendo aqui sim, vamos ver, deixa eu ver se o meu import ficou certinho, test, stub, imagination, stub, vamos rodar aqui de novo, ainda está tudo que não foi encontrado, a nossa classe, enquanto isso, só para ver se tem alguma coisa relacionada a interface, só para deixar ele mais desenchudo, a mesma coisa, não tem nenhuma coisa a ver com a interface, às vezes o PHP tem essas armadilhas, que às vezes tem certa implementação, mas alguma outra coisa que você estendeu, não está ok, e ele vai lá e quebra, e você acha que o erro está aqui, mas tem outra parte, imagination, stub, namespace, test, stub, deixa eu ver se o local que foi certinho, test, stub, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test, test,

**[07:09]** Normalmente este tipo de erro, o mais comum mesmo é que o nome do arquivo está envaldo, não é o caso aqui, porque a gente copiou o namespace, o namespace também está certo, deixa eu ver uma coisa aqui importante, aqui no nosso composer.json, a gente mapeou o namespace psr4 para testes, aqui eu vejo que o nosso psr4 a gente mapeou apenas para core, então faltou aqui, um detalhe simples, eu coloco testes, porque dessa forma eu consigo ter classes ali dentro também, e as nossas classes também de testes, pronto, aí o que a gente faz agora, vem aqui ó, composer.dump.autoload, beleza, e vamos rodar aqui o nosso teste novo, e agora já conseguiu entender o nosso teste, veja que era um detalhe relacionado ao ambiente, beleza, então já não está dando erro mais, e todos os nossos testes passaram, o nosso stub aqui já atendeu o papel inicial dele, e já fez o que tinha que fazer, então é isso aí, e bora continuar.

---

← [Definindo o dto de retorno dos planos](../m07-camada-de-aplicacao-do-plano/f340-m07-a09-definindo-o-dto-de-retorno-dos-planos.md) · [Spies dos parâmetros enviados para o repositório](../m07-camada-de-aplicacao-do-plano/f340-m07-a11-spies-dos-parametros-enviados-para-o-repositorio.md) →
