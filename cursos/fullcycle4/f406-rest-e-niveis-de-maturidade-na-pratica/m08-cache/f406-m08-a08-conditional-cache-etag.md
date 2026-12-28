---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Cache"
aula: 8
titulo: "Conditional cache - Etag"
duracao: "08:59"
status: transcrita
conteudo_id: 14868
video_id: "a4d1a2e0-7c81-460e-8c74-943701a52f89"
temas: []
---

# Conditional cache - Etag

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Cache](f406-m08-cache.md)

← [Conditional cache - Last Modified](../m08-cache/f406-m08-a07-conditional-cache-last-modified.md) · [Entendendo na prática os caches e as revalidações condicionais](../m08-cache/f406-m08-a09-entendendo-na-pratica-os-caches-e-as-revalidacoes.md) →

## Transcrição

**[00:00]** Salve Deus, beleza? Continuando essa saga aqui no nosso curso de REST, nós vamos ver agora um outro modo de cache condicional, nós já vimos ali o last modified, né? Ele vai revalidando o cache ali sem que a gente tenha que pegar o resultado de volta, retornando o 304, nós tínhamos usado aqui esse exemplo em produtos, né? Vimos que o last modifier não seria a melhor opção e esse e-tag nada mais é do que um acrônimo para entity tag. para entity tag. Vamos até colocar aqui esse termo entity para até ficar mais fácil ainda, ele pode ser substituído pelo recurso.

**[00:52]** Então nós vamos criar uma tag para aquela representação que está sendo retornada ali. Então vai ser um valor único. É um hash, tá? No caso do próprio express ele já faz essa implementação quando eu adiciono, talvez o seu framework já esteja fazendo isso automático também, você nem percebeu, quando eu faço aqui um express json, ele já adiciona esse comportamento então, vamos pegar aqui a API, isso eu estou rodando a API aqui, bonitinho, beleza. Então, qualquer chamada que eu fizer aqui, qualquer uma, ele vai adicionar a e-tag ali. Então, é um hash que o Express, antes de gerar, ou finalmente a resposta e retornar, ele acaba gerando. Não existe necessariamente um padrão de como gerar isso, desde que você tenha uma confiança para não gerar valores que sejam idênticos, tem que ser sempre um valor diferente, e também tomar cuidado com o custo de geração desse e-tag, porque às vezes você pode ter um custo bem alto dependendo do volume de dados que está sendo retornado, e isso pode acabar impactando no tempo de resposta da sua aplicação.

**[02:16]** Nós temos duas formas de trabalhar com esse e-tag. Está vendo esse W que está ali, nós podemos trabalhar com uma validação forte e fraca. Quando eu estou com esse W, significa que eu estou fazendo uma validação fraca. Eu posso até considerar uma validação sem ver maiúsculo e minúsculo, ou seja, case insensitive. Enfim, isso depende da sua API. Quanto mais fraco, mais fácil de gerar. Mas como ele já está fazendo esse retorno aqui, eu posso até pegar aquela parte das categorias e já ver que a gente já vai conseguir uma validação automática usando aquela mesma estratégia do 304, tá?

**[03:10]** Então, como eu salvei a minha API, tá tudo zeradinho e tal, eu vou chegar aqui no meu browser e vou fazer a chamada do http://loc localhost na porta 4000 vamos sempre colocar o nginx no meio e a gente vai falando o que está acontecendo aqui está bom por enquanto é isso aí beleza, então ele vai fazer ali a chamada e É isso aí. Beleza. Então ele vai fazer ali a chamada e... Deixa eu tirar inclusive... Ah, não preciso tirar, vou deixar aqui porque eu já fiz. Eu tenho aqui o 200, né? Se eu olhar aqui no próprio Indynex, a chamada está aqui, ele retornou um 200 e também na minha API ele fez ali a chamada.

**[04:06]** retornou um 200 e também na minha API ele fez ali a chamada, beleza, né? Então se eu fizer a chamada, não sei se já passou 20 segundos, deixa eu fazer mais duas vezes, vamos ver se ele vai pegar do disco. É, já tinha passado 20 segundos, então ele fez mais uma e agora ele está pegando do próprio disco, tá? Mas vamos olhar essa próxima chamada que foi feita aqui. Se eu olhar na minha API, olha o que ela já está retornando. Ela já retornou um 304 not modified, porque no momento que o Express recebeu essa chamada, ele repassou para essa rota aqui, ele repassou essa chamada, ele repassou para essa rota aqui, ele repassou para ela, ela gerou essa resposta e antes dele retornar, colocar de fato ali o JSON de retorno, ele realizou uma validação. Essa validação é feita através de um header que é enviado na request que é esse aqui, que é o if not met.

**[05:21]** Foi justamente o que foi recebido na response. Então, no caso, o fat é que ele já envia, né? Isso já é automático, esse envio. Por debaixo dos panos é bem simples, né? Antes dele retornar lá, ele verificou se eu tenho um rec headers if non-mat é non-mat, né? não sei se eu acabei falando errado na hora que eu pronunciei é non-mat, né? if non-mat é igual ao resultado, porque isso aqui ele tem um algoritmo para poder gerar a tag dele, a tag, né, ele faz aqui a comparação.

**[06:11]** Ah, é igualzinho? Então, 304, né. E o ponto é justamente que a gente não tem o retorno dos dados. Está vendo aqui que foi zero? A nossa API não retornou nada para o Nginx, que acabou repassando para o próprio browser aqui, depois a outra chamada acabou ficando em cache. Então, o e-tag é legal porque ele sempre vai considerar o seu resultado como um todo. Não importa. Não importa a mudança das suas categorias, se mudou a estrutura do JSON que você está retornando, ele é uma melhor opção para esse caso que o last modified. E é algo muito simples de fazer a implementação.

**[07:00]** Depois nós vamos fazer uma implementação aqui como uma recomendação para que a gente possa fazer esses caches na nossa API, mas a gente vai utilizar sempre o eTag. Então também nós temos esses headers, sempre quando você ver um header com um if, vai ser justamente para poder ou trabalhar com o eTag ou para poder trabalhar com o Last Modified. E dessa forma que a gente otimiza a nossa comunicação, né? Porque apesar da gente estar vendo esse resultado aqui, tome cuidado, tá? aqui, tome cuidado, tá? Agora, a gente chegou nesse nível de conhecimento, não significa que você está vendo esse resultado que esse resultado de fato, ele foi baixado.

**[07:57]** O browser está mostrando o resultado ali só por conveniência, né? Também se eu recebesse aqui um 304, na verdade, o recebido aqui, no final das contas, quer saber, não foi o 200. O recebido foi o 304. Na verdade, o browser está te enganando. Na verdade, eu coloquei errado aqui, só mente esse. O browser está te enganando. Não foi 200, foi 304. Mas para, porque a chamada aqui foi usando o FAT, né, ele colocou 200 ali que você consegue acessar o conteúdo e deixar as coisas mais claras né, mas de uma chamada convencional em que ela carrega mais dados e etc que a gente tem 20 milissegundos nós gastamos apenas 6, né são 3 vezes mais velocidade menos uso de banda, enfim Então, esse aqui é outro tipo Que a gente vai usar daqui a pouco Show de bola, pessoal Então vamos evoluindo na nossa saga É isso aí E até a próxima

---

← [Conditional cache - Last Modified](../m08-cache/f406-m08-a07-conditional-cache-last-modified.md) · [Entendendo na prática os caches e as revalidações condicionais](../m08-cache/f406-m08-a09-entendendo-na-pratica-os-caches-e-as-revalidacoes.md) →
