---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes integração usecases categorias"
aula: 4
titulo: "Teste de integração do usecase de listagem de categoria"
duracao: "10:24"
status: transcrita
conteudo_id: 7745
video_id: "bc7f35d4-2518-4b1c-a7cd-b6d864bad50b"
temas: []
---

# Teste de integração do usecase de listagem de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes integração usecases categorias](f338-m07-testes-integracao-usecases-categorias.md)

← [Teste de integração do usecase de listagem das categorias](../m07-testes-integracao-usecases-categorias/f338-m07-a03-teste-de-integracao-do-usecase-de-listagem-das.md) · [Teste de integração do usecase de atualizar](../m07-testes-integracao-usecases-categorias/f338-m07-a05-teste-de-integracao-do-usecase-de-atualizar.md) →

## Transcrição

**[00:00]** Agora, a gente vai usar o nosso teste para listar de única categoria, lembrando que eu não vou verificar, por exemplo, se eu tentar retornar a categoria que não existe. Ele retorna aqui um not found, ou seja, retorna ali um except, eu não vou validar isso porque lá no nosso teste de integração do repositor, a gente já fez esse tipo de verificação. Eu simplesmente vou retornar a categoria que realmente existe, para validar que a integração entre o nosso use case, domain e infra está tudo ok. Vamos lá. Ctrl J, aqui no meu bash, certa para cima, e agora eu vou buscar aqui o nosso list, que era o Cegor, use case, com o suplixo test. Usar aqui, test list.

**[00:58]** Como a gente não é bobo, eu venho aqui e copio essa loja, ou pede uma outra. Agora aqui eu tenho a instância do nosso repositor, o módulo, deixe-me importar ele aqui. Agora temos o nosso list, o Cegor, importou certinho, e ele recebe aqui, o nosso Category Input IDO, eu faço 1000, Category Input IDO, passando o ID, para me passar esse ID, eu tenho que ter um ID que realmente exista, então eu vou criar um novo registro no banco.

**[02:12]** A gente acabou de criar um novo registro no banco, e o parâmetro ID, a gente passa o ID que está no banco, para um ID que realmente existe. Perfeito? E o que eu posso verificar? Posso verificar se está me retornando os dados corretos, ou seja, verificar se os dados que me retornaram, são os dados que realmente estão no banco. Pode ser um disso, assert equals, vou verificar aqui, o valor esperado, que está no banco. Verificando o nome, vou verificar aqui o response, que ele me deu, e o useCase. Verificar se os valores match.

**[03:07]** Vou verificar o nome, vou verificar o ID, vou verificar tudo. Verificar a description, e está ok. Ctrl Alt R, opa, o que está esperado aqui? Eu vejo que a description saiu errada. Os outros acreditam que saiu certo, mas a description em si está errada. Vou verificar aqui. Essa box. Aqui, description. O que é que interessa a gente fazer?

**[03:58]** Eu vou verificar se está me retornando nessa description. Está me dando uma errada nessa description aqui. Vou aumentar a escala, só para passar pelo teste, mas o que importa para mim é esse dado pequeno. Então, ctrl J de novo, vou vender meu cache. Vou pegar o pattern test, menos meu install.fail. Aqui, passou, mas veja que a description está me retornando uma description vazia. Talvez ele não inseriu no banco, porque os outros que a gente não fez teste, foi a description. Então, a gente tem um bug no nosso código, provavelmente.

**[04:46]** Vamos executar aqui, o ID inseriu. A gente avaliou em outros casos que o ID realmente está inserido no ID que a gente passou. Agora esse description retorna vazio, legal. Vamos ver onde está esse erro. Por isso que é bom um teste, está vendo? Se a gente tivesse feito um teste de integração aqui, provavelmente isso passaria batido. Então, aqui está me retornando vazio. Vamos abrir o nosso infra, ou seja, o nosso repository, só para ver o que é que tem aí. Aqui, não está retornando o name. Já afinei a escala, então não tem retornado o script. Vai retornar apenas o ID e o name.

