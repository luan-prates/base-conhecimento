---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 20
titulo: "Criando e testando o caso de uso de remover um plano"
duracao: "11:03"
status: transcrita
conteudo_id: 12804
video_id: "9c2769ce-24fa-47fa-a9cf-579bdc7bca4a"
temas: []
---

# Criando e testando o caso de uso de remover um plano

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Estourar uma exception quando nao encontrar um plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a19-estourar-uma-exception-quando-nao-encontrar-um.md) · [Criando e testando o caso de uso de listar todos os planos](../m07-camada-de-aplicacao-do-plano/f340-m07-a21-criando-e-testando-o-caso-de-uso-de-listar-todos.md) →

## Transcrição

**[00:00]** Continuando, agora o que ainda falta fazer? Lá naquele nosso interface, pegar aqui o nosso impostor interface, o próximo agora é deletar o registro, então vamos criar o próximo teste para esse cara aqui. Vamos dentro de feature, vamos dentro de unit, or, plan, application, use case, agora a gente vai criar o que vai deletar. Eu chamei de remove ou delete, tanto faz. Delete, plan, use case, unit, test. Fácil fazer isso aqui porque a gente amassou bastante nos outros. Vamos dar um use aqui. Nosso delete, plan, use case. Vamos criar aqui o nosso teste.

**[00:46]** Delete, plan, beleza. Agora faz um use case, 7new, delete, plan, use case. Novamente a gente faz o nosso impostor. Define aqui o nome do parâmetro, impostor. E aqui eu pego o do mock repositor. O mock repositor eu vou pegar desse edit aqui para facilitar para gente, porque esse mock repositor eu vou precisar do find by id. Eu posso passar apenas o id, eu poderia passar o plano também, sem erro, do jeito que você quiser.

**[01:47]** Certo? E aqui vai muito o caso de uso das dependências, não das dependências, mas dos requisitos, enfim. Criar o nosso mock repositor. O mock repositor, beleza. Vou pegar daqui. Vou deixar um pouco de aba aqui para ficar mais fácil. Aqui o nosso mock repositor, beleza. Ele vai ter um método, delete, é delete mesmo, está lá na interface.

**[02:38]** Delete, beleza. Aqui o parâmetro, a gente vai definir se passou o parâmetro correto, vamos criar aqui o nosso parâmetro. O id, recebe, find, o id, pego nosso objeto de valor, random, vou criar um novo id aqui. Aí aqui, no parâmetro, para ver se passou o valor correto, chamou uma vez o nosso método delete, beleza. E o retorno, vou retornar TRUE, aí eu posso usar um sinal de retorno TRUE, outro de retorno FALSE. Se a gente quer saber se deu certo ou não. Aqui o find by id. E o id aqui.

**[03:32]** Beleza, então aqui ele retorna o plano, é só para garantir que eu estou chamando o find by id, para caso eventualmente eu tente chamar um plano que não existe, ele simplesmente dá uma falha. Restore reception, nosso use case ainda não existe, então vamos criar este use case. Aplication, use case, vamos criar aqui o nosso delete use case, para adiantar aqui, vamos ser mais rápido. Vamos copiar aqui de um outro, vamos chamar de delete plan use case, beleza, recebe o constructor aqui, no execute, recebe aquele input, porque aqui a gente tem um DTO que recebe apenas o id, esse input plano.

**[04:25]** É o que eu preciso. Então, input, plan DTO, e vai retornar aqui um boolean. Acho que aqui já muda bastante, não estou seguindo tão a risca do TDD, não estou sendo tão criterioso com isso, mas a gente já está sendo mais direto, porque a gente já trabalhou bastante estes pontos. Vamos voltar aqui, e definir o nosso use case, beleza. Agora que é o nosso use case, a gente chama o método execute, no execute a gente passa o input, o nosso new input plan DTO, passando aqui o id, maravilha, ali eu estou verificando se está passando o id certinho, então veja que está tudo ok, estou sendo só um pouco mais rápido aqui, porque a gente já viu bastante estes pontos.

