---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases cast members"
aula: 9
titulo: "TDD e usecase de atualizar o cast member"
duracao: "15:18"
status: transcrita
conteudo_id: 8071
video_id: "6e1b63ef-069b-4a6c-9341-b66870e56c58"
temas: []
---

# TDD e usecase de atualizar o cast member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases cast members](f338-m16-use-cases-cast-members.md)

← [TDD e usecase de listar os cast members parte 2](../m16-use-cases-cast-members/f338-m16-a08-tdd-e-usecase-de-listar-os-cast-members-parte-2.md) · [TDD e usecase de deletar o cast member](../m16-use-cases-cast-members/f338-m16-a10-tdd-e-usecase-de-deletar-o-cast-member.md) →

## Transcrição

**[00:00]** agora então nós vamos implementar o nosso use case de update update de cache member, então bora lá a primeira coisa criar o nosso teste, ctrl j aqui, venho aqui em bash teste, seta pra cima, pego o último comando e vamos criar o nosso update cache member vamos dar aqui o nosso use case, o nosso cache member, update cache member use case use case, vamos definir o name space dele também, vamos de brash vamos criar esse cara agora, nome de source, core, use case, cache member, cria um novo arquivo vou abrir de um outro porque a gente não é bobo nomeio aqui para update cache member, o singular, hoje a gente usa um novo, deixo ele bem simples, só pra atrás da erra aqui agora eu passo esse R a mais

**[01:44]** o nome do arquivo aqui também ficou errado e aqui a gente espera no construtor o nosso mock do repositor, então vamos usar o nosso mock do repositor aqui vou pegar de algum outro mock do repositor, import nosso mock, vou deixar ele aqui em baixo o que mais vamos utilizar no update?

**[02:32]** também vamos utilizar o findById, posso deixar o findById porque primeiramente a gente recupera a entidade porque o domínio, ou seja, a nossa camada de infelizidade, exception, caso não encontre essa entidade pelo id vai chamar apenas uma vez, beleza, e retorna a entidade, então tem mock a entidade também deixa eu pegar de um outro lugar aqui o nosso mock de entidade e também o nosso id certo, então eu pego o id, deixa eu importar esse package do id ficou errado, bastante atenção ao que você importa eu gero o id, beleza, vai devolver a entidade, põe o nome aqui, tem que pegar o nosso castNumberType o id é o nosso value, ou seja, não é esse cara aqui também para...

**[03:46]** o id vamos ir bem coerentes, fica mais fácil quando a gente bate o olho aqui saber exatamente o que esse cara aqui representa, porque a gente está mockando a entidade já com o método id e o nosso createApp estamos mockando o repositor com o método findById que a gente não vai chamar a única vez, passando o id e retorna a nossa entidade e também a gente tem que ter o método aqui de update aqui, vamos ter o nosso método update vou garantir que chamo ele uma vez, posso utilizar o once e ele retorna a própria entidade, entidade atualizada, perfeito o nosso repositor está mockado certinho, se quiser jogar para um método para ficar menor esse método aqui de teste, se quiser jogar também um mock da entidade para outro método como você quiser, perfeito, perfeito, perfeito então agora eu venho aqui e vou garantir que criei também o nosso método execute vai dar erro obviamente porque o execute não existe já parou o erro aqui, e hoje eu vou criar o nosso dtools também para adiantar aqui para a gente, como eu já fiz várias vezes, várias vezes

**[05:28]** eu vou vir aqui no nosso dtools de categoria, por exemplo temos aqui o de update, eu não controlo o C nessa pasta eu vim aqui agora no cacheMember e não controlo o V eu nomeio aqui para update apenas nomeio esse arquivo, onde tem categoria, eu coloco cacheMember cacheMember atualiza aqui, para cacheMember updateInfoTool onde eu vou receber o ID do cacheMember que eu vou editar o name, aqui eu vou mudar esse tipo, vamos usar mais do PHP8 não precisa do descriptor, apenas o name, que é a única coisa que eu mudo é simples, então eu recebo o ID e o name, beleza agora eu vou renovar esse outro aqui também aqui é o nosso de output, tem categoria, eu coloco cacheMember e nomeio o arquivo, e nomeio também o nome da classe aqui eu vou retornar o ID, o name e o creator então o type também temos o int, type, perfeito os títulos também já estão criados eu nomeio o namespace para update, só que aqui é cacheMember