**[05:35]** E no caso do executive, eu posso retornar ele aqui, passar ele direto, ou posso também utilizar aqui o activateable ou disable, que vai mudar esses values. Então, o que a gente pode fazer, por exemplo? Criar o esquema variável. Aqui eu retorno a minha índice. O que eu vou fazer? Eu vou verificar se o valor que existe no banco pode ser um if, um if ternário mesmo. Se eu fizer um teste, converter esse value para boolean, embora ele retorne um boolean, se esse value aqui for um igualativo, a gente vai chamar aqui a nossa entidade, e ele tem um método lá, vou comprovar aqui para ficar mais fácil de ver, chamado activate, que vai passar o valor do executive para true.

**[06:38]** Caso contrário, a nossa entidade vai retornar o disable, que passa o valor para falso. Lembrando que tudo isso já está testado pelo nosso teste de unidade. Então, basicamente, a gente criou uma entidade com os dados que estão no DB, exatamente com os dados que foram persistidos no banco, e se o valor que eu mandei para cá, o nosso objeto que foi persistido no banco tiver true, ele passa o valor da entidade para true, que é o valor de full. Caso contrário, passa para falso. Perfeito. A gente pegou aqui um bug, na verdade não é um bug, mas um terreno que terminaram de implementar. Vamos voltar aqui para o nosso teste. Posso até remover esse debug que a gente abriu. Vou deixar ele aqui. Vamos no projeto de novo.

**[07:26]** Bota aqui o teste novo, só para a gente ver. Olha, agora deu um outro erro. Olha, já deu um erro em outra coisa. Vamos ver o que mais tem aqui. A gente já quebrou um outro teste. É bom acontecer isso, que a gente vai corrigir. O nosso teste mesmo, ele passou, agora deu um erro neste cara. E se a gente conferir aqui, a gente deu o erro, e se a gente for no exception do nosso domínio, que é o nosso int.validateException, eu já imagino o que seja, porque aqui é justamente o nosso str, que é no mMaxValue.

**[08:15]** E o que acontece? Como a gente está utilizando uma vector para inserir esses dados no banco, observa a quantidade de valores que inseriu. Essa quantidade de vectores que inseriu, ultrapassou o nosso mMaxValueLength, que é 255, se eu não me engano, o valor de fu. O valor que a gente deprimiu na nossa entidade. Então, o que a gente pode fazer? Eu vou inserir menos registros aqui. É bem fácil corrigir isso, eu acho. Zero. Então, o que eu vou fazer? Vou lá na nossa vector, vou descrever aqui para o nosso cartão agora, vector, e aqui no meu script, inserindo muitos registros, eu vou passar apenas 10.

**[09:02]** Para não ter problema. Ok? Vamos para o jótas de novo. Se eu só quiser passar por este teste em específico, eu vou usar o Ctrl Alt R para ver se está passando, veja que nele passou, vamos de novo, o jota, Ctrl Alt R, ele em específico está passando, então o debug dele aqui, ao invés de inserir na quantidade que a gente mandou lá, eu vou inserir só até o quê? Inclusive, vou inserir este teste aqui, vou botar o teste daqui, o nosso test script, Ctrl Alt R de novo, continua passando, perfeito. Agora vamos matar aquele outro teste que não está passando, que é, vou dar um Ctrl Alt, eu não tenho um atalho para gerar todos os testes, mas eu vou no meu Ctrl J, no meu Bash, para rodar este, e está passando, como a gente corrigiu a vector lá, passou também.

**[10:00]** Então veja que todos os testes passaram. Importante também, quando você rodar os testes, como a gente não usa atalhos que rodam o teste individual, muitas vezes você faz uma coisa que quebra a outra. Então veja que, se eu não tivesse dado os testes de Parma geral, teria passado algo batido, não teria pegado lá a nossa vector que tem saindo muitos registros no banco. Então, corrigido, a gente achou mais melhorias, correções, e até a próxima.

---

← [Teste de integração do usecase de listagem das categorias](../m07-testes-integracao-usecases-categorias/f338-m07-a03-teste-de-integracao-do-usecase-de-listagem-das.md) · [Teste de integração do usecase de atualizar](../m07-testes-integracao-usecases-categorias/f338-m07-a05-teste-de-integracao-do-usecase-de-atualizar.md) →
