---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Videos"
aula: 4
titulo: "Testar o acesso as propriedades da entidade de video"
duracao: "10:34"
status: transcrita
conteudo_id: 11685
video_id: "95f7710c-9ecb-4b42-9e99-a039395343dd"
temas: []
---

# Testar o acesso as propriedades da entidade de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Videos](f339-m17-videos.md)

← [Criar enum e objetos de valor da entidade de videos](../m17-videos/f339-m17-a03-criar-enum-e-objetos-de-valor-da-entidade-de.md) · [Adicionar e testar id de outras entidades na entidade de video](../m17-videos/f339-m17-a05-adicionar-e-testar-id-de-outras-entidades-na.md) →

## Transcrição

**[00:00]** Continuando aqui, o que a gente tem que fazer agora? Já validamos aqui que a nossa entidade Vivi tem todas essas propriedades, importante. Agora eu posso validar o acesso, porque também é um objetivo desse teste que eu até poderia desconstruir. Então aqui é só para validar as propriedades do construtor, que seria isso daqui. Está tudo certo. Eu vou deletar um segundo simplesmente para validar os getters e setters. No caso, eu vou validar os getters. O que a gente pode fazer? Como ele tem bastante propriedade, eu vou deixar esse cara para validar apenas o construtor, e criar um outro. Esse aqui sim eu valido os getters, para ver se eu consigo ter acesso ou não as propriedades do nosso vídeo. Vamos lá, a gente tem o nosso vídeo aqui. Para cada teste ele vai criar um novo vídeo, isso é importante para zerar os itens aqui. E vamos testar isso então. Vamos que eu pegue o nosso vídeo.

**[01:23]** O primeiro atributo que a gente tem lá é o title. Então eu espero que esse cara possa falar que ele tem que ser um String. Ou no caso, ele não pode ser not beNull. Eu garantei que ele não seja NULL. Posso falar que é um String, beString. Esse not vai garantir que ele não seja um String. Eu estou validando o tipo do construtor e também o acesso. Eu tenho que ter acesso a esse cara aqui, essa propriedade. A ideia é que a gente não tem acesso a ela ainda, a gente não tem o nosso método mágico get lá. Como tem acesso a esse cara aqui? A gente tem uma trait chamada MethodsMagicTrait. Vamos só rodar esse cara aqui de novo. Já tem acesso. E ele é String e não é NULL. Posso verificar também o valor dele. Verificar se é esse valor. Ele é igual ao valor que eu informei aqui. Isso é importante para garantir que em nenhum momento eu venho no construtor e peguei esse nosso título e passei para colocar um caractere a mais, mudei o padrão. Enfim.

**[02:58]** Rodando aqui, está passando bonitinho. Já validei meu título, vamos aqui para a Description. A Description também precisa ser a mesma critéria. Tem que ser String, não pode ser NULL. Não gravei isso que é até redundante, porque eu já estou testando aqui o valor. E o valor que eu coloquei aqui é DeskVideo. Vou fazendo, aos poucos. Vamos para o próximo. Chegou agora o nosso ano de lançamento. E esse cara aqui precisa ser do tipo Int. E o valor precisa ser igual a 2026. O valor que a gente passou aqui. E a Description, que eu estou testando a Description. Vou colocá-los aqui. Está vendo? Então o nosso próximo, Curation, que também é o inteiro. Curation. A duração, o valor está diferente. Curation 1. Begin.

**[04:40]** Respeito. O próximo que a gente precisa validar. Curation. Nós temos o Opened, que é um Boolean. Esse cara tem que ser 1toB. O Boolean que a gente já testou agora. E o valor que eu passei. Beleza. O próximo agora que a gente vai testar é Rating. Eu vi que tem essa atualização no teste, que valida é NULL, mas ainda acho que não está disponível ainda. Eu lembro do Nuno Maduro sobre isso. Espero que ele lance em breve para eu validar se o valor realmente é 1 em 1. Eu pego um Rating e ele fala que tem que ser igual ao valor que eu passei. Então tem que ser do tipo Rating. Deixou a classificação como Rating 10 anos.

**[05:54]** Validando aqui o tipo. Está batendo. Vou ver se já está funcionando. Eu pego o Rating e vou falar que é instance. Funcionou. Estou garantindo que ele seja do tipo NULL. Funcionou certo. Continuando então. O que a gente tem que fazer agora? Temos o ID. Posso por enquanto verificar simplesmente se é NULL ou NULL. Vou verificar se eu tenho acesso a ele. Eu tenho um ID assim, eu tenho um ID dessa forma. Claque não, é NULL. Note.

**[06:47]** Subi NULL. Avelha. Selecione sim e assim também. Perfeito. Então a gente tem acesso aquele ID e ele não é NULL. Esse ID dessa forma, inclusive, ele passa a estar tornando um objeto Eu vou ver se isso vai dar certo. Subi instance of o ID. Perfeito. O que mais? Já validamos o nosso ID. Vamos validar aqui o publish. Vou pegar o Boolean. Publish. Boolean e o valor do full é falso. Bonitinho. Vamos para o próximo, nosso createAt. Ele não pode ser NULL.

**[08:25]** O nosso createAt não pode ser NULL. E eu posso verificar o tipo dele aqui. Já que a gente está validando as propriedades, os tipos delas. Subi instance of e createAt. DateTime. Eu até poderia ter criado um objeto de valor do tipo createAt. Sem erro. Agora vamos para o ThumbFile. Para os nossos objetos de valor. ThumbFile. Instance. Image. Passa. Não passou. Porque Image eu não importei.

**[09:20]** Aqui está o nosso objeto de valor. O valor de full dele é NULL. Depois a gente pode criar até esse PC para validar só isso. Agora temos o ThumbFile e o ThumbHouse. Além deles agora a gente validou esse. Agora o BannerFile. E agora o TrayerFile e o VideoFile.

**[10:09]** Maravilha. Então a gente testou aqui todas as propriedades do nosso vídeo. Da nossa entidade vídeo. Isso eu fiz a configuração que fiz, porque eu coloquei esse carinha. Para passar pelo teste, para ele conseguir acessar essas propriedades e é isso aí. Então deu certo e bora continuar.

---

← [Criar enum e objetos de valor da entidade de videos](../m17-videos/f339-m17-a03-criar-enum-e-objetos-de-valor-da-entidade-de.md) · [Adicionar e testar id de outras entidades na entidade de video](../m17-videos/f339-m17-a05-adicionar-e-testar-id-de-outras-entidades-na.md) →