**[07:16]** atualizar o namespace deste, tenho que atualizar este daqui também agora sim, então o namespace atualizado, ficou de entrada e saída certinho deixa eu botar um pouco de classe aqui, para o trabalho aqui do nosso teste deixa eu importar esse nosso título importar o nosso filme de entrada, e aqui no filme de entrada tem que mocar ele para passar no método execute moqueInputsUtil, recebe mocker, mocks e no nosso de input, a gente passa o ID, que eu vou editar, e o novo name e o novo nome eu jogo o nosso título de entrada, aqui eu vou colocar o que eu espero, um título de saída, ou seja, espero que seja aquele título de saída

**[09:04]** instancePath, o que a gente espera, que seja justamente aquele cacheMember updateOutputsUtil, então espero que a saída seja exatamente essa, e pronto no teste eu já estou garantindo, passando exatamente o tipo de retorno agora eu volto aqui para o nosso useCase, o método execute agora vai receber o nosso arquivo de entrada, vou importar o arquivo de use, exatamente como a gente fez aqui no teste, até facilita opa, aqui está pegando um cache, agora aqui, até que a gente já tinha interpretado o método execute lá antes aqui se eu importo e falo que o parâmetro input aqui tem que ser desse tipo de entrada, ou seja, o input ficou e a saída é deste cara a gente já tem aqui nos nossos testes, garantindo o que tem, chamar o nosso método find e o método update então a primeira coisa que a gente faz aqui, eu vou reparar a entidade lá em torno da camada de infra

**[10:49]** então eu faço disso, repositor, findById, onde eu passo o nosso parâmetro id, ou seja, pego o nosso input id quem não encontrou essa entidade ele já explora no except, onde já está tudo certo, pelo menos essa responsabilidade da camada de infra que encontrou, agora eu pego a nossa entidade que encontrou e vou fazer um update onde eu passo o name e eu pego aqui o nosso input name, passando o novo name, que é o name que vem no nosso input de entrada e agora a gente já tem a nossa entidade autorizada, ou seja, com o novo nome dela e agora eu chamo o nosso repositor novamente, repositor, chamo o método update e nele eu passo a entidade atualizada, com o nome atualizado e por último, eu retorno o nosso DTO de saída então aqui na saída eu passo o id, eu posso pegar o próprio retorno do método update, que me retorna a entidade de novo ou posso pegar a entidade que já tem que estar na mesma, então eu vou passar aqui o id deixa eu ver se não vou testar aqui, eu estou passando esse id, deixa eu ver, aqui, está aqui aqui a gente pegou um mock identidade, eu tenho um id, perfeito o próximo parâmetro aqui é o name, eu pego o type name, que é o nome atualizado

**[12:43]** o próximo é o type, aí eu pego o nosso entity type, lembrando que esse type é um e não um, e para pegar o valor, leve, e por último eu create app, vou passar um string, pego a nossa entidade, create app, e perfeito, é isso está tudo certo, o nosso teste também está criado, e bora para o da verdade, vou mandar o teste aqui, e não passou acho que nessa camada agora, nesse módulo aqui, nenhum passou de primeira, passou quase entidade, cache member, construtor, tem que ver se importou, talvez esqueci de cortar alguma coisa, isso é um teste quando você copia deixa eu ver aqui aqui é esse cara não importou a entidade cache member, foi importada aqui agora sim ainda tem um erro, linha 44 deixa eu ler aqui de novo, é importante ler aqui porque

**[14:33]** é uma questão do repositor, eu vejo que ele espera um repositor, eu falo que espera este cara, o OneClassic implementa o repositor o que acontece, o que a gente fez está certo, o repositor, mas eu não importei o nosso STD class, eu não importei a interface, é a vantagem de copiar coloco de novo, tem um erro, mas está quase chegando lá, agora o meta-update não existe, ah tá, porque a gente criou o mock da entidade aqui mas, eu não criei o meta-update, não moquei o meta-update da nossa entidade, faltou erro também eu criei o nosso update, coloco de novo, finalmente, passou, bora para a próxima

---

← [TDD e usecase de listar os cast members parte 2](../m16-use-cases-cast-members/f338-m16-a08-tdd-e-usecase-de-listar-os-cast-members-parte-2.md) · [TDD e usecase de deletar o cast member](../m16-use-cases-cast-members/f338-m16-a10-tdd-e-usecase-de-deletar-o-cast-member.md) →
