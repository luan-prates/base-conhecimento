---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Usecase de gêneros"
aula: 3
titulo: "TDD usecase de listagem de genre"
duracao: "17:39"
status: transcrita
conteudo_id: 7939
video_id: "ef31d3e4-ad1e-4303-93ab-58a12aaa0e34"
temas: []
---

# TDD usecase de listagem de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Usecase de gêneros](f338-m11-usecase-de-generos.md)

← [TDD usecase de listagem de gêneros com paginação](../m11-usecase-de-generos/f338-m11-a02-tdd-usecase-de-listagem-de-generos-com-paginacao.md) · [Criando interface de transactions de banco de dados](../m11-usecase-de-generos/f338-m11-a04-criando-interface-de-transactions-de-banco-de.md) →

## Transcrição

**[00:00]** Agora, o que a gente pode criar, continuando, fazendo as partes mais fáceis de Genre? É justamente a nossa listagem de único Genre. Então, vamos fazer isso agora. Vamos voltar para o nosso teste aqui. Eu já criei o nosso teste. Vamos entrar para o Jota. Abrindo o terminal aqui. Vou criar a nossa classe de teste. Certa a parte de cima aqui para pegar o último comando. Agora a gente tem o listGenre. No singular. Perfeito. Criou aqui para mim, dentro de testes. Unit, useCase, Genre, listGenre. No singular. Então, primeiro, o que a gente faz?

**[00:47]** Vou criar aqui o nosso useCase. FW. ListGenre, useCase. Daí, obviamente, porque esse cara não existe. A gente define aqui o namespace para ele. Use. A gente cola. useCase. Genre. Vamos criar essa classe. Vamos lá, entrar aqui dentro de source. useCase. Genre. O nome de listGenre, useCase. Vou copiar aqui só o namespace. O nome da classe.

**[01:34]** Para adiantar um pouco. Aqui já pode dar erro. A próxima coisa que eu vou fazer é injetar no construtor o repositor. Por isso eu posso criar um mock, como a gente fez aqui. O repositor. Bota aqui, crio um mock repositor. O que eu vou utilizar para o nosso repositor neste caso aqui em específico? O que a gente vai utilizar aqui? Vamos apertar aqui a nossa interface. Olha aí. Neste caso aqui, no nosso de listagem, de todas, a gente teve que criar o paginate.

**[02:22]** Agora, a gente vai ter que criar um que retorna um item específico. Que é justamente o findById. Que é um método que este useCase vai utilizar do nosso repositor. E o que ele vai retornar para a gente? Os dados. Neste caso aqui em específico, se a gente olhar lá no repositor, ele me retorna a entidade. Então eu preciso de qualquer entidade que vai me retornar com os dados dela. Então, para a gente funcionar um pouco mais completo, eu vou marcar aqui a nossa entidade. MockEntity, que é justamente o retorno que o nosso findById do repositor traz para a gente.

**[03:11]** Vamos criar um novo mock. Vamos apertar aqui a nossa entidade, que é o general. Vou apertar o frame 71, só vou renamer este cara aqui para SEntity General. Perfeito. Eu vou passar os dados. Vou passar o id, ou seja, qual que é o dado que a gente precisa aqui no nosso general. O name, id, essas informações. O name. Passo um teste. Um id, vou gerar um id aqui então para a gente.

**[03:59]** Um id. Bastante cuidado ao importar aqui a class de id, para gerar o id para a gente. O primeiro parâmetro é o nome, o segundo, que eu refero no construtor, é o id, e o segundo é o boolean. Se a gente quer estar ativo ou não, você pode abrir aqui para conferir. Categorias, que é opcional. Vou passar um rei vazio. E isso. Então aqui no retorno agora, a gente retorna o nosso mock da entidade, perfeito.

**[04:53]** Então mock de entidade, nosso metafind by id retorna, essa entidade a gente mockou. E agora a gente tem um repositor completinho. Agora, eu tenho que vir aqui no nosso list gem, e aqui no construtor, mandar ele receber o repositor. Já está mockado bonitinho. Deixa eu postar a cópia desse outro aqui, para jantar para a gente. Perfeito. Vamos voltar aqui. Vou falar que eu tenho que ter um metaexecute. Use case. Execute. Dá meio que eu não tenho um metaexecute ainda.