**[05:22]** Aqui eu pego o response, aí o response eu posso simplesmente tornar um true ou falso, ou eu poderia ter um DTO para ele também, quanto faz, depende muito dos requisitos do sistema. Se a gente continuar a reta criteriosa aqui, o que eu posso fazer? Vamos criar um DTO de saída. Faço no xpack, verifico o nosso response, posso verificar se ele é simplesmente um true ou falso, substituir instance of delete output plan DTO. A gente vem aqui e defina que ele tem que retornar este cara, que não existe ainda, a gente vem aqui e cria o nosso output plan DTO, basicamente ele vai ter uma propriedade aqui, com um region, indicando se deletou ou não, deleted, control ou falso.

**[06:54]** O que mais eu preciso? Eu pego aqui o parâmetro dele, deleted, e verifico se o valor é true. Neste cenário, a gente retornou um true, depois a gente pode utilizar um para retornar um falso, verificar se ele realmente está retornando falso, não está retornando sempre um valor default. Agora para implementar aqui, vai ter uma série de falhas, então primeiramente a gente chama o nosso find, repositor, findid, pegando aqui o nosso input de entrada id, beleza. Ele retorna uma int, que é a int que eu vou removê-la.

**[07:41]** É só para estourar a récepta, caso não encontre, e agora eu faço um dis, repositor, delete. No delete, eu poderia passar a int, mas no caso a gente definiu que eu vou passar apenas o id, aí o id eu posso pegar do input ou da própria int, tanto faz. Então aqui eu pego o id. Isso aqui me dá um response, é o deleted ou não. Agora a gente vai fazer um return, new, delete, output true. E aqui no parâmetro deleted, a gente passa o nosso response, só isso e nada mais. Isso já garante o comportamento certinho.

**[08:29]** Vamos rodar aqui, vamos ver se a gente acertou de primeira. Acertou! E como a gente já fez isso aqui bastante, então está bem claro aqui os conceitos. O que você poderia fazer também é que, embora já vai ficar maçante esse teste, esse flaque show de true, quando eu não encontrar. Então o que eu vou fazer aqui? Preciso implementar este. Vou implementar apenas este aqui, no findById. E aqui, o que ele vai retornar? Ele vai retornar um new entity. Então ele vai instalar essa exception.

**[09:23]** Quando eu chamar aqui o nosso execute, não precisa não, acertou aqui. E que eu só verifico se instala uma exception, quando eu tentar deletar algo que não existe. Então ele vai instalar uma exception do tipo notFoundException. Lembrando que eu podia verificar inclusive a mensagem. O que eu vou fazer aqui? Aqui. Aí. Perfeito. Aqui eu estou garantindo também que vai instalar uma exception quando eu tento deletar uma entidade que não existe no banco.

**[10:15]** Perfeito. Então veja que está tudo passando certinho, exatamente como tem que ser. Então se existe a entidade que está deletando, se não existe, ele não deleta. Agora eu posso fazer um outro teste aqui, semelhante a este. Vou mudar aqui. Um return falso. Porque aqui agora o que eu faço? Eu mudo só o return. Falso. Obviamente podia ter feito dentro do próprio teste ali mesmo. Vou mudar do mock. E aqui retorna falso. Só para garantir que a gente não está retornando um valor fixo. A gente retorna um valor de acordo com o que o repositório retorna para a gente. É isso aí.

**[11:00]** E bora continuar.

---

← [Estourar uma exception quando nao encontrar um plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a19-estourar-uma-exception-quando-nao-encontrar-um.md) · [Criando e testando o caso de uso de listar todos os planos](../m07-camada-de-aplicacao-do-plano/f340-m07-a21-criando-e-testando-o-caso-de-uso-de-listar-todos.md) →
