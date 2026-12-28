---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 6
titulo: "Implementar DTO entrada e saída de cadastro"
duracao: "11:58"
status: transcrita
conteudo_id: 7538
video_id: "a1bded41-fdf3-477a-a821-1150392afb0d"
temas: []
---

# Implementar DTO entrada e saída de cadastro

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [O que são DTO](../m04-camada-de-aplicacao-categorias/f338-m04-a05-o-que-sao-dto.md) · [Corrigir e finalizar testes do usecase de criação de categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a07-corrigir-e-finalizar-testes-do-usecase-de-criacao.md) →

## Transcrição

**[00:00]** Então agora vamos na prática criar o nosso primeiro DTO, que é justamente o nosso DTO de entrada. A gente vai receber isso do controller, que depois vai ser do lado do leque e vai retornar isso pra gente. E a gente vai retornar um DTO de saída, ou seja, depois que cadastrar uma categoria a gente retorna em saída. Vamos ver na prática como é mais fácil, bora lá. Então, vamos aqui dentro do nosso use case. Vamos aqui no nosso categoria use case, categoria create, categoria use case, legal. Veja que a gente não tem nenhum dado de entrada. Obviamente aqui eu podia receber um string com o name, um string com a description e etc, mas não é o jeito certo. O jeito certo é justamente utilizar o pattern DTO.

**[00:46]** Então vamos criar aqui o nosso DTO pra receber esses dados e onde eu posso armazenar esse DTO. Não tem um lugar certo, a importância é que você entenda e respeita o lugar, ou seja, respeita a utilização do recurso. Eu poderia, como eu disse, eu poderia chamar esse diretor aqui de application, dentro de application versus use case, aí eu poderia deixar o DTO no mesmo nível de use case. Eu posso deixar meu DTO, como a gente vai ter vários DTOs de categoria aqui, posso deixar dentro de categoria. Criar um subdiretor aqui que é DTO e joga todos os DTOs de categoria aqui. Aí você serve do jeito que quiser. Eu vou criar aqui o mesmo nível de use case, um diretor chamado DTO. Aí como a gente vai ter vários DTOs, ou seja, DTO de categoria, DTO de...

**[01:33]** depois de cache member, de vídeo, de genre, então eu vou criar um novo diretor bem difícil, DTO, chamado categoria. E aqui dentro eu vou criar meu primeiro DTO, que é meu DTO de entrada. Entrada de que? Então eu vou chamar ele aqui de, por exemplo, categória, trait, e eu sempre vou deixar fixo o DTO. Lembrando, se você quiser deixar o DTO de categoria dentro aqui de categoria, não tem problema nenhum. Não está errado, de forma alguma. Certo? E quando a gente vai criar uma categoria, o que eu preciso passar de dados para cá?

**[02:39]** Eu preciso do ID? Não preciso. Eu preciso do nome? Preciso. Preciso da description? Posso passar ou posso não passar? O executive posso passar? Até posso, mas ele já tem um valor de full. Então a gente vai fazer exatamente isso agora. Então public. Então o name precisa passar. Eu vou declarar isso no construtor. Poderia declarar isso no construtor. É mais fácil da gente passar essas feras. Vou declarar o nosso name.

**[03:30]** Dessa forma aqui, sempre que criar um novo objeto no nosso DTO de criação de categoria, precisa passar o nome. Vou criar a nossa description. A description também é do tipo string. Mas veja que dá um valor pré-definido. Ou seja, não é obrigado a transformar ele. E nós teremos também o nosso executive. Vai ser do tipo booleano. E o valor de full? Perfeito. Não precisa ter mais nada. E está criado o nosso DTO. Então aqui no nosso execute, a gente vai receber o nosso DTO. Comparando.

**[04:18]** A categoria. Confira se importou com certinho. Veja que importou. Eu vou deixar assim, porque como a gente vai importar vários DTOs, aí fica mais organizado a importação do namespace. Legal? Como você quer de entrada, eu vou chamar de input. E a gente tem que criar um DTO de saída. Ou seja, o que eu vou retornar? Posso até duplicar esse cara aqui, no ctrl-shift-s. Vou salvá-lo com o nome de... Vai ser a categoria create. Segue agora a categoria create. Output.

**[05:04]** Aqui ela podia ter deixado com o nome de input, para saber que é de entrada. Hoje eu vou deixar com esse nome, para ficar certinho, para a gente não ter confusão. Se eu for dar um erro no meu arquivo, vai ser com input. E aqui eu tenho que injetar o nome correto. Ctrl-D. Por aqui está dando erro. Daqui a pouco eu vejo isso. Vou chamar aqui o nosso output. O de saída. Perfeito.

**[05:54]** Vou importar aqui de novo. Input. Deixa eu ver se o nome do arquivo deve estar errado. Input. Os dois ficam com o nome de... Output. Tem que ser o mesmo nome do arquivo. Então temos o de entrada. Output. Perfeito. E agora temos o de saída. O Output. E nesse caso a gente vai retornar. Retornar o nome. Vou retornar a description. E vou retornar o executive. Basicamente os mesmos dados.

