---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 34
titulo: "Setup dos testes do use case UploadMedias"
duracao: "08:04"
status: transcrita
conteudo_id: 9971
video_id: "12d0b44c-7332-49ae-96eb-d9e55b0254ca"
temas: []
---

# Setup dos testes do use case UploadMedias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementação do rollback dos uploads no CreateVideo](../m16-videos-use-cases/f336-m16-a33-implementacao-do-rollback-dos-uploads-no.md) · [Escrevendo o primeiro teste do UploadMedias](../m16-videos-use-cases/f336-m16-a35-escrevendo-o-primeiro-teste-do-uploadmedias.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E é nessa aula que a gente vai partir, então, para o nosso próximo use case, né? A gente fechou, então, o nosso Create Video. Tudo belezinha aqui. A gente criou bastante... bastante testes, né? A gente pode ver aqui que a gente criou... Opa! Na verdade, aqui os testes. Pode ver que teve bastante testes aí. Foi bem legal. E agora a gente vai partir, então, para o nosso Upload Medias, né? Vai ser um use case também, que vai ser aquele que a gente já havia falado. Poxa, quando a pessoa... a pessoa vai mandar os dados em um endpoint e ali, logo na sequência, dando OK, ela vai mandar as medias, que vai ser esse novo use case aí que a gente vai estar criando, que vai ser o Upload Medias. Então, vamos lá? Vou criar a patinha aqui, por enquanto, só para... Upload Medias.

**[00:47]** Vamos fazer o setup aqui, né? Os testes. Meu novo cara. Upload Medias. Belezinha. Opa! Upload Media, na verdade, né? É Medias, na verdade, né? Eu tenho vários. Então, OK. Vamos seguir a mesma estrutura. Upload Medias Test, Upload Medias Test Fixture. Vamos lá? Add. Upload Medias Test. Upload Medias Test e o nosso Upload Medias Test Fixture. Vou puxar aqui de novo. Upload Medias Test Fixture.

**[01:38]** OK. Upload Medias Test Fixture. Show. Vou colocar as fernas aqui. Ah, eu esqueci mesmo o nome aqui que a gente usou, né? Para a classe base. A classe base é a Video Test Fixture Base. OK. Vou vir aqui, né? Esse cara. Vai dar da Fixture Base. Pode ser Public aqui mesmo. Public. Só quebrar uma linha aqui, né? Entre esses dois caras. Bom, belezinha até então. Upload Medias Test Fixture. Video Test Fixture Base. Certinho. E agora, bora então partir, né? Aqui, esse cara é a Fixture. Então, eu vou precisar criar um novo cara que vai ser a nossa classe, né? Upload Medias Test Fixture Collection.

**[02:25]** OK. Então, vai ser uma Public class Upload Medias Test Fixture Collection. Vai dar aqui. Collection Fixture. Aqui vai ter esse cara aqui. A gente abre e fecha. Belezinha. Aqui vai ter a Collection Definition. Que vai ser NameOf da outra classe. Dessa aqui. E o que será que ele está dando aqui? Ah, tá. Upload Medias Test Fixture Collection, né? Collection. Boa. Vai dar esse cara.

**[03:13]** Vai dar ela. Vai implementar. Aí Collection Fixture. Upload Medias Test Fixture. Bom, até aqui tudo certo, então. Belezinha. Vamos partir lá para o nosso teste, né? Test Fixture. OK. Do Create Video. Upload Medias Test. OK. Esse cara também tem que ser Public, né? Ele vai carregar o teste. Então, a classe de teste tem que ser Public. E vamos ver o que a gente vai estar usando aqui. Aqui eu coloco, né? Ele vai usar Collection. Coloco e ele vai usar Collection. Colection já é direto, né? Aqui eu coloco a Collection que vai ser o NameOf daquela que a gente criou lá. Upload Medias Test Fixture. E aí a gente já cria aqui um construtor.