**[05:43]** Vamos criar um metaexecute. Parou o erro. Mas agora eu tenho que falar que vai receber um DTO. Então eu tenho que mockar um DTO aqui também, que é um DTO para a logistagem. Esse DTO aqui em específico, a gente pode fazer mais ou menos como a gente fez lá no nosso de categoria. Criar um DTO de entrada genérico. Aí eu posso aproveitar e ir em outros lugares. Já que um DTO bem simples, onde eu posso, por exemplo, ter um id que eu vou filtrar. Não posso ter um id, eu tenho um id, que eu tenho que fazer para filtrar. Então vamos mockar aqui o nosso DTO. mock input DTO. Um mockery. Eu já fiz um mockery close, antes que eu esqueça.

**[06:35]** Então aqui a gente vai mockar o nosso DTO, que ainda nem existe. Que vai ser o nosso list. Ou pode chamar de germ. Input DTO. De forma bem genérica, de forma que eu posso aproveitar ele depois. E aqui eu vou receber o id. Ou seja, o id da categoria que eu quero que lixe. Que é justamente a categoria que tem no banco. Que tem no banco. Então eu vou trabalhar com o banco aqui. Vamos importar aqui o nosso use case, o nosso DTO. Use case.

**[07:29]** Genre. DTO. Genre. E ele vai ficar aqui na raiz. Então vamos criar esse nosso DTO. Com esse mesmo namespace. Seguindo exatamente como o nosso teste manda aqui. Vai ficar dentro de... Vou colocar aqui para ficar mais fácil. Source, core, use case, DTO. Genre. E aqui na raiz de genre, eu involvo ele. Vai ficar igual o nosso de categoria aqui. Que é esse de input. A gente tem apenas o id. Vou copiar daqui. Perfeito.

**[08:17]** Tem apenas o id. Se eu quisesse ter criado aqui um subdiretor chamado lixe, por exemplo, aí eu poderia... Vou jogar dentro do próprio lixe aquela estagem. Estagem single. Eu deixaria esse id como obrigatório. De certa forma, obrigatório. Perfeito. Então eu já determinei que eu preciso receber um DTO no metasql. Então eu volto aqui no nosso use case. Vamos receber o nosso DTO. O nosso... Genre, input e DTO. Importa ali. Próximo passo agora. Eu tenho que retornar um DTO de saída.

**[09:03]** Portanto, que esse cara aqui vai me retornar um DTO de saída. DTO de listagem de saída. Então aqui, a gente faz o nosso primeiro assertão. Vou verificar se ele está me retornando. Algo cujo a instância seja de um DTO de saída. Output DTO. Importa esse cara. Special class aqui.

**[09:53]** Esse é um DTO. Bem aqui na área também. Obviamente podia jogá-lo aqui dentro. Não tem problema. Aqui para adiantar. Namespace já está certinho. O nome da classe é Output. E o que que a gente vai retornar para o nosso Genre? Então vou retornar o ID. Esse parâmetro é obrigatório. Vou retornar o Name. E output. Vou retornar o Name. Também é obrigatório. Vou retornar o IsActive. Um boolean.

**[10:41]** IsActive. Ok. O que mais? Esse cara aqui não vai ser obrigatório não. Esse é o valor de FoodTrue. E eu posso retornar também o CreateApp. O valor de Food é Null. Esse parâmetro não é obrigatório. Vamos falar que é String ou Null. Ou vazio. Não precisa passar o Null. Ok. Vamos dar aqui o nosso DTO de saída da listagem no nosso Single Genre. Nosso teste está ok. Se for rodar aqui, obviamente não vai passar. Porque ele não está me retornando o nosso Use Case, não retorna ainda esse DTO.

