---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Repositório"
aula: 5
titulo: "Testando abstração do repositório em memória"
duracao: "12:16"
status: transcrita
conteudo_id: 11502
video_id: "50bc5814-357f-4b50-a99f-c227c5961e9b"
temas: []
---

# Testando abstração do repositório em memória

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Repositório](f344-m05-categoria-repositorio.md)

← [Criando erro personalizado para quando a entidade não existir](../m05-categoria-repositorio/f344-m05-a04-criando-erro-personalizado-para-quando-a-entidade.md) · [Criando repositório em memória de Categoria](../m05-categoria-repositorio/f344-m05-a06-criando-repositorio-em-memoria-de-categoria.md) →

## Transcrição

**[00:00]** Salve, nerds. Beleza? Continuando essa saga aqui no nosso CodeCircle, assistindo o catálogo, na última aula nós definimos ali um erro personalizado para o nosso repositório abstrato, mas a gente já tem esse repositório abstrato e sempre a gente vai testando o que a gente vai fazendo aqui, fazendo o possível para trabalhar com testes para garantir que esteja funcionando. Então, mais uma vez, a gente tem aqui um desafio, porque o repositório de memória abstrato é uma classe abstrata e a gente não consegue instanciá-lo. Então, mais uma vez, vai entrar aquela situação de criar um stub. Então, vamos aqui para o nosso código. Eu vou acabar criando nenhuma pasta aqui diferenciada para teste, se depois a gente tiver mais coisas aqui, a gente move. Então, eu vou ter o meu inMemory.repository.spec.ts.

**[00:52]** A gente faz lá o nosso describe. Vamos ter os testes em memória. Vou colocar aqui unit testes, apenas para poder fazer uma marcação. Beleza. Então, a primeira questão aqui é justamente a gente pensar, mais uma vez, em um stub para ser uma classe aqui que vai habilitar para a gente a possibilidade de testar e poderia adicionar, inclusive, vários comportamentos. Então, eu vou ter que fazer aqui um stub, que é deixar bem claro isso, inMemory.repository, que vai estender do nosso inMemory. Será que eu não exportei ele? Eu acho que o Vasco está querendo me trollar, né?

**[01:40]** Agora que eu copiei o nome, eu não sei o que eu estava escrevendo errado. Essa classe vai exigir que a gente tenha qual é o tipo da entidade e qual é o ID dela. Então, mais uma vez, a gente vai ter que criar um stub. A gente já não tem um stub por aqui. A gente pode pesquisar um stub, ou a gente não fez nenhum stub ainda. Então, vamos criar um aqui. Então, eu vou ter um stub entity que estende de entidade, que eu não preciso me preocupar muito em ficar colocando comportamentos e coisas do tipo. Eu só quero definir aqui um entity ID, que nem precisa ser esse método, eu já definho direto.

**[02:29]** O entity ID, que está sendo usado lá dentro do repositório de memória. Eu coloco que ele é do tipo UID. A gente pode colocar, sei lá, um name, é uma string e um price, é um número. Aí, deixo o twoJSON. Retornando aqui os dois valores, aqui a gente tem esse twoString. Na verdade, não precisa de twoString, eu posso só passar o ID mesmo para poder fazer a conversão. Então, a gente sabe que a entidade vai ser stub entity e que o ID é um UID. Beleza. O que ele vai exigir? O que a minha classe abstrata, baseado lá no meu contrato da minha interface, vai exigir? Ele vai exigir que eu tenha aquele getEntity, que a gente vai ter justamente o stub.

**[03:21]** Às vezes, isso aqui pode ficar muito grande, aí você pode separar no arquivo. Isso aí também é outra opção. Dentro da pasta, às vezes, de teste ali, não precisa ter somente os testes. Então, uma vez que eu tenho isso aqui, como eu quero criar os testes ali e com o nosso storage resetado, que vai ser aquele item aqui, esse item, então, nós podemos criar um let, um repository, eu vou colocar só como repo, ele vai ser do tipo ali de cima, e aí eu utilizo o beforeEach, porque o beforeEach, executando antes de cada teste, a gente simplesmente faz um repo igual a newRepository.

**[04:12]** Pronto. Então, agora, sempre em todo o teste, ele vai resetar, porque o nosso item lá vai ser vazio. Então, a gente pode começar aqui a brincadeirar. Eu estou usando aqui o Itch, às vezes eu uso o Itch, tem algumas pessoas que não têm experiência com teste, tanto faz usar o Itch quanto o teste. Vamos colocar aqui, test should insert a newEntity. Então, a gente pode colocar aqui um async, porque a operação lá vai envolver promessa, e aqui vai ser simples, eu simplesmente gero uma instância da minha entidade, até o compile está dando uma sugestão aqui no meu construtor, apesar que o construtor eu não defini.

**[05:01]** A gente tem que definir o construtor aqui. Vamos colocar, pelo menos, um type stubEntity. Constructor props, a gente recebe aqui Entity, que não vai ser obrigatório, como a gente está fazendo lá com a categoria. O name e o price. A gente pode colocar que os dois são obrigatórios. Ele entendeu aqui que eu estou querendo trabalhar com eles obrigatórios, então tem as propriedades do tipo ali de cima. E aí, a gente faz aqui o super, inicia o EntityId, para ele não existir o objeto de valor ali com o newEntry em ação, e a gente coloca aqui o price.

