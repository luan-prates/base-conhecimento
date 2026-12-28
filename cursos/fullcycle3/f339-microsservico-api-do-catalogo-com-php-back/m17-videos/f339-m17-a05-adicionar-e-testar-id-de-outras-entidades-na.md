---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Videos"
aula: 5
titulo: "Adicionar e testar id de outras entidades na entidade de video"
duracao: "10:12"
status: transcrita
conteudo_id: 11686
video_id: "33b8c983-621b-4772-b4bc-38ac95a27b20"
temas: []
---

# Adicionar e testar id de outras entidades na entidade de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Videos](f339-m17-videos.md)

← [Testar o acesso as propriedades da entidade de video](../m17-videos/f339-m17-a04-testar-o-acesso-as-propriedades-da-entidade-de.md) · [Testar os métodos de adicionar e remover itens relacionados da entidade](../m17-videos/f339-m17-a06-testar-os-metodos-de-adicionar-e-remover-itens.md) →

## Transcrição

**[00:00]** A nossa entidade de vídeo é bem complexa porque ela tem bastante propriedades, objetos de valores, entre outros recursos e algo que falta nela aqui ainda são mais outras propriedades que a gente não validou ainda. Por que? Eu preciso ter o ID das categorias que esse vídeo está relacionado, ou seja, quais são os membros de elenco, quais são os castmembers e quais são os genres. Então essas propriedades a gente não vai setar elas aqui pelo construtor, vou ter métodos específicos para fazer isso, tanto para atribuir quanto para remover. Então deixa eu declarar essas propriedades aqui, é importante declarar elas, vamos ter aqui o nosso array com categorias, ids, o valor de foo vai ser vazio, vai ter um outro para ter o nosso genres, ids e outro para ter o nosso castmembers, ids.

**[01:05]** Pronto, eu vou dar o nosso teste aqui agora, vai continuar passando, vai continuar passando porque nessas propriedades más eu preciso incluir esses três carinhas aqui. Eu vou falar aqui que eu preciso ter categorias ids, genres ids e castmembers ids. Passou porque existem essas propriedades, então se eu não tivesse colocado, obviamente é daí. Beleza, a gente criou esse carinha e agora o que é que eu tenho que fazer? Eu tenho que criar a opção para atribuir eles e também para remover. A gente tem uma lógica parecida com isso em outras entidades, então public function add categoria id, aqui vai sobrar um string com o id da categoria, categoria id, vou colocar no void e aqui eu pego um array push e vou atribuir no nosso array de categorias ids essa nova categoria.

**[02:17]** Beleza, essa mesma lógica aqui eu vou duplicar ela para adicionar também os genres, eu pego o nosso genres ids e por último vou adicionar um novo castmember, eu vou engenheirar o vzt para validar se está adicionando ou não e vou remover a inserção, então castmember Perfeito, na mesma forma que a gente tem isso para adicionar, eu preciso que remove, remove a gente já fez essa lógica antes, criou primeiramente o de categoria, então o que eu faço é remover categoria id, a gente já sabe o id da categoria, retorna o void e aqui agora eu tenho que encontrar neste array, vou fazer um array search, é uma das opções para remover, aqui nesse array search eu passo o id que eu quero encontrar, no array que eu quero encontrar, a gente vai pegar o id, ele me devolve o índice, uma vez que ele me devolveu o índice, eu faço

**[04:00]** simplesmente ids no índice, aqui eu tenho o índice 1, 2, 0 e eu passo um 7, é uma das formas de remover, um 7, vamos remover esse item desse array, perfeito, vamos duplicar esse cara aqui, vamos pegar o que remove agora, o general, agora do array id, perfeito, e por último o de remove o nosso cast member, membro do alíno, perfeito, e agora o que falta mesmo é testar essas carinhas, ou seja, testar a opção quando eu adiciono, ver se está funcionando certinho, vou criar aqui o primeiro para testar pelo menos o de adicionar categoria ou o de remove categoria, só para ver se está funcionando, vamos lá, aqui é um novo teste, aqui é o de add and remove categoria id, no primeiro caso aqui

**[05:51]** a gente pega o nosso, é categoria id, tá certo, então pega o nosso this video, como é que o nosso método a gente acabou de criar, add categoria id, aqui a gente passa o id da categoria, vou criar aqui um id fake, vou gerar aqui, poderia até pegar da entidade, poderia, não tem problema não, só que aí eu estaria acoplando uma outra entidade aqui, vou gerar aqui um valor andômico, vou adicionar esse cara aqui, beleza, uma vez que eu adicionei aqui, eu vou usar um expect antes, eu tenho um método que retorna as categorias, não tenho, então vou criar aqui também, é importante, por isso que é o teste importante, que eu ia abrindo nossa mente sobre isso, um assessor, ou seja, para me retornar os id das categorias, aliás, eu tenho acesso a ele, porque a gente tem aqui a nossa trade, que dá acesso a esse carinha aqui, perfeito, uma das vantagens do PHP, então aqui a gente pegou a nossa categoria id, que é o valor que eu tenho aqui, eu espero que essa seja um array, esse teste do array, na verdade, eu tenho que testá-lo aqui, em cima, vou testar categorias,

**[07:37]** e vou testar o mesmo tipo, castMembers, buildArray, propodizVideo, rodou aqui, passou, beleza, então o tipo que eu já validei, nesse método aqui, que faz mais sentido, agora aqui eu estou validando, eu não vou validar mais só um array, que já foi validado no método de cima, então vou verificar aqui, se, aí eu posso verificar a quantidade, verificaçãoCount, verificaçãoCount é igual a zero, rodou aqui, vamos ver aqui, deu erro, vou testar aqui, nossa entidade de vídeo, passou, depois que eu adiciono, as duas, tem que ter dois, perfeito, então o nosso teste de adicionar, está funcionando, para finalizar aqui, fazer um remove, porque adicionar e remover, não tem problema não,

**[09:24]** a gente adiciona e remove, adicionei duas, eu tinha zero, adicionei duas, posso ter duas, agora vou remover, vou vir aqui, vou gerar um outro wide aqui, só para não ter problema, vamos verificar a quantidade de dois, adicionou duas, vai ter duas, perfeito, e agora nesse segundo teste que eu vou fazer, eu vou remover, vou remover esse primeiro, e o resultado que eu espero depois de remover, vai ter apenas um, perfeito, nossa opção de adicionar e remover está funcionando.

---

← [Testar o acesso as propriedades da entidade de video](../m17-videos/f339-m17-a04-testar-o-acesso-as-propriedades-da-entidade-de.md) · [Testar os métodos de adicionar e remover itens relacionados da entidade](../m17-videos/f339-m17-a06-testar-os-metodos-de-adicionar-e-remover-itens.md) →
