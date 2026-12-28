---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Genre"
aula: 15
titulo: "Criando a api e testes e2e de genre"
duracao: "05:03"
status: transcrita
conteudo_id: 11431
video_id: "dff8956e-9d4e-4edf-9c45-5adc67a75e47"
temas: []
---

# Criando a api e testes e2e de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Genre](f339-m15-genre.md)

← [Criando teste de integração de genre](../m15-genre/f339-m15-a14-criando-teste-de-integracao-de-genre.md) · [Criando o graphql e testes e2e de genre](../m15-genre/f339-m15-a16-criando-o-graphql-e-testes-e2e-de-genre.md) →

## Transcrição

**[00:00]** Então agora o que é que a gente vai fazer, que é algo bem importante e legal novamente. Então a gente vai criar a nossa API, mas antes de isso vamos ver o teste. Como eu disse, sempre eu estou repetindo esse capítulo aqui. A gente já tem tudo isso muito bem implementado nos capítulos anteriores de categoria, então a gente vai reaproveitar o que der, para tornar o nosso processo muito mais produtivo. Então vamos começar pelo teste. Então a gente tem aqui a nossa API, aqui ó, categoria, ctrl-shift-s, salva esse cara aqui com o comand que a gente tiver no Mac, biggeneral, api-test, beleza, e vamos escrever esse cara aqui. Onde vai categorizar? Vou dar um h aqui, vamos dar para general, onde vai categorizar, vamos dar para generals, beleza.

**[00:51]** Vamos dar o nosso endpoint, ainda não existe, beleza, aqui retorna com a estrutura, id, name, executive, create at, isso daqui, passamos um id, no caso essa id aqui vai dar erro porque essa id não existe, essa id a gente tem que usar nos nossos dumps, o que eu tenho que fazer? Eu tenho que ir nos nossos dumps, eu pego aqui o nosso dump de general, e aqui eu pego qualquer id, eu pego aqui um id, elegei qualquer um aqui, eu pego esse terceiro aqui, aqui onde está passando o valor, com ctrl-d eu já pego o meu dump de ferro, utilizando isso eu já mato um lugar só, eu pego a estrutura, esses dados aqui estão mais corretos, ctrl-shift-t eu pego esse aqui, eu pago ele de novo, eu copio aqui, para cá só para a gente fazer o match dos dados, com o name, qual que é o name, a gente tem que ir ao name, name é esse daqui, é o name, mais, description a gente não tem, o executive, true, certo, perfeito, ele deu o id, o name e o executive, para verificação not found passa um fake id e aí tem que instalar uma exception de not found, perfeito, se eu rodar esses testes, obviamente vai falhar, está aqui, para rodar todos os testes aqui, falhou, porque o centipoint obviamente não existe, uma vez a gente fez o nosso teste, agora a gente vai criar a nossa

**[02:33]** classe, eu pego o nosso terminal, eu pego a p, eu posso também vir aqui, o api está bem fácil de criar, e como a gente tem a lógica centralizada, essa parte é boa, eu aqui nesse cara, contra o shift s, e salvo ele com o nome de general, general api, nomeio aqui, respondam contra gana, a gente vai categorizar, eu coloco general, a gente vai categorizar, eu coloco general, até agora, eu coloco general, perfeito, ainda não tem esse cara aqui, já está dando erro aqui, mas o resto aqui está tudo certo, bem fácil de fazer, bem fácil mesmo, eu vou testar esse api aqui só com nossos testes, eu não vou nem abrir o postman, porque a gente já fez esse processo antes, e ele é bem tranquilo, muitas vezes quando a gente faz testes bem feitos, especialmente quando a gente não utiliza recursos mais avançados como o Elasticsearch, simplesmente um monte de dados, raramente você precisa acessar o postman, e se você fez um teste com uma cobertura bem legal, ele realmente garante isso, vamos criar esse resource aqui, e vamos criar aqui o nosso general resource, e aqui eu não retorno isso, eu não retorno apenas os demais itens, perfeito, o api está feito, agora tem que ir lá e recessar essa rota, as duas rotas, certo, agora a gente

**[04:20]** tem que usar o nosso general api controller, não tem validação, porque é apenas o api de leitura, e acho que está certo, vamos testar, será que passa de primeira, vamos dar todos os testes, e passou, então a nossa api já funcionou, na próxima hora a gente vai criar o nosso GraphQL, com testes e tudo mais, é isso aí, e bora continuar.

---

← [Criando teste de integração de genre](../m15-genre/f339-m15-a14-criando-teste-de-integracao-de-genre.md) · [Criando o graphql e testes e2e de genre](../m15-genre/f339-m15-a16-criando-o-graphql-e-testes-e2e-de-genre.md) →
