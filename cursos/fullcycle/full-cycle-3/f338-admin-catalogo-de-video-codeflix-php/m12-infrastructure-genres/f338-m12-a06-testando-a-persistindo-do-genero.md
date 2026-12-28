---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infrastructure genres"
aula: 6
titulo: "Testando a persistindo do gênero"
duracao: "04:38"
status: transcrita
conteudo_id: 8025
video_id: "a76e72c1-872c-47bb-8d57-f8eb29a3da01"
temas: []
---

# Testando a persistindo do gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infrastructure genres](f338-m12-infrastructure-genres.md)

← [Testando e persistindo o gênero](../m12-infrastructure-genres/f338-m12-a05-testando-e-persistindo-o-genero.md) · [Testando a persistência do gênero e categorias](../m12-infrastructure-genres/f338-m12-a07-testando-a-persistencia-do-genero-e-categorias.md) →

## Transcrição

**[00:00]** Continuando aqui, o que é que nós vamos fazer agora? A gente vai verificar, então, como que os dados foram persistidos, se realmente foram persistidos, se realmente estão ok, então é isso que a gente tem que verificar agora. Observe que a gente retornou pra gente aqui a entidade, o repositor, tá ok, tá perfeito, e agora eu tenho que validar se realmente foi persistido, ou seja, se realmente existe uma categoria que saiu de, ou com este name, enfim, é isso que a gente tem que validar. Então aqui, a primeira coisa que eu vou fazer, igual a gente fez lá na nossa categoria, vou verificar se este cara aqui realmente está implementando a interface, então através do teste, a gente verifica isso. Eu não posso fazer apenas neste caso aqui, eu poderia fazer um teste específico só pra validar isso, por exemplo, posso fazer um teste específico só pra validar que este cara aqui está realmente implementando a interface, então faço um teste, está certo, instance off, ele precisa utilizar a interface, que é justamente aquela aqui, interface, repositor interface, perfeito.

**[01:14]** Agora aqui, passou, beleza, então realmente está implementando a interface, ponto extremamente importante, aí é bom que foi separadinho, e agora eu vou validar estes caras aqui, eu já sei que persistiu no banco, então, o que mais podemos fazer, eu não preciso necessariamente validar aqui o retorno, eu posso verificar direto no banco, o Largo tem recursos pra isso, mas eu também posso verificar aqui, verificar um assert equals, por exemplo, invisc, assert equals, então o que é esperado, é esperado que tenha no banco persistido algo exatamente como este aqui, vou verificar se tem um name, que já é este, eu pego uma response, name, passo aqui, passou, eu posso verificar item por item, por exemplo, aqui eu pego a nossa entidade, o id da entidade, lembrando que esta entidade aqui, ela é do tipo id, eu posso converter isto aqui para um string, e eu vou verificar se persistiu no banco, no caso, não que persistiu no banco, mas o que me retornou também, eu posso fazer o casting, mas como os dois casos que é o id, eu posso fazer assim mesmo, vamos sair aqui, vamos ver se vai dar certo, está passando, então veja que o valor está ok, e agora eu vou verificar no banco mesmo, então aqui está sendo this, assert, database, x, qual que é a tabela, aqui é a tabela de gems, e aqui na tabela de gems, eu vou verificar

**[02:56]** se existe um valor cujo id é igual a entidade, para verificar se realmente utilizou o id da entidade que ela criou para a gente, e realmente existe, lá no banco de dados ninguém tem este valor, aí a gente poderia verificar o e-mail, não e-mail, nome, executive e etc, então está ok, está inserindo certinho, a gente ainda pode inclusive fazer testes, por exemplo, aqui a gente pode testar um insert falso, onde eu insiro com o valor de falso, por exemplo, assert deactivate, nesse caso aqui a gente passa ele com o valor de falso, ou seja, executive, ou melhor, eu posso pegar a própria entidade, chamo deactivate, aí logo o valor dela está falso, do executive, aí a gente persiste ela no banco, não precisa verificar os outros valores, já que a gente verificou antes, a única coisa que eu vou verificar aqui, posso verificar o id, interessante, então essa roda aqui já tem que passar, passou, mas eu vou verificar também se o valor da coluna executive é falso, se não for falso, olha aí, já é falso, na hora para passar, beleza, funcionou certinho, veja que deu certo, e é isso, a gente vai fazer mais testes aqui nessa parte do insert, que tem outras peculiaridades que a gente tem que prestar atenção, mas no geral está bem ok.

---

← [Testando e persistindo o gênero](../m12-infrastructure-genres/f338-m12-a05-testando-e-persistindo-o-genero.md) · [Testando a persistência do gênero e categorias](../m12-infrastructure-genres/f338-m12-a07-testando-a-persistencia-do-genero-e-categorias.md) →
