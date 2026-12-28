---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Orquestração de eventos na camada de aplicação"
aula: 1
titulo: "Adicionando agregados no unit of work"
duracao: "12:12"
status: transcrita
conteudo_id: 12152
video_id: "5d261b88-889b-4386-98cf-ac169628915d"
temas: []
---

# Adicionando agregados no unit of work

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Orquestração de eventos na camada de aplicação](f344-m23-orquestracao-de-eventos-na-camada-de.md)

← [Criando caso de uso para terminar processamento dos videos](../m22-video-casos-de-uso/f344-m22-a12-criando-caso-de-uso-para-terminar-processamento.md) · [Criando mediator para administrar os eventos de domínio](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a02-criando-mediator-para-administrar-os-eventos-de.md) →

## Transcrição

**[00:00]** Salve das belezas. Continuamos a saga aqui no nosso Codeflip, que está subindo o catálogo. Esse capítulo é muito importante. Nós viramos uma chave muito importante aqui no curso. Nós vamos aprender a lidar com os eventos de domínio na camada de aplicação. Já tivemos o gostinho de lidar com esses eventos de domínio propagado dentro ali do mundinho do agregado. Mas agora a gente precisa propagar esses eventos para que outras partes da nossa aplicação que estejam interessadas ouçam a esses eventos e até mesmo outras aplicações. E aí, como fazer isso? Então, nesse capítulo, nós vamos organizar toda essa parte. O código que a gente vai implementar não é complicado, mas eu preciso que você preste muita atenção e também eu quero ir muito com calma aqui para que você saia desse capítulo entendendo todo o fluxo que está acontecendo.

**[00:59]** Então, todas as regras de negócio estão sendo coordenadas pelos nossos use cases. Esses use cases podem lidar com um ou vários agregados. E pode acontecer também até de esses caras propagarem eventos e alguns ouvintes gerarem outros eventos. Enfim, a gente tem um monte de coisa acontecendo. A gente precisa ter um lugar para poder armazenar todos os agregados que estão fazendo parte daquela regra de negócio para que a gente possa varrer esses caras e começar a propagar os eventos desses agregados. Então, vamos aqui para o VS Code. A gente já teve o gostinho com o Aggregate Root, o Local Mediator.

**[01:47]** A gente já tem aqui o mínimo que é necessário. E vamos pegar aqui o caso de uso de upload das imagens. Eu estou lidando aqui apenas com o agregado de vídeo em toda a regra de negócio. Inclusive, a recomendação do Evans e do Vernon. Os agregados, eles recomendam que ali no Application Serve se você está fazendo uma operação de negócio, lide apenas com o agregado. Nem sempre isso é possível. Nós temos vários motivos que essa regra de ouro pode ser quebrada. Às vezes deve ser quebrada. E onde eu armazenaria isso? Lembra que a gente falou que o Unit of Work é uma unidade de trabalho que vai coordenar uma lista de objetos a serem persistidos, movimentados no nosso storage?

**[02:40]** Então, seria um bom lugar. Inclusive, se você estiver trabalhando com libs, como a gente já falou que trabalha com o Datamapper e com o Unit of Work, ele faz esse rastreamento por padrão. Então, por isso que eu chamei lá atrás de Unit of Work, porque ele não vai trabalhar apenas com a questão transacional. Não vai ser apenas um transaction. Eu quero também que ele conheça todos os agregados que estejam envolvidos com a regra de negócio. Então, aqui na interface, nós vamos declarar dois métodos. Adding, Aggregate Routing. E aí é bom ter isso aqui, porque nós temos uma abstração. Então, eu quero receber aqui um Aggregate Routing. Não importa quem, eu não retorno nada.

**[03:27]** E eu quero também conseguir pegar esses caras. Eu quero colocar aqui uma interface, que eu chamei ele e ele me retorna um array. Beleza. Então, ao rodar aqui um npx tsc no emit, a gente vai ter alguns errinhos aqui em relação a essa questão do Unit of Work, porque agora nós vamos ter que pegar o Unit of Work se Collide para poder satisfazer esses dois métodos. Então, vamos implementar esses carinhas lá embaixo. Isso aqui não é algo que precisa ficar ali em cima. Então, eu preciso sempre adicionar os agregados e pegar os agregados. Como que eu poderia fazer?

**[04:13]** E aqui eu tenho que tomar cuidado, porque... O que vai acontecer? Eu vou explicar já de antemão para vocês. Dentro do próprio repositório, no momento que eu acessar lá essas operações de update, exclusão, criação, vai ser lá dentro que nós vamos chamar o Unit of Work add, aggregate e root. Às vezes, em uma regra de negócio, eu posso estar chamando esse repositório aqui com vários métodos, passando o mesmo agregado. Então, ele vai fazer vários adds. A gente vai espalhar esses adds lá dentro das operações repositório. Eu não quero duplicar. A gente não pode duplicar esse agregado na hora de armazenar. Então, tem que tomar esse cuidado na hora de fazer o armazenamento.

