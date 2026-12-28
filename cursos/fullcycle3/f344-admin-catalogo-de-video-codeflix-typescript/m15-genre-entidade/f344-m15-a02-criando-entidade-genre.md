---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - Entidade"
aula: 2
titulo: "Criando entidade Genre"
duracao: "16:16"
status: transcrita
conteudo_id: 11887
video_id: "471d24be-78a4-4ccd-8663-ddfb03e408ca"
temas: []
---

# Criando entidade Genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - Entidade](f344-m15-genre-entidade.md)

← [Sobre o que veremos em Genre](../m15-genre-entidade/f344-m15-a01-sobre-o-que-veremos-em-genre.md) · [Testes de Genre validação e builder](../m15-genre-entidade/f344-m15-a03-testes-de-genre-validacao-e-builder.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuamos nossa saga aqui no nosso CodeFlix, nosso diminuindo catálogo. Agora, vamos começar criando o nosso agregado de gênero. Então, sem mais delongas, bora para o VS Code. Nós vamos abrir aqui uma partinha para o Genre. Inclusive, até poderia ter falado na última aula. Cuidado, às vezes a gente já teve outra versão aqui no Full Cycle 2, né? Genre vem do francês, é assim que se pronuncia mesmo. Não confundir com o Gender, que aí significa o gênero relativo a sexo. Então, o Genre é o gênero para o que a gente precisa dos conteúdos.

**[00:47]** Então, tem essa separação no inglês e não tem essa separação no português. Então, a gente vai ter aqui a pasta de Domain. E eu vou criar o Genre.Aggregate.Test. Então, vamos criar aqui a nossa classe do Genre, que vai estender de um Aggregate Root. Ou seja, ela é uma raiz do agregado, ela vai ter ali um repositório para a gente poder trabalhar. Então, nós vamos ter o Genre.ID, que vai ser um Genre.ID. A gente já viu isso aqui, né? Nós estamos criando o ID personalizado, tudo estendendo ali do UID. Então, aqui passa esse ID.

**[01:35]** Nós vamos ter também o nome, o IsActive, vamos lá, da categoria. A gente já cansou de ver isso aqui. E também a data de criação, que é importante para controlar, pelo menos quando o registro foi criado. E aqui vem, o que ele está apontando aqui? O 2JSON que eu não implementei ainda, né? Daqui a pouco a gente implementa. E aqui vem a questão de relação com a categoria. Eu tenho dois agregados se relacionando. E o Vernon, principalmente no Redbook, fala que quando a gente tem dois agregados, os agregados definem ali várias invarianças, eles devem ser independentes.

**[02:21]** Então, a relação entre esses dois agregados deve ser fraca, para que mudanças nas estruturas dos agregados não impactem um no outro, para a gente poder manter estabilidade. Então, a gente teria um cenário que, se categoria não fosse um agregado, a gente nem teria essa pastinha aqui e repositório para ela, ela poderia ser uma subentidade de gênero. Eu só estou estimulando aqui o raciocínio, né? Se for esse caso, a gente não manipularia as operações de categoria diretamente, o agregado, ele é raiz, ele protege tudo, tudo tem que passar por ele.

**[03:06]** A gente vai exercitando isso também durante o decorrer do curso, mas, por exemplo, se eu tivesse alguma coisa para poder fazê-la na categoria, change alguma coisa, ou alguma operação na categoria, tem que passar sempre pelo gênero. E aí vai exercitar a sua criatividade com orientação a objeto. Mas a gente não tem esse cenário aqui. Nós temos, então, somente a relação com os IDs. Se eu tivesse a relação de um para um com o agregado, seria apenas um ID. Mas aí eu poderia chegar logo aqui de cara e colocar uma coleção de strings, que não estaria errado, né? Mas a gente tem os IDs de categoria como um categório ID.

**[03:58]** Então, no mínimo, teria que ser isso aqui. Mas já pensando em lidar com uma coleção com um array comum, vamos pensar que a gente vai ter algumas brechas para bug aqui. A gente poderia ter IDs repetidos por alguma coisa que a gente está fazendo errado ali em repositório ou em casos de uso e outras questões que cercam essa coleção de modo geral. Então, a gente não tem que se prender necessariamente a um array do JavaScript. Nós temos outras estruturas para poder lidar com coleção de dados. A gente tem o set, tem o map, tem o wikset, wikmap, são todas as estruturas que também lidam com coleções.

**[04:47]** Eu gosto bastante de trabalhar com set e com map e trabalhar com o map vai ser interessante porque a gente vai ter sempre todos os nossos dados com uma chave. Então, a gente poderia criar um mapa e aí eu posso falar assim, tem lá o meu UUID que vai equivaler, claro que eu geraria isso aqui em uma linha anterior, mas eu teria o meu objeto de valor e aqui eu coloco o valor necessariamente dele, porque aí para poder remover, se eu fizer set várias vezes, ele não duplica. Então, é uma estrutura que a gente consegue controlar melhor. Então, a gente vai trabalhar com o mapa.

**[05:34]** Ficou de bola. Antes de criar o tool.json, vamos gerar aqui o construtor desse cara. Então, vou ter um typing. Acho que a gente estava colocando o tipo do construtor mais em cima. Então, genre constructor props vai ser igual. A gente pode pegar essas propriedades aqui e passar para cá. O gênero não vai ser obrigatório, não sou obrigado a passar, vou ter o nome. Aí aqui é o mesmo tipo do categories.id, o isActive, não precisa ser obrigatório, e a data de criação, porque a gente já vai criar ela ativa e a data se cria aqui dentro.

**[06:20]** Então, a gente vai ter aqui o construtor, eu passo as propriedades, e aí vai fazer a hidratação ali. Vamos ver se o Copilot me ajuda aqui. Então, eu não tenho que passar nada para o super aqui, mas ele precisa estar aqui, senão o TypeScript vai criar. Se eu receber o genre.id vai ser ele, senão eu gero um novo. Aqui, na verdade, eu posso até colocar aquele operador no call, esse que a gente está utilizando. Aí aqui, só faço a atribuição no relacionamento, não tem diferença nenhuma. Aqui eu faço no call da mesma maneira, e aqui eu faço no call da mesma maneira. Pronto. Então, eu tenho aqui o meu construtor. Vamos para aquele method, aquele factory method, para nos ajudar a criar também o gênero.

**[07:07]** Então, eu vou ter aqui o export type, genre, create command, e aí eu preciso só do mínimo aqui, a gente vai querer ter o nome, a categoria, e o executive. Não é obrigatório. As únicas duas propriedades obrigatórias são essas duas aqui, né? Então, vamos fazer aqui um static create, passando as propriedades, e aí eu retorno aqui o gênero, o call palette colocou isso aqui, mas a inferência de tipo não tem nem necessidade de fazer a passagem.

**[07:52]** Então, eu vou criar aqui o meu gênero com um new genre, vamos pronunciar sempre da forma correta, aí eu posso passar aqui todas as propriedades que eu recebi, e aqui, a gente pode, vamos considerar o seguinte, que na hora que eu estou criando por esse método, eu poderia passar apenas a coleção de categorias, porque aí eu posso transformar essa coleção recebida no meu mapa. Inclusive, o call palette até faz aqui como tem que ser, mas ele fez errado aqui, uma linha.

**[08:39]** Então, o map do JavaScript, ele aceita um array, eu posso passar aqui um array para ele. Então, eu estou pegando a minha coleção e transformando num array, na primeira posição tem o valor do id, e na segunda tem o valor do objeto de valor, e aí ele organiza lá no map dele. Aí, vamos pensar que ele está cheando, né? Está cheando porque a gente tem isso aqui, que ele está... Passei aqui corretamente a categoria id, ah, tá, porque eu também tenho que retornar, vamos retornar aqui o gênero, que é o que a gente precisa aqui.

**[09:38]** Eu também, depois eu vou querer fazer uma validação aqui, né? E ele está cheando por algum motivo. Eu não coloquei o id, o que ele está cheando? Está aqui comigo. Agora que eu vi que eu coloquei errado aqui, né? Porque o categories id é string, e aqui, talvez você tenha achado estranho, é só o valor do objeto de valor, né? Então, era por isso que estava acontecendo o erro, inclusive aqui também estava errado. Pronto. Então a gente tem a validação aqui que eu não vou fazer agora porque eu não tenho. Aí a gente vai ter o changeName, da mesma forma.

**[10:28]** Tem a validação aqui também, a gente sempre vai fazer a execução. Temos o activate e o deactivate. A gente também já viu isso lá na categoria apenas se muda a propriedade. Agora vamos pensar aqui nas operações que a gente precisa para poder lidar com a nossa relação. Eu poderia pensar logo de cara em duas operações para poder brincar aqui com as categorias. Eu quero adicionar um novo categoryId, isso é bem óbvio, né?

**[11:14]** Então, a gente vai fazer que na verdade nem precisa de validação, se eu já estou recebendo o objeto de valor, ele já está válido, eu não tenho que me preocupar com isso. Então a gente só pega o valor lá do uid, passa aqui como a key do map, que o map é um keyValue, e passa aqui o objeto, e para poder fazer o remove, tem o delete. Então olha como que é fácil. Se fosse com array, tem que ficar fazendo splice, ou fazendo o filter, mas na hora que a gente sempre vai fazer tanto criar um gênero, quanto atualizar ele com as categorias que o usuário mudou, na verdade a gente está fazendo uma operação de sincronização.

**[12:10]** Então vai ser mais essa aqui que a gente vai usar, essas duas de cima ficam por conveniência. Então aqui eu passo um id delas, e obviamente eu posso fazer aqui uma pequena, não seria uma validação, mas apenas uma verificação, porque se eu não tiver alguma coisa aqui em em categorias id, se eu não tiver alguma coisa eu posso fazer o return disso, e aí eu pego cada categoria que eu tiver, a mesma coisa que a gente fez aqui no create.

**[12:56]** Mesma coisa. Então passo ali um newMap, passando um map com as minhas informações. Pronto. Aqui é só pra não correr o risco de colocar um map vazio aqui. Aqui seria até interessante lançar se eu quisesse um erro, aqui sim poderia lançar uma exception personalizada, ou não pode ser vazia alguma coisa nesse sentido. Beleza. Então a gente resta aqui ainda fazer o toJSON, o toJSON vai retornar aqui as nossas informações, então o generalId vai ser generalId.id que a gente sempre está querendo fazer a purificação, colocar a informação mais pura possível.

**[14:02]** Aí eu tenho o name, aí no caso do categories ele está dando aqui essa sugestão, pode ser assim, um map, eu posso jogar ele para um array front, tem várias formas de fazer transformação, aí ele só pega os valores então eu tenho um array de valores após esse array front, e aí para cada objeto de valor a gente transforma apenas no id. E aí nós vamos pegar aqui o executive, que é o penúltimo, não sei porque ele fica colocando esse these aqui na hora querendo me trollar. E o created yet, tá vendo? Isso é bug do...

**[14:52]** Nossa, aqui eu tenha feito alguma coisa errada aqui, mas acho que não. Beleza, então eu purifiquei todas as informações ali, tornando o mais puro possível. Tem uma coisa que está faltando aqui, que vai ser o o entityId, o entityId eu vou deixar ele lá embaixo, então a gente tem um get entityId que vai ser o retorno do nosso generalId. Pronto. Então falta aqui a questão de validação, mas a validação a gente não vai ter nada de diferente porque esse objeto de valor já entra validado aqui, então eu vou confiar em quem está passando esse cara pra mim.

**[15:50]** Não quero colocar essa resposta, isso aqui seria validação de sintaxe, tá? Não quero ter essas preocupações, apesar que seria uma forma da gente trabalhar, a gente já falou sobre validação, poderia verificar se é instanceOf ou algo do tipo, mas a gente vai confiar no nosso domínio e também em toda a testagem que a gente tem. Então, pessoal, vamos continuar a nossa saga, é isso aí e até a próxima.

---

← [Sobre o que veremos em Genre](../m15-genre-entidade/f344-m15-a01-sobre-o-que-veremos-em-genre.md) · [Testes de Genre validação e builder](../m15-genre-entidade/f344-m15-a03-testes-de-genre-validacao-e-builder.md) →
