---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes integração usecases categorias"
aula: 1
titulo: "Teste de integração do usecase de criação"
duracao: "08:23"
status: transcrita
conteudo_id: 7742
video_id: "75ace11d-8851-49b6-8d39-5167c68c1e22"
temas: []
---

# Teste de integração do usecase de criação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes integração usecases categorias](f338-m07-testes-integracao-usecases-categorias.md)

← [Testar e implementar repository delete](../m06-camada-de-infraestrutura-categoria/f338-m06-a15-testar-e-implementar-repository-delete.md) · [Teste de integração do usecase de deletar](../m07-testes-integracao-usecases-categorias/f338-m07-a02-teste-de-integracao-do-usecase-de-deletar.md) →

## Transcrição

**[00:00]** A partir de agora, a gente começa uma importante etapa do nosso projeto, onde a gente vai fazer uma cobertura de testes bem legal, que é o seguinte, eu vou testar o nosso User Case, que é a nossa Cama de Application ali, e com isso, então, a gente vai conseguir fazer esse teste, fazer uma cobertura geral, ou seja, a gente vai testar ponta a ponta, tudo o nosso projeto. Não um ponto a ponto, não, um teste end-to-end, mas um teste de integração, onde eu vou pegar o nosso Application, que é o nosso User Case, aí a gente já consegue testar o Repositor sem mocar nada, então perceba, já vou testar a nossa entidade, onde a gente vai fazer um teste mais vida real mesmo, é exatamente isso que a gente vai começar a partir de agora, neste módulo. Então, considera esse módulo como um bônus, como a gente, por exemplo, vai fazer uma cobertura maior de testes, faz interessante isso, e bora fazer.

**[00:45]** Então, como é um teste de, no caso, integração, ele é uma cadernha de testes, fecha, lembrando que o Largo tem comandos para a Rob fazer esse teste para a gente, para a gente criar nossas classes de testes, e só vamos ver aqui qual é a implementação que a gente usa o teste de integração primeiro, lembrando que o nosso User Case já tem teste de unidade, que garante o comportamento individual dele. Então, vamos sair aqui do nosso User Case e começar por este, vou ter que copiar aqui o nome da classe, vamos gerar um novo teste, então PHP, item, make, dois pontos, teste, create categoria User Case, teste, lembrando que a gente sempre joga com o mesmo namespace, é uma boa prática para fazer isso, como ele está dentro de Core e User Case categoria, então a gente tem que fazer a mesma coisa, vai copiar aqui, você, colo aqui, só que eu tenho que escapar este barra, vai ficar lá dentro de Core, User Case, vamos sair desse Core, vou jogar Core, porque os outros eu joguei com app, vai ficar dentro de Core, User Case categoria, perfeito, não esqueça também do sufixo aqui, teste, perfeito, vou usar o ctrl-z para fechar aqui, e vamos criar o nosso teste para validar este cara.

**[02:18]** Vamos aqui de teste, neste caso em especifico, este teste aqui eu vou deixar com underscore, para ficar diferente, vou ver que tem todas as possibilidades possíveis, chamo ele de teste, veja o tamanho que a gente está fazendo aqui, posso chamar até de exec, para falar que eu estou testando o meta exec do nosso User Case, ok, então, teste, create, a primeira coisa que a gente faz é criar uma instância deste cara, vamos criar aqui, de User Case, vou usar o ctrl-z para fechar ele, aqui a gente tem que injetar o nosso repositor, que eu já posso injetar o próprio repositor aqui no intermento, interface, eu passo o repositor, eu passo o nil, até agora, repositor, eloquente repositor, nele que eu tenho que passar o model, vai gerando aqui, vou usar o tag int graph, vamos criar o nosso repositor, e aqui eu tenho que injetar o model, o nil, até agora, ok, e aqui neste caso eu só vou renomear

**[04:00]** ele, para chamar que é model, para a gente não confundir, saber que esta categoria é o model, perfeito, agora está ok, aqui no User Case, a gente vai chamar, veja, o meta execute, e eu tenho que passar um detour de entrada, então no detour de entrada, mais ou menos com uma variável chamada responseUserCase, a gente tem que passar este detour de entrada, vou passar aqui, nil, vou pegar o nome certinho para não ter erro, vou pegar o input, e nil aqui a gente passa os dados, e perceba que neste caso a gente está testando também, eu nem precisaria daqueles testes de integração do nosso repositor, porque aqui de certa forma eu já estou testando tudo, automaticamente eu vou testar também os dados no banco, inclusive a gente vai fazer isso para verificar se o dado realmente foi persistido no banco, a gente vai usar novamente o teste de integração dos, ou seja, o teste de integração também do repositor, chamada de infra, eu vou passar o name, teste, o nome recebe o teste, a description opcional, vou passar apenas o name, fica bem simples aqui para a gente.

**[05:30]** Então o que é que tem que ser o response? Primeira coisa que eu vou verificar, eu posso verificar se ele estava retornando uma instância disso, categoral de input show, copiar aqui, mas aqui no teste de unidade eu estou verificando este tipo de retorno, verificando isto, onde não tem necessidade, eu vou testar se o registro realmente foi persistido no banco, vou testar o response, o que ele me devolveu, ou seja, eu posso verificar, por exemplo, retornar uma categoria, retornar um ID, o tipo mesmo, o tipo de response que ele está me dando, não precisa, porque no teste de unidade ele já valida isso, concorda comigo? Então diz, acerto, equals, então o que é esperado?

**[06:17]** Vou esperar que o name seja este valor, e aqui eu pego o nosso response useQuiz, name, para verificar o que ele está me retornando, tem que ser igual. Próximo teste, eu posso verificar se ele me retornou um ID, poderia verificar até se o ID é válido, mas não tem necessidade, porque de certa forma a nossa entidade já cria-se, a ID já valida, então está tudo ok, porque se para algum motivo criar um ID válido ali, já estou na recepção, então está certo. Por exemplo, aqui ele diz, acerto, notNull, notEmpty, e a gente pega aqui o nosso response useQuiz, ID, estou verificando se ele está retornando um ID, e eu vou verificar se a nossa entidade existe no banco, se realmente foi persistido, então o Laravel tem um teste para isso, acerto, inDatabase, acerto, inDatabase, no mesmo, Database, nova tabela, e aqui a gente verifica se realmente existe, eu posso verificar por exemplo se existe um registro cujo ID é igual a este, vou poder verificar o nome, não faz, estou validando que realmente tem este ID no banco, então o teste de integração aqui está pronto, é isso, vou dar um CTRL

**[07:57]** ALT R para rodar os testes, e passou, vou aumentar aqui para a gente ver, pode ser que ele passou, vou rodar aqui de novo, vou rodar de novo para ter certeza, CTRL J, ALT R, e fiz um teste, que é o Dash Rendering, e três exceções, passou pelos nossos três testes, então está certo, bora para o próximo.

---

← [Testar e implementar repository delete](../m06-camada-de-infraestrutura-categoria/f338-m06-a15-testar-e-implementar-repository-delete.md) · [Teste de integração do usecase de deletar](../m07-testes-integracao-usecases-categorias/f338-m07-a02-teste-de-integracao-do-usecase-de-deletar.md) →