**[04:59]** A gente já aprendeu a utilizar o set aqui com o JavaScript. Então, vamos colocar assim, aggregate, root, vai ser um set do JavaScript e cada posição vai ser um aggregate e root. Então, isso aqui vai fazer com que se eu tentar adicionar o mesmo agregado várias vezes, ele vai descartar e vai adicionar apenas uma vez. Então, agora fica fácil aqui, porque a gente faz um add aqui e aqui só faz... Pode ser um array from, já está de bom tamanho, para que a gente possa retornar esses caras. Também, se eu quiser fazer assim... Dá também.

**[05:48]** Tem várias formas para poder lidar com o set. Um outro carinha que a gente tem é o fake urn of work. Então, ele também vai ter que ter a implementação, mas agora que a gente já tem ali com o set, pode-se fazer a mesma coisa. Então, vamos colocar ele aqui e é só copiar o que a gente já tem. Na verdade, vou copiar isso aqui para cá e a gente copia o set ali para evitar qualquer tipo de erro. Vamos dar uma olhada se tem algum problema aqui. Está tudo ok. Aqui também não tem nenhum probleminha.

**[06:36]** A gente tem que tomar sempre o cuidado de rodar o tsc para ver possíveis erros. Sumiu todos aqueles erros que ele tinha mostrado antes. Então, uma vez que eu tenho isso aqui, eu acho que até os testes... Vamos rodar os testes só para ver se não quebrou nada. Está vendo que esse nível de aplicação que a gente está chegando aqui, se não tivesse teste, seria muito complicado. Pronto, está tudo funcionando. Então, vamos pegar aqui o caso do vídeo, que é onde nós temos os eventos. Nos outros, a gente nem tem, eu posso acrescentar se eu quiser. Então, vamos pegar aqui o repositório do SQLite. Então, o que eu vou fazer aqui? Depois de fazer o insert, que deu certinho, só posso fazer depois que deu certo.

**[07:24]** Então, eu chamo o meu Unit of Work, eu já tenho ele aqui, e faço um add da própria entidade. Ah, eu estou fazendo aqui um bulk insert, então, para cada entidade, a gente vai adicionando. Aí, dos finds, a gente não precisa fazer isso. Os métodos de consulta não é necessário. Aí, aqui, no remove, depois de fazer todo o processo, a gente faz o add. Na exclusão também, aqui, depois que deu tudo certinho, eu faço um add também. Então, todas essas operações que vão acabar desencadeando em mudanças de estado, e aqui embaixo, ele deu erro, porque o meu id, o que eu passei de errado aqui?

**[08:17]** Eu recebo... Ah, não, eu já posso passar o id. Aqui, eu não tenho a... Aqui, o problema é que a gente não consulta o agregado. A gente destrói aqui, e depois faz a... Aqui, pessoal, a gente poderia fazer uma mudança. Uma possibilidade seria consultar o agregado para poder fazer a adição dele ali. Então, veja a mudança na necessidade. Ou a gente fazer aqui, em vez de passar somente o add, eu passo o agregado como um todo.

**[09:09]** Então, aqui eu teria um async, delete, vídeo, é do tipo vídeo. Então, eu passo o vídeo inteiro, certo? E a gente passaria aqui a instância do vídeo, tá? Então, isso aqui é uma melhoria, que eu vou até colocar um toDo aqui, depois a gente faz essa... Já ficou claro. Já ficou claro a mudança. E isso, obviamente, impactaria... Acabaria impactando a mudança nos use cases, né? Mas como a gente tem teste, tem as camadas, então, implementar mudança de vídeo id para...

**[10:03]** o agregado vídeo. Beleza. Então, esse é o primeiro passo, porque toda regra de negócio que eu tenho aqui, agora, nos meus use cases do vídeo, todos, né, vão acabar adicionando esse agregado ali no UFW, então, ele tem a lista de objetos. Apesar dele não fazer aquela coordenação que a gente falou que o NF tem que fazer, que ele vai fazer a chamada ali. Melhor, ele vai abrir só o modo de transação, o repositório que está fazendo a execução, mas ele está fazendo um comportamento que o NF normalmente faria.

**[10:54]** Então, sempre agora, quando eu fizer qualquer coisa de repositório do vídeo, eu não vou replicar isso para os outros, porque eles não têm eventos. Isso não seria necessariamente obrigatório, mas poderia ser um comportamento padrão. Então, por exemplo, pegando aqui o categories, verdade, como que a gente nomeou? Aqui, ó. As da categoria, né? Se eu quero trabalhar com os eventos, sendo transmitidos para a minha aplicação, eu vou ter que usar, então, é obrigatório a utilização do NTF Work, vou ter essa dependência aqui, e acabo colocando os métodos para os outros.

**[11:43]** Acabo fazendo a chamada do addEgregateRoot para todos os métodos que eu tenho aqui. Beleza. Agora, a gente já tinha rodado os testes depois dessa mudança. Vai ter alguma quebra aqui. Não, não teve nenhuma quebra. Então, maravilha. Já temos essa primeira parte pronta. Então, vamos seguindo aqui a nossa saga para a gente poder terminar essa implementação. É isso aí. E até a próxima.

---

← [Criando caso de uso para terminar processamento dos videos](../m22-video-casos-de-uso/f344-m22-a12-criando-caso-de-uso-para-terminar-processamento.md) · [Criando mediator para administrar os eventos de domínio](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a02-criando-mediator-para-administrar-os-eventos-de.md) →
