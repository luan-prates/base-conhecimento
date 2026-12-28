---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Genre"
aula: 2
titulo: "Criando a entidade de genre"
duracao: "10:26"
status: transcrita
conteudo_id: 11418
video_id: "08c17be1-9351-4c4a-a1fc-73cb3b504a6b"
temas: []
---

# Criando a entidade de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Genre](f339-m15-genre.md)

← [Boas-vindas ao módulo](../m15-genre/f339-m15-a01-boas-vindas-ao-modulo.md) · [Criando os testes da entidade de genre](../m15-genre/f339-m15-a03-criando-os-testes-da-entidade-de-genre.md) →

## Transcrição

**[00:00]** Então vamos agora na prática trabalhar no nosso capítulo de Genera. Então é bem fácil fazer isso agora, porque a gente já tem toda a nossa dinâmica já pré-encaminhada. Então, muda poucas coisas relacionadas a parte da entidade, que é o que a gente vai começar trabalhando. Então vamos começar primeiramente pelo nosso teste para forçar justamente questões de TDD. Então a gente tem aqui nossos testes, temos nossos testes aqui Unit, o nosso Core, Category e a gente vai seguir essa mesma estrutura aqui para criar esse nosso teste do domínio das entidades. Então eu posso duplicar esse cara aqui para reutilizar ele, acho que faz bastante sentido para facilitar aqui para a gente. Só que esse cara ele vai estar na parte que é dentro de Core, agora vai ser Genre, então é um folder.

**[00:55]** Então Genre, dentro de Genre nós temos Domain, dentro de Domain nós temos nossas Entities, nossas entidades. Beleza, então criamos aqui esse folder, o folder ficou todo zoado aqui, enfim, deixa eu criar esse arquivo que aí fica mais fácil. Tá certo, eu que estou zoando. Então beleza, vou dar um CTRL SHIFT S, vou salvar esse cara aqui dentro de Genre, com o nome de Genre Unit Test. Isso porque eu poderia ter criado esse arquivo também pelo Arth. Ficou certo, parece que tá certinho, perfeito. E vamos trabalhar esse carinha. Então primeira coisa, a gente importa aqui a nossa entidade Genre, que não existe ainda. Aqui a gente vai criar por default um novo Genre. Daqui a pouco a gente vê quais são as propriedades que um Genre precisa ter, provavelmente porque essa classe não existe, tem esse erro mesmo, e tem uma série de outros erros aqui que a gente vai trabalhar neles aos poucos. A gente presta primeiramente o nosso consultor, depois verifica a nossa criação do ID, todos os testes tem aqui de validação, a gente pode aproveitar. Beleza, então já tem um teste aqui, se rodar, obviamente esse cara vai ter que falhar mesmo, não espero. Vamos rodar os testes aqui. Falhou, perfeito. E vamos então criar

**[02:37]** nossa classe Genre. Onde vai ficar ela? Exatamente nesse mesmo namespace aqui, porém ele é uma particularidade, então ele fica no core da nossa aplicação. Aqui dentro de Entities nós temos o nosso Genre. Beleza? Ele é bem semelhante ao de categoria, porém tem suas particularidades. Obviamente eu já poderia trazer esse código pronto aqui, talvez se você achar bem repetitivo isso, que de fato vai ser, bem passo a passo, você pode simplesmente pular no vídeo e depois ir no GitHub e copiar o código, porque essa dinâmica aqui a gente já viu. Enfim, eu vou fazer isso justamente para ter um passo a passo, porque tem muita gente que realmente gosta desse passo a passo, sem que seja repetido as vezes.

**[03:27]** Enfim, vamos definir o namespace desse cara. PHP, o namespace é Core, no caso agora Genre, Domain, Entities. Aqui eu fiquei até errado no namespace, bom que a gente já corrige, porque eu esqueci de colocar o Domain. Então dentro de Genre a gente tem um folder chamado Domain, e dentro de Domain que vem as nossas entidades. Perfeito, agora sim. A nossa entidade está feita, importando aqui errado ainda, vou dar um CTRL H para fazer um replace.

**[04:21]** Vou separar aqui, diferenciar maiúsculas com minúsculas, então onde tiver categoria em maiúsculas eu vou colocar Genre. Fazer um replace, onde tiver categoria em minúsculas eu vou colocar Genre, e onde tiver categoria eu vou colocar Genres. Perfeito, o nosso teste foi refatorado. Veja que eu já paro de dar aquele erro aqui, tem outros erros, obviamente a gente vai trabalhar neles ainda. Veja relacionado as nossas propriedades, que ainda não tem, enfim. Então vamos começar essa brincadeira aqui. A gente tem uma trait, vou relembrar aqui o nome da trait.