**[11:29]** Não passou. Pode ver. Você pode ler aqui para ter certeza. Então a gente vem agora no nosso Use Case. Vou deixar esse DTO aqui para ter mais uma coisa aberta. O nosso Use Case de listagem. E agora ele tem que retornar para mim um Output. Vamos importar ele aqui. Importou. Primeira coisa, eu pego a nossa categoria lá do nosso, ou seja, nossa entidade, que vai vir do repositório. Ou Generals, que é sempre uma categoria. A gente põe no repositório.

**[12:17]** O repositório tem um method find by id. Então a gente pode fazer o special depois, para verificar se realmente está chamando esse cara daqui. Para garantir que o method execute no nosso List General Use Case está chamando este method. A gente sabe que está. E aqui eu preciso passar o id. Aqui a gente tem o id. Posso até especificar o nome do parâmetro id. O Input, se ele esperar lá, qual é o nome do parâmetro. General id. Perfeito. E agora a gente simplesmente retorna meu General Output. Com os dados deste General aqui.

**[13:05]** Lembrando que se não encontrar, eles estão no exception lá. Nossa Input já tem que estar no exception. Retorno id. Vamos retornar o nome. O id está ativado. Boa. Vamos também criar um app. E é isso. Volto aqui. Roda o teste de novo.

**[13:51]** Não está passando. Vamos ver por que. Aqui o nosso Geno espera. Legal. Ele está esperando um tipo agora muito... Neste caso a gente foi mais rígido. Porque a gente falou que a nossa entidade Geno vai receber, não string, mas vai receber um tipo id. Então a gente mudou um pouco. Ficou mais rígido aqui. O que acontece? Aqui, neste cara, o nosso Geno, ou seja, na nossa entidade, eu não posso simplesmente passar um o id, é string, eu tenho que passar um meu ou id, que é um objeto de valor. Este cara daqui.

**[14:37]** LObject ou id. E aqui sim eu passo o id. Agora sim. Veja que importa para 1700. Renomeou porque a gente está pegando outro id. Volto aqui. Volto o teste novo. Ainda tem um erro. Vamos ver por que. Aqui porque a gente está utilizando o método id, mas nós não definimos ele. E a gente também está utilizando o createApp. Vamos olhar aqui. Certo. Aqui a gente está utilizando o método id. E aqui eu estou utilizando o createApp. Se eu fizesse assim, id, já daria certo. Ou preciso mocar este método aqui também, ou seja, o método como a gente vai usar na categoria.

**[15:23]** Ou se eu pegar o id desta forma aqui, faço o cache nele também. Dá na mesma. O mesmo aqui vale para o nosso createApp. Posso pegar o próprio createApp, sem ser o método, e aqui eu faço o cache. Volto aqui. Agora já tem outro erro. Porque ele não conseguiu converter o nosso date ali, porque eu estou aqui. Escreve em retorno um dateTime. Ele não conseguiu simplesmente ver o cache desta forma. Para o createApp, o que é mais fácil a gente fazer? Eu posso pegar este createApp que é um tipo de dateTime converter para stream, não tem problema. Sem fazer o cache desta forma que não vai dar certo.

**[16:09]** Ou eu posso mocar o método aqui. Na nossa entidade. Então, aqui eu vou mocar o nosso método. createApp que é o que eu estou utilizando lá. E eu vou retornar aqui uma data com string mesmo. Ano, mês, dia, hora, minuto, segundo. Volto de novo. Ainda está dando um erro aqui, vamos ver porquê. interfaceName por instância. Deixa eu ver se a importância está ali.

**[16:55]** Vou voltar aqui para ver de novo. Aqui está justamente o nosso assertInstanceOf. Vou ver aqui. 257, uma escada. Olha, Output de 2. Vamos ver aqui. Não tem importância de novo. Agora sim. Está dando um nome errado aqui. Ctrl Alt R e passou. Finalmente.

---

← [TDD usecase de listagem de gêneros com paginação](../m11-usecase-de-generos/f338-m11-a02-tdd-usecase-de-listagem-de-generos-com-paginacao.md) · [Criando interface de transactions de banco de dados](../m11-usecase-de-generos/f338-m11-a04-criando-interface-de-transactions-de-banco-de.md) →