**[06:40]** Por exemplo, lá no meu domínio, no meu infra, ele tem ali o createHash, updateHash, que ele pode retornar. Se eu tivesse modelado esse no meu entity, eu poderia retornar aqui também. Ou poderia simplesmente retornar. Vou retornar agora. Esse pescador com nosso método executive vai retornar justamente nosso categor createOutput. Perfeito. Importou bem certinho. Importou nosso output. E esse agora, nossa categoria, ou seja, nosso repositório, ele sempre lembra que a implementação aqui, ele garante sempre retornar a categoria. Perfeito? Então, passo. Vamos retornar a categoria, ou seja, a categoria que acabou de ser inserida. Chamar de newCategory, categória.

**[07:32]** Aqui a gente já tem a categoria que é para inserir os dados. Já vou atualizar ela. E eu tenho a categoria que acabou de ser inserida. Posso falar até categoria inserted. Ou nem preciso utilizar este dado retornado, já que ele vai inserir justamente esta categoria aqui. Aí tanto faz. Chamar ele aqui de new. Só vou pegar este dado que ele realmente vem do banco lá. Agora a gente retorna aqui. Eu posso retornar um tipo categoria createOutput. Primeiro, o que a gente tem que passar? O name. O name eu posso pegar daqui. Agora eu vou retornar também o id, né? A categoria que acabou de ser inserida.

**[08:18]** Importante. Vou tratar o id como string mesmo. Então precisa sempre retornar o id e o name. Perfeito. Vamos retornar aqui o id. Pega o nosso newCategory. E lá ele tem o método id, que retorna justamente o string do id. Perfeito. Vamos retornar a description. Se for um valor novo. Ou seja, um valor string vazio. E vamos retornar também o isActive. Aqui, por exemplo, eu posso já retornar a minha saída desta forma aqui.

**[09:08]** Já teria o padrão que o preserver do Largo depois vai precisar para retornar. Ou eu poderia retornar do jeito que estou retornando aqui mesmo e no próprio preserver do Largo lá, por exemplo, quando a gente trabalha com a ideia de criar um resource, aí eu converteria para o padrão que eu quero. Aí fica o seu critério, mas eu vou deixar assim para ficar diferente. Aqui a gente tem o isActive. isActive recebe isActive. Perfeito. Aqui eu tenho os dados que eu vou inserir no banco. Vai ser justamente o meu input. Vou receber o name, o nosso description e o isActive.

**[10:00]** O IDEO não precisa, porque automaticamente este cara daqui, quando a gente cria um novo objeto da nossa entidade, ou seja, faz um nível da nossa Entity, automaticamente ela já devolve para a gente este ID e está perfeito. Então veja que a nossa implementação está exatamente como tem que ser. Vou usar um controle aqui para ficar mais fácil a gente ver. Então veja, a gente recebe um DTO de entrada e com este DTO eu crio a nossa com este DTO eu crio a nossa entidade e já vai automaticamente criar o nosso ID, que vai ser inserido no banco. Vou inserir no banco. Ou seja, nessa entidade que ele já tem esse ID. Aí eu estou passando o name, que eu recebi lá do meu controller. Estou passando o meu description e o meu isActive, que eu também recebi lá do meu controller.

**[10:48]** Perfeito. Insiro os dados no banco de dados e retorno os dados inseridos. Isso aqui parece que a partir do momento que eu inserir os dados no banco de dados, a gente vai ter isso depois na parte de vídeo. Vou fazer outra operação, que poderia ser algo simples aqui, um enviar um e-mail. Como que a gente faz isso? Eu poderia jogar aqui no Twerket e se deu certo, no geral não é Cepheon, aí a gente dispara um evento a partir daqui. Ou seja, a partir daqui que você faz as demais ações. Lá no nosso módulo de vídeo, que vai vir depois isso vai ser bem interessante, porque a gente vai disparar um evento. Esse evento por sua vez vai disparar um producer que vai produzir o nosso evento para mandar para o nosso micro-serviço de encoder de vídeo. Então vai ser bem legal esse exemplo. E esse exemplo que a gente fizer lá, você vai poder estender para vários outros.

**[11:34]** Mas perceba essa dinâmica. Então a gente tem sempre um DTO de entrada, insiro os dados no banco, ou seja, não estou inserindo diretamente no banco, estou mandando minha camada de inferência através de uma interface, que é o que a gente injetou aqui e depois que deu certo aqui eu estou simplesmente retornando o nosso DTO de saída. Perfeito. Então nosso use case, nosso primeiro use case está finalizado.

---

← [O que são DTO](../m04-camada-de-aplicacao-categorias/f338-m04-a05-o-que-sao-dto.md) · [Corrigir e finalizar testes do usecase de criação de categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a07-corrigir-e-finalizar-testes-do-usecase-de-criacao.md) →
