---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 4
titulo: "Validando retorno do use case com TDD"
duracao: "06:36"
status: transcrita
conteudo_id: 12788
video_id: "fa65421c-e423-4be9-a2c8-64316ee7e22f"
temas: []
---

# Validando retorno do use case com TDD

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Definindo a estrutura do use case com TDD](../m07-camada-de-aplicacao-do-plano/f340-m07-a03-definindo-a-estrutura-do-use-case-com-tdd.md) · [Refatorando teste com mock](../m07-camada-de-aplicacao-do-plano/f340-m07-a05-refatorando-teste-com-mock.md) →

## Transcrição

**[00:00]** Continuando, agora o que a gente tem que fazer? Tem vários passos ainda, a gente tem que refatorar esse teste aqui, a gente pode garantir também que aqui por exemplo, no nosso use case, a gente simplesmente retornou um Output Ito. Esse Output Ito não retorna nada, não é o que eu preciso. O que é que eu preciso no final das funções que ele retorna? Uma entidade acoplada, a gente pode utilizar o padrão decorator, entender assim, decorada por esse Ito. Então, por ora, o que a gente pode fazer aqui? Eu vou definir, não por hora, a gente vai fazer assim, de forma mais verbosa, depois a gente vai refatorando. Eu vou definir aqui as propriedades que eu vou retornar, vou retornar o id, não precisa ser do tipo id, nesse caso aqui é um string e está ótimo pra gente, porque no final das contas que vai virar um objeto JSON. Vou retornar também o name e vou retornar também a description. Poderia retornar outras informações, como data de criação, deixa eu ver o que tem no nosso plano, para relembrar aqui. A gente não colocou data, nem nada do tipo, se tivesse eventualmente data de criação, outras informações que seriam relevantes, poderia colocar aqui. Beleza? Então, esse é o nosso output, aqui já começa a dar um erro, por quê? Porque agora, eu preciso passar alguma informação, então eu vou passar assim, de forma bem verbosa, vou passar pro id, por enquanto o id eu vou passar uma string, só pra fazer passar, vou passar o id, o name e por último a description. Maravilha!

**[01:48]** Opa! Aí, o que a gente já poderia fazer aqui? O nosso expect, aí eu poderia aumentar nossa lista de expectativas, então eu pego o nosso response, verifico se ele retornou um id, aí eu falo o que tem que ser, por enquanto, to be, vejo que o valor por enquanto é errado, mas depois a gente vai refatorar isso, só pra verificar se ele retornou essas propriedades. Um id, name e por último description. Maravilha! Maravilha! O modo aqui, tem que passar, assim eu espero. Veja que não passou. Ah, porque eu utilizei to, é to be. Mas isso lá, já tá passando. Com valores inválidos? Sim, mas dentro do princípio do TDD, a gente fez o teste, fez falhar, agora a gente refatorou pra passar o teste, não quer dizer que passou da forma correta, e agora vamos fazer realmente passar da forma correta. Ok, por enquanto aqui, nesse nosso método findById, que é o que ele vai chamar, dá pra gente fazer spays, bastante coisas bem legais, ele vai retornar um return new plan, aí no plano aqui a gente passa as informações que eu preciso, name e description. E agora o que

**[03:42]** vai mudar, olha só que legal. Aqui, a gente vai fazer uma implementação já mais real, então vou pegar aqui um plano, que vai vir do nosso repositório, então diz, repositor, no meu método findById, onde eu passo o id, no id aqui, o que a gente passa? A gente pega o nosso input, a gente tem o nosso título de entrada, com o id. Só isso e nada mais, e agora aqui, retorno as informações como devem ser. Então, plan id, plan name, aí essa id aqui eu tenho que chamar aqui do método id, que retorna já a string, bonitinho pra gente, plan description. Viste que agora a nossa implementação tá real, mas a expectativa aqui do nosso teste tá diferente, ele espera que você retorne id, name e description.

**[04:47]** Aí a gente não tem ideia do que vai retornar, não pode ser NULL, então NOTE, SUB NULL, tem o teste pra isso, não pode ser NULL, é o que eu espero. Posso verificar se retornou uma string? Não necessariamente eu preciso, quando eu estou testando o DTU, mas eu poderia fazer assim, o BSTRING. Não pode ser NULL, tem que ser um STRING. Isso que vai passar por conta da incoerência desses valores, é que eu estou esperando o nome e a description, mas eu espero que retorne um name plan e description plan, com esse teste que tem que falhar, vamos ver. Olha só, falhou? Maravilha, veja aí. E agora a gente vem aqui e muda as expectativas, então tem que ser um name plan e description plan. Volta aqui de novo, e voilá, passou.

**[05:50]** Olha só que agora as coisas ganharam cor, então a gente validou inclusive o que retorna. Embora esse teste retorne aqui, também a gente tem que garantir isso, especialmente no nosso teste de integração, que depois a gente vai fazer isso, mas perceba que o comportamento do useCase já está ok, muito bem dentro do que a gente precisa. O useCase está certo, agora o que a gente vai fazer é refatorar esse teste aqui, para deixá-lo mais enxuto. No caso, eu não preciso ter todos esses métodos aqui, para mim o que importa é só esse aqui, foi o que eu tinha no final das contas, então para que eu vou ter que criar um stub com a implementação de todos os métodos? Realmente não faz sentido. Então a gente vai refatorar esse aqui e deixar apenas esse cara, para a gente utilizar um duplê de testes, que é um mocker. Então é isso aí e bora continuar.

---

← [Definindo a estrutura do use case com TDD](../m07-camada-de-aplicacao-do-plano/f340-m07-a03-definindo-a-estrutura-do-use-case-com-tdd.md) · [Refatorando teste com mock](../m07-camada-de-aplicacao-do-plano/f340-m07-a05-refatorando-teste-com-mock.md) →