**[05:08]** Aquela aqui como referência, a gente tem essa trait chamada Methods, Magic Traits, está lá no nosso Seedworks. Beleza, vou só te fazer chamar daqui algumas coisas, já para acessar as propriedades. Vai dar erros agora do teste em si, porque essas propriedades não existem, a gente tem que trabalhar nisso agora. Lembrando também que Genre tem as suas propriedades em particular. Beleza, se a gente rodar aqui ainda vai dar erros, obviamente por conta das propriedades, porque muda. Vou até copiar esse construtor aqui por enquanto. Copio o construtor.

**[05:55]** Importar o nosso ID, que é o nosso objeto de valor. Importar aqui o direito de Time. Já vou importar esse Validate. Importar aqui o nosso Tome e Validation. Legal. Beleza. Então o que o Genre tem? A gente tem o nome, tem o ID, não tem Description, temos o Executive. Como tem esse Executive? Vou deixar todo o nome diferente, vou deixar ele com Activate. E vou deixar ele com Deactivate.

**[06:46]** Então, o que a gente tem aqui? A gente tem o nome, o direito de Time, o direito de Time, o direito de Time, o direito de Time, o direito de Time, o direito de Time, o direito de Time. Desativar ele. Um ativa, o outro desativa ou desabilita. Beleza. E o que mais que no Genre tem? No Genre ele vai ter os IDs das categorias. Então, eu vou receber aqui também. Já declaro essa propriedade aqui, do tipo Array. Então nós temos um Array com as categorias. Posso deixar que as categorias ID, deixar bem claro. Esse é um Array vazio, para não ser obrigatório informar esse valor.

**[07:34]** Porque as vezes no Genre a gente cadastrou ele, mas não cadastrou com as categorias. Eventualmente pode não ter. Aí eu preciso ter um método também. Pra ativar, pra desativar, foi o que a gente fez. O de Update. Vou pegar daqui. A gente tem o nosso Update. Receber apenas o nome. Não tem Description. E apenas isso. Aí valida de novo. Aí que eu não preciso validar a Description. Nossa entidade está bem fácil de fazer agora. O que mais que tem? A gente agora tem que ter um método para colocar os IDs das categorias. E um outro para remover. Eu vou ter um método que é chamado...

**[08:22]** Set. Posso falar que ele é Void. Para deixar bem claro o que acontece. Eu vou receber uma String com a ID. ID da categoria. E eu vou fazer um Array Push. Vou adicionar no nosso Array de categorias. Essa nova categoria que eu recebi no parâmetro. Beleza? E eu vou ter um método. O que a ideia é remover uma categoria. Vamos chamar de RemoveCategory. Eu recebo a ID da categoria que eu quero remover. A primeira coisa que eu vou fazer é fazer um Array Search.

**[09:13]** Posso até ter um Array Search. Aí eu passo ao contrário. Eu passo a ID da categoria. O que eu quero encontrar no Array. Beleza? Aqui ele me devolve o índice do Array. Uma vez que eu tenho o índice do Array. Basta simplesmente fazer um Set. É uma das formas de remover. Tem várias formas. Remover o índice do Array. Eu pego as nossas categorias. No índice que eu encontrei aqui. Faz um Set para mim. Isso é nada mais. Depois a gente pode fazer um teste. Que realmente está removendo. Acho que a nossa entidade está pronta. Dando uma conferida aqui na colinha. É nesse Update que.

**[10:00]** Quando eu tornar uma categoria eu poderia chamar o Validate. Caso eu estivesse validando também os IDs. Poderia. Sem problemas com isso aqui. Supervalid. Beleza. Então a nossa entidade de genre está pronta. Agora o que a gente tem que fazer é trabalhar nos Sets. A gente já tem o nosso teste bem encaminhado aqui. A gente tem que trabalhar nesse carinha. Isso aí a gente faz na próxima aula. Parece que não fica tão longo. Então é isso aí. E própria prática.

---

← [Boas-vindas ao módulo](../m15-genre/f339-m15-a01-boas-vindas-ao-modulo.md) · [Criando os testes da entidade de genre](../m15-genre/f339-m15-a03-criando-os-testes-da-entidade-de-genre.md) →
