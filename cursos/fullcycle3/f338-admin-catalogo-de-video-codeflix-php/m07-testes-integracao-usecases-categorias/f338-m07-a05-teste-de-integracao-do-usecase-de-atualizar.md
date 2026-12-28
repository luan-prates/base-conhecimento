---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes integração usecases categorias"
aula: 5
titulo: "Teste de integração do usecase de atualizar"
duracao: "05:09"
status: transcrita
conteudo_id: 7746
video_id: "270f1d8f-e492-4cea-a747-c1901371d6e8"
temas: []
---

# Teste de integração do usecase de atualizar

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes integração usecases categorias](f338-m07-testes-integracao-usecases-categorias.md)

← [Teste de integração do usecase de listagem de categoria](../m07-testes-integracao-usecases-categorias/f338-m07-a04-teste-de-integracao-do-usecase-de-listagem-de.md) · [Baby steps no tdd e implementar controller de listagem das categorias](../m08-criar-controllers-de-categorias-e/f338-m08-a01-baby-steps-no-tdd-e-implementar-controller-de.md) →

## Transcrição

**[00:00]** Então, para encerrar aqui a nossa etapa de testes, que é justamente o nosso teste de integração dos use cases, falta apenas agora o nosso de update, então vamos trabalhar neste caso. Novamente, vou dar um CTRL J, vim aqui no meu terminal, no meu bash, certa para cima, e agora vamos criar aqui o nosso teste de update. Vamos criar o nosso teste de update, vou copiar de algum outro aqui, só para a gente ter tempo de trabalhar, vou pegar o dongle delete, novamente eu repito, eu não vou verificar se a história não é certa, por causa do password não existe, porque a gente já fez este teste de integração do repositor, então já ficou lá, já temos a cobertura de teste para isso.

**[01:03]** Vamos cortar aqui o nosso módulo, aqui nós temos um vídeo específico, que é o update, o input, a gente tem que passar o ID do registro que eu quero editar, que é um ID válido, se não for o válido vai gerar um excerto, vamos passar um ID que está lá no banco, aqui eu criei um registro lá no banco, certo, o que mais eu preciso passar, eu preciso passar um name, ou seja, o valor que eu vou atualizar, e os demais dados são opcionais, então aqui eu vou passar um, eu não vou passar description, porque eu vou testar qual vai ser o comportamento quando eu não passar description, porque ao invés do meu registro, você teve o válido lá como NULL, é interessante testar isso, então vamos passar aqui um name, lembra que ele gerou um name lá no banco, e aqui a gente está atrasando esse nome, eu não vou passar description justamente para ver se vai ser algum excerto, o importante é isso,

**[02:44]** agora o que a gente pode verificar, eu vou verificar se ele está me retornando os dados corretos, ou seja, se ele está me retornando os dados que foram atualizados, então a posição diz Offsearch Peoples, o que esperar, vou testar aqui o name, que é a única informação que eu terei, o valor esperado para o nome é este daqui, então eu vou pegar a nossa responsa e vai retornar a resposta exatamente como foi atualizado no banco, a description vai permanecer a descrição que já tinha antes, a description, o valor esperado é o que já está no banco, a gente poderia estar usando dois testes, um que eu atualizo e o outro que eu não atualizo, vamos ver como eles são descartados, então aqui veja, eu estou passando a description que já é esperada, e aqui eu pego a description que retornou, o que mais, eu posso verificar se realmente retornou o banco, no caso que eu estou retornando apenas o retorno, embora já, o retorno é o que está no banco, mas é interessante, vou rolar este teste aqui para ver se tem algum erro, se pegou alguma coisa, ctrl alt R, passou perfeito, maravilha, bora para o próximo, agora eu vou verificar se este dado é realmente este no banco, então eu pego o nosso list, a set, has database, database, F, nome da tabela, database, e eu vou verificar se lá no banco realmente é atualizado, vou verificar se o name seja igual ao que ele me retornou, ctrl alt R, e está passando,

**[04:33]** então com isso a gente zerou agora, e perdeu o nosso teste de integração, nosso use case, perceba que este teste a gente conseguiu pegar alguns bugzinhos que tinha na nossa aplicação, que são um ponto bem importante, algumas coisas que a gente não tinha terminado de implementar, como por exemplo o nosso retorno da entidade no próprio repositório, e com isso a gente zerou todo o teste de integração dessa parte onde a gente testou diretamente o nosso use case, e a gente testou a integração com a entidade, justamente o nosso domínio ali, o teste de integração com a infra, e deu certo, então espero que por hora os bugs sejam ok, e vamos encontrar mais bugs, é isso aí, e bora!

---

← [Teste de integração do usecase de listagem de categoria](../m07-testes-integracao-usecases-categorias/f338-m07-a04-teste-de-integracao-do-usecase-de-listagem-de.md) · [Baby steps no tdd e implementar controller de listagem das categorias](../m08-criar-controllers-de-categorias-e/f338-m08-a01-baby-steps-no-tdd-e-implementar-controller-de.md) →