**[04:01]** Primeiro vamos. Private, ReadOnly. Upload Medias Test Fixture. Eu venho aqui e crio esse cara. Beleza. Vamos colocar aqui somente assim. Bom, tá belezinha. Upload Medias Test Fixture. Upload Medias Test. Upload Medias Test Fixture. OK. Tudo certo ali. Boa. Perfeito, perfeito. Então a gente pode aqui criar o nosso primeiro teste. Vai ser um Set. Bom, na verdade a gente vai criar só a estrutura inicial, né? Então vamos lá. Public Task.

**[04:49]** Public Task. É, vai ser o mesmo nome do método. O nome do UseCase mesmo, né? Upload Medias. Pra ver se ele vai fazer o upload das mídias, né? OK. NameOf. E aí eu mando Upload Medias. Aqui embaixo a gente coloca um Trait. Trait, que vai ser primeiro aqui. UseCase, né? Na verdade Application. E aqui a gente coloca Upload Medias. Upload Medias Trace UseCase. OK. E aí eu mando esse Fact aqui. Ah, é. Display Name, né? Faltou mandar aqui.

**[05:37]** Display Name igual. Beleza. E OK. Upload Medias, né? Aqui eu vou dar só um... Bom, vou mexer esse aqui, deixar um corte. Aí pronto. Beleza. Então a estrutura inicial dos nossos testes está criada. A estrutura inicial da nossa fixture está criada também. Ela apenas sai no primeiro teste, né? Nesse teste, é pra gente verificar se vai estar tudo certo ali. E esse useCase, o que ele vai fazer? Ele vai subir as mídias. E aí a gente tem duas mídias. O trailer e o vídeo. E aí a gente pode trabalhar com dois casos. Tem o caso que eu estou criando pela primeira vez e tem o caso em que eu estou atualizando.

**[06:25]** E ambos serão nesse mesmo endpoint aqui. Enfim, vai ter alguns pontos que a gente vai precisar se atentar. Mas vamos lá pensar na criação pela primeira vez. O que eu preciso verificar é, poxa, mandei um vídeo e mandei as mídias, né? E aí essas mídias, elas vão ter o... O arquivinho ali, o input, vai ter as mídias e aí chegando eu verifico. Mandou essa mídia? Mandou. Aí eu vou lá e subo essa mídia. Mandou essa outra mídia? Mandou. Vou lá e subo essa outra mídia. Atualizo o vídeo. Primeiramente eu preciso verificar se aquele vídeo, se aquele aí de vídeo que foi enviado existe de fato no banco. Aquele aí de vídeo existindo, né? Aí eu parto pra subir as mídias, atualizar no vídeo e no final fazer o update lá na caixa de vídeo e comitar e dar o retorno de OK, né? Se não existir aquele vídeo eu vou ter que dar um exception e not found. Então aí a gente já tem alguns pontos que a gente vai precisar fazer. Verificar o vídeo, se existe.

**[07:21]** Subir as mídias e atualizar na própria entidade do vídeo. Salvar na nossa persistência através do repositório e comitar através do nosso Unit of Work ali, a classe de gestão do Unit of Work. Bom, então é isso que a gente vai fazer, né? A gente já tem bem em mente aí. Bom, acho que na próxima aula a gente foca nesse teste, né? Essa aula fica o setup e aí o brainstorm de como que a gente vai fazer. Na próxima aula a gente de fato cai pra cima do teste aí e foca em fazer o teste belezinha. Só pra aula também não ficar tão extensa, né? Só aproximando aí dos dez minutos. Aí a próxima provavelmente vai ter por volta disso, né? Dez minutos. Então a minha hora tem duas assim pra não ficar tão grande. Mas então até a próxima aula. Obrigadão por estar comigo e valeu, hein?

---

← [Implementação do rollback dos uploads no CreateVideo](../m16-videos-use-cases/f336-m16-a33-implementacao-do-rollback-dos-uploads-no.md) · [Escrevendo o primeiro teste do UploadMedias](../m16-videos-use-cases/f336-m16-a35-escrevendo-o-primeiro-teste-do-uploadmedias.md) →
