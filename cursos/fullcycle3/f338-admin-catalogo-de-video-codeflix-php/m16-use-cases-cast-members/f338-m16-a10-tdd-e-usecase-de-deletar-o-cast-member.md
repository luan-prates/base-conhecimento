---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases cast members"
aula: 10
titulo: "TDD e usecase de deletar o cast member"
duracao: "11:03"
status: transcrita
conteudo_id: 8072
video_id: "9f359fa9-07eb-429a-880f-9dfd912e3ab2"
temas: []
---

# TDD e usecase de deletar o cast member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases cast members](f338-m16-use-cases-cast-members.md)

← [TDD e usecase de atualizar o cast member](../m16-use-cases-cast-members/f338-m16-a09-tdd-e-usecase-de-atualizar-o-cast-member.md) · [Criar teste do model migration e factory](../m17-infra-de-cast-members/f338-m17-a01-criar-teste-do-model-migration-e-factory.md) →

## Transcrição

**[00:00]** Vamos agora fazer o nosso último use case de castmember, que é justamente o nosso use case que vai deletar um castmember. Então, novamente, vou abrir meu terminal, CTRL J aqui, vem aqui em bash, já tá pra se pegar o último comando e agora nós vamos criar o nosso deleteCastMemberUseCase. Então, deleteCastMemberUseCase. Perfeito. CTRL J Então, primeira coisa, como sempre, useCase, recebendo deleteCastMemberUseCase. Obviamente, eu tô fazendo tudo do zero, tudo passo a passo, mas esse nível aqui do custo já tá bem mais avançado, você pode copiar no colando que é bem mais fácil.

**[00:55]** Ele pensa que muitas coisas eu faço assim justamente para questões didáticas. Se eu tivesse desenvolvido na extensão e tenho que ensinar isso aqui, ia ser bem mais fluido. Beleza? Vou deixar o namespace desse cara daqui. Vamos já criar essa nova class, comandos source, class, useCase, castMember. De novo, a gente não é bobo, eu venho aqui e copio o namespace. Vou copiar essa parte aqui dessa classe. Vou mudar aqui para deleteCastMember, deixa eu ver se eu não dou aqui tudo certo dessa vez. De novo, eu coloquei aqui o Rzinho, tá indo automático.

**[01:55]** Aqui tá certo, aqui tá errado. Até que se eu pressionar o ctrl aqui, deixa eu ver se tá bem, castMember, useCase. É, agora sim. Beleza? Agora no construtor aqui eu tenho que mocar o repositor, deixa eu pegar de algum outro lugar. O que é que o repositor aqui nós vamos ter agora? A gente vai ter um método delete, vai ser chamado uma vez e ele vai retornar um true.

**[02:49]** É isso, bem simples o nosso mocker do repositor nesse caso aqui. Não esqueça de importar o tdclass e importar a interface. Tudo que copiar sempre lembre disso, eu normalmente esqueço. Perfeito, esse roda aqui já vai falhar porque não chamou o delete. Hoje vamos continuar as demais implementações, a gente já tá bem acostumado a fazer isso daqui. Já vou chamar o método execute. Aqui, agora criou o nosso execute. Ele vai ter um DTO de entrada e saída, então o que é que a gente vai fazer? Posso copiar de algum outro DTO, já que é bem clássico, bem fácil.

**[03:38]** Vamos ver aqui no nosso de categoria, por exemplo, aqui nesse delete, vou pegar o código de gênero pra ser diferente. Pega o delete aqui, em ddcastMember, vamos ctrl v, em ddcastMember, vamos ctrl v, o diretório delete tá certo. E a gente tem apenas o nosso de saída, porque o de entrada a gente utiliza o mesmo daqui. Beleza, vamos só mudar aqui, delete, castMember, outputDTO. Maravilha, então o de entrada a gente vai injetar este cara aqui, onde passa o id. E até deixar essa id aqui é obrigatório. A gente não utilizou esse cara aqui porque você passou a id. Aí a gente tem que rodar os outros testes pra ver se não quebrou nada pra trás.

**[04:27]** Então aqui no nosso teste, eu tenho que morcar aqui o DTO. remoteInputDto, aqui eu tenho que passar o id do registro que eu vou deletar, vou pegar aqui o nosso id, onde eu criei em algum lugar. E ele só espera o parâmetro id, perfeito, remoteInputDto, um flag que a gente vai saber, importei isso aqui, importar o nosso id, que vai gerar o id pra gente, que é distpkg aqui, vou renomear ele pra ficar mais didático, então aqui eu gero o id, mocoRepositor, mocoInputDto, aqui o nosso response, e vou validar se esse response é um yes ou um yes, remoteInputDto, password instanceOf, eu vou verificar se isso aqui é um yes ou um yes, a saída que estamos dando no delete, castMemoryOutputDto, não esqueça de importar, e eu verifico se estamos

**[06:13]** retornando isso, o teste é bem simples, principalmente comparado aos outros, estou garantindo que o método delete foi chamado, estou garantindo o tipo de retorno, se eu rodar, obviamente não vai passar, e não tem que passar mesmo, a gente está na etapa read, agora, eu venho nesse cara aqui, e vou implementar ele, no execute a gente recebe um deleteCastMemoryOutputInput, nele tem um id, e o retorno tem que ser desse cara aqui, esse teste obriga isso.

**[07:08]** Eu tenho que chamar o nosso método delete, retorno falso, o VSCode buga de novo, o cabo não está funcionando, deixa eu reiniciar o VSCode, e ele volta a funcionar, iniciando aqui, o nosso VSCode de novo, e agora sim, e aqui eu pego o repositor, eu pego o repositor, ele obriga a gente a chamar o método delete, onde eu passo o id, que é justamente o nosso input de entrada aqui, e agora eu tenho que retornar, com o output, e nele nós temos a propriedade, success, retorno justamente o retorno da camada de infra, vamos ver se a deletou ou não, aqui está ok, aqui também está ok, aqui está ok, deixa eu ver se está tudo certo, eu quero passar isso de primeira, sempre vai ter esse package, vai ter isso, vou fechar o nosso mockery aqui embaixo, beleza, e vamos para a sorte, vamos ver, não encontrou

**[09:08]** este cara aqui, este aqui, deixa eu ver se no mspp lá está certo, aqui eu vou atualizar, agora sim, vamos rodar de novo, ainda não passou, justamente por isso que ainda não encontrado, abrindo aqui, deixa eu ver o mspc, core, usecase, gto, castmember, delete, com o nome de deletegerron, está errado o nome aqui, não vai né, e essa é a desvantagem de a gente ficar copiando e colando, e passou, e para desencargo de consciência, vou rodar

**[10:55]** todos os testes agora, encontro o Alt L, e passou todos, maravilha e vida correta, bora para a próxima.

---

← [TDD e usecase de atualizar o cast member](../m16-use-cases-cast-members/f338-m16-a09-tdd-e-usecase-de-atualizar-o-cast-member.md) · [Criar teste do model migration e factory](../m17-infra-de-cast-members/f338-m17-a01-criar-teste-do-model-migration-e-factory.md) →
