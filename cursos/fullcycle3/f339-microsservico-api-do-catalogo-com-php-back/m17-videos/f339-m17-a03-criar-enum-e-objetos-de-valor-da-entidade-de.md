---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Videos"
aula: 3
titulo: "Criar enum e objetos de valor da entidade de videos"
duracao: "06:20"
status: transcrita
conteudo_id: 11684
video_id: "f403cb09-b3ad-4703-8eae-4e2d7595b929"
temas: []
---

# Criar enum e objetos de valor da entidade de videos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Videos](f339-m17-videos.md)

← [Comecar a modelagem mais testes com tdd da entidade de videos](../m17-videos/f339-m17-a02-comecar-a-modelagem-mais-testes-com-tdd-da.md) · [Testar o acesso as propriedades da entidade de video](../m17-videos/f339-m17-a04-testar-o-acesso-as-propriedades-da-entidade-de.md) →

## Transcrição

**[00:00]** Então, continuando aqui a modelagem da nossa entidade de vídeos, o que a gente tem que fazer agora? Já defini aqui, ó, esses recursos que ele precisa, vamos começar primeiramente pelo nosso rating. Esse cara aqui é justamente um enum, o meu enum específico de vídeo, provavelmente vou deixar ele aqui dentro do domínio de vídeo, aqui dentro do domínio, o novo folder, chamar de enums, por aqui eu estou fazendo um de vídeo, eu chamo esse cara de rating, beleza? Já defini o namespace dele, space, bar, vídeo, domain, enums, ele é um enum, eu já tenho esse enum aqui, ó, prontinho, pra gente, basicamente ele é um string, aí estão os tipos possíveis, que são as classificações.

**[00:59]** Beleza, agora a gente importa esse rating, e tá feito, vamos para o próximo que a gente precisa. Aqui o nosso teste vai dar erro, porque é o formal rating, vou passar aqui o rating, a gente importa que o nosso, ele pegue qualquer informação que ele tenha, esse de 10, classificação para 10 anos, perfeito. Próximo que a gente precisa, nosso objeto de valor, então vamos criar aqui o nosso objeto de valor. Como é um objeto de valor específico de vídeo, então eu vou deixar ele, obviamente, aqui dentro do nosso domínio de vídeo, aqui ó, a gente cria um object chamado image, para representar justamente a imagem, lembrando que eu estou sendo mais rápido, porque esses conceitos de objeto de valor, etc, eu já expliquei isso nos áudios anteriores.

**[02:10]** Image space, vou clicar aqui no image space, para adiantar pra gente, image domain, image object, objeto de valor. Então o que esse objeto aqui de valor tem, uma classe, o nome, ele basicamente a gente define aqui no nosso constructor, public function, construct, bem simples ele vai ser na verdade, protected, declarar a propriedade, o tipo string, para ter justamente o path, o path da imagem. E aqui eu faço um public function path, simplesmente atorna string, com o path da imagem, bem simples esse objeto de valor, então retorne, diz, tá, beleza, tá feito, ok agora eu comento essas partezinhas aqui, onde tem nossa imagem, importa nosso objeto de valor, e agora a gente chega no nosso outro objeto de valor, que é o objeto de valor de mídia, que é esse daqui ó, legal, então mídia, ele é um pouco mais complexo, não conto o tipo que é esse aqui, eu chamo ele de mídia, renomei a nossa class, porque a mídia, ele é um arquivo de vídeo, então ele tem mais informações, que eu preciso lidar com elas aqui, quais são essas informações, então nós temos aqui o path, eu chamo de file path, que é

**[03:53]** o caminho do arquivo, e mais o que a gente tem, nós temos também o mídia status, esse aqui é um enum, só para a gente saber o status dessa mídia em si, por exemplo, ele pode estar publicado, ele pode não estar, então a gente tem que criar um outro enum, eu vou criar aqui ó, um outro chamado mídia status, nesse mídia status sim a gente coloca essas informações, ou seja, o status da mídia, ele está processando, porque quando ele é publicado, ele está pendente, quando ele manda para outro micro serviço de encoder, ele está processando, e depois que processou, ele está completo, então, vamos criar esse mídia status, do tipo int, indicando apenas o status, está aqui bonitinho, aqui a gente porta o nosso mídia status, aqui ó, bonitinho, esse aqui eu vou chamar de mídia status, pode ser, e, a gente vai ter uma outra opção também aqui, do tipo string, satisfyPathEncoded, ou seja, eu retorno quando o nosso micro serviço de encoder, retorna para a gente, que é o path do vídeo já encodado, pronto para fazer o embed, encodedPath, então o valor dele full é NULL, certo, e para reparar todas as propriedades aqui, para não ter que fazer uma a uma, eu simplesmente crio o nosso método mágico get, não específico de tipo, porque cada um tem um tipo diferente, a gente vai saber a property, eu retorno o property, beleza,

**[05:45]** já dou acesso a todas as propriedades, nível de método, get a get de cada uma, a mídia aqui está pronta, agora a gente importa e, voilá, nossa entidade já está pronta, se eu roubar esse teste aqui, teoricamente tem que funcionar, porque tem todas as propriedades que o nosso teste exige, deixa eu rodar aqui ó, encodou e passou, então é isso aí, deixa eu rodar todos os testes para ter um cargo de consciência, e está tudo passando bonitinho, então é isso aí e bora continuar.

---

← [Comecar a modelagem mais testes com tdd da entidade de videos](../m17-videos/f339-m17-a02-comecar-a-modelagem-mais-testes-com-tdd-da.md) · [Testar o acesso as propriedades da entidade de video](../m17-videos/f339-m17-a04-testar-o-acesso-as-propriedades-da-entidade-de.md) →