**[05:55]** Beleza. Então, aqui embaixo agora, a gente pode fazer exatamente isso aqui, e aí eu faço o meu insert. O insert aqui não precisaria de promessa, mas como a gente tem que respeitar o contrato, ele vai fazer o insert, porque a gente pode verificar se agora o meu item que está lá dentro, aqui não tem segredo, eu verifico o item direto, e eu posso até checar se o item na posição zero é Entity. Pronto, o meu teste aqui está feito. Inclusive, ele está com o OctaJS, rodou. Vamos rodar aqui com... o terminal para poder garantir. Vamos rodar apenas os testes que... Vou rodar todos, a gente tem pouquíssimos ainda.

**[06:50]** Ele está pegando ali somente o que mudou, agora eu pedi para ele rodar tudo. Tá, então, pronto. A gente já tem aqui o nosso teste. Então, se eu quiser fazer aqui um teste para poder consultar, ou para poder inserir vários, eu tenho um teste de inserir vários também. A gente pode criar aqui várias entidades. Aí eu faço o book insert, que é passando um array que eu já tenho aqui em cima, o compiler já pegou a sacada que eu fiz aqui. Então, eu tenho os outros métodos aqui, pessoal, que eu vou deixar para que vocês possam olhar com mais calma, mas a gente vai ver eles aqui no restante da aula.

**[07:36]** Vamos mudar esse arquivo aqui, vamos mudar esse arquivo aqui, vamos mudar esse aqui para entity, aonde está repositório ponto, vou colocar apenas repo, e esse not found aqui, depois a gente vai trabalhar com esse conceito de agregado, aqui vai ser entity, aqui vai ser entity também, está faltando poucos aqui, o que ele está dando erro?

**[08:32]** Porque eu não importei o not found aqui. Pronto, acabou os erros, vamos ver se passou tudo, só salvar aqui para ele poder rodar. Então, se eu quiser, vamos pegar aqui depois do book insert, se eu quiser consultar todas, então, posso inserir vários ali, inclusive, às vezes, eu posso até jogar direto dentro do item, como a gente tem o array, eu faço um find all, verifico aqui se o entity retornado é igual ao meu array esperado aqui, deixa eu colocar isso aqui como entity, deixa eu ver se eu tenho mais aggregate aqui, não tenho mais. Aí, o caso do update, se a minha entidade não existir, e eu estiver passando, eu não existir lá no meu storage, e eu estiver passando ela para o updater, vai ter que retornar aquele not found.

**[09:35]** Então, aqui, como envolve uma promessa, eu posso passar a promessa para o expect, e aí, eu uso o resolve ou o reject, o reject quando eu quero lidar diretamente com a promessa, nesse caso aqui, eu quero lidar diretamente com o erro da promessa, e aí, eu utilizo o true throw, porque o erro da promessa vai ter que lançar exatamente esse erro, não esqueça de colocar aqui o await, porque a gente tem que esperar essa acertação terminar para ele poder executar, senão, ele executa essa acertação depois que terminou o teste, inclusive, vou até verificar aqui, no caso da exclusão também, que provavelmente ele não incluiu, tome muito cuidado com isso, aqui também a gente tem que fazer um await, está tudo certo, então, essa aqui é a forma de verificar se deu erro, aí, para poder fazer a atualização, eu gero uma entidade, insiro, e aí, eu quero fazer o update, eu poderia fazer o update, inclusive, na mesma entidade aqui, eu até fiz a geração de uma nova, mas a gente vai ver que ela vai ser substituída, porque na operação de atualizar, a gente justamente está encontrando a posição, está vendo como que o equals é legal?

**[10:57]** A gente está passando aqui, deu certo, eu estou verificando os dois IDs como objeto de valores, aqui o igual não seria possível, porque as instâncias vão ser diferentes, então, isso aqui quebra um galho danado, inclusive, a gente pode até fazer isso aqui com o entity também, duas entidades são iguais, quando elas têm os IDs iguais. Também, quando a gente tem aqui, o que é que ele tem? O erro aqui de cima é do update, aqui é da exclusão, inclusive, ele está passando aqui, na verdade, eu nem precisaria ter esses dois exemplos, ele criou um não passando nada com o UID, outro passando o valor, e aí, nós temos aqui o erro, e aí, por fim, a exclusão, a gente insere, aí depois faz a exclusão, aí ele insere e faz a exclusão de novo, não precisa, esse aqui eu vou retirar, pronto.

**[11:52]** Então, temos aqui o nosso teste, e agora, como a gente vai estender isso aqui para todas as nossas entidades, já está garantido que funcione. Então, estou mostrando isso aqui para vocês, qual é a dinâmica dos testes, sempre a gente é aquele AAA, eu delimitei aqui os dados de entrada, fiz o act ação, e sempre a acessão. Então, pessoal, vamos seguir na nossa saga, é isso aí, e até a próxima.

---

← [Criando erro personalizado para quando a entidade não existir](../m05-categoria-repositorio/f344-m05-a04-criando-erro-personalizado-para-quando-a-entidade.md) · [Criando repositório em memória de Categoria](../m05-categoria-repositorio/f344-m05-a06-criando-repositorio-em-memoria-de-categoria.md) →
