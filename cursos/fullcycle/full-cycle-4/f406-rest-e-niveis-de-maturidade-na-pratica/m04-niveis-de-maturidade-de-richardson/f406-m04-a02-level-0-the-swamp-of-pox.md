---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Níveis de Maturidade de Richardson"
aula: 2
titulo: "Level 0 - The Swamp of Pox"
duracao: "08:02"
status: transcrita
conteudo_id: 14749
video_id: "c54e3a1f-f0a1-4ad4-a7f0-b858cffc4e9e"
temas: []
---

# Level 0 - The Swamp of Pox

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Níveis de Maturidade de Richardson](f406-m04-niveis-de-maturidade-de-richardson.md)

← [História do Richardson Maturity Model](../m04-niveis-de-maturidade-de-richardson/f406-m04-a01-historia-do-richardson-maturity-model.md) · [Level 1 - Resources](../m04-niveis-de-maturidade-de-richardson/f406-m04-a03-level-1-resources.md) →

## Transcrição

**[00:00]** Salve, das belezas! Continua nossa saga aqui no nosso curso de REST. Então agora vamos falar do nível de maturidade zero, ali dos níveis de maturidade do REST. Nós já vimos aqui o objetivo da nossa vida no REST, é chegar à glória. E tem muitas APIs que às vezes começam ou estão nesse nível de maturidade aqui que o nível 0 você não tem nível de maturidade ele é o poço da varíola o de swan pox nesse ponto aqui o richardson diz o seguinte é que você está usando eu vou até pegar um exemplo que eu tenho aqui no nosso código fonte que eu tenho aqui no nosso código fonte eu acho que eu coloquei ele aqui pra cima ou tá na outra aplicação que eu tenho aqui vamos pegar um exemplo aqui, inclusive eu até trouxe em XML também, vou jogar ele aqui. Vou colocar assim, exemplo de nível 0.

**[01:24]** Aqui vai ficar melhor dessa forma. Nós podemos encontrar uma API, inclusive que se diz K-Rest, fazendo uma chamada ali dessa forma aqui. Se eu vou fazer uma operação em customer eu faço um barra post aí eu quero criar então eu vou passar um json com um create deixa eu melhorar isso aqui então eu vou fazer aqui a chamada para customer, aí eu tenho aqui uma call que eu vou fazer a chamada, e aqui são os dados. E é assim que vai funcionar.

**[02:10]** Se eu quero fazer uma consulta, aí eu vou ter aqui um fetch, um get, alguma coisa assim, e aqui no data eu poderia passar parâmetros, que seriam filtros ali para minha busca, paginação, coisas do tipo. que seriam filtros ali pra minha busca, paginação, coisas do tipo, tá? Então, isso aqui, você está no nível zero, isso aqui não é REST. Você apenas está criando mais URIs, né? Porque às vezes a gente acaba tendo assim, um barra operations, eu tenho um barra operations, acaba se fazendo tudo com post, né? porque você tá liberando poucos na verdade eu tenho que fazer aqui ele não vai deixar eu apagar a gente tem barra operations e ainda eu teria ali um tipo como fosse um resource ou algo do tipo, né? Passaria resource customers e, passaria resource, customers, e aí passaria as coisas aqui embaixo.

**[03:10]** Aí, isso aqui existe, a minha API expõe apenas o endpoint, eu faço todas as chamadas ali, mas hoje acaba que você encontra desse modelo aqui também, que acaba separando aí o, ah, tem o barra customers, um barra product mas aí todas as operações ficam concentradas e você apenas usa o post, então o que ele diz ali do nível zero é justamente que você pobre em todos os sentidos da questão ali do REST você vai tender a concentrar muita responsabilidade num recurso que às vezes você pode ter ou você só tem esse barro operations aqui que a gente nem pode considerar um recurso e sempre é um post da vida. E aí aqui está o exemplo de um get, né?

**[03:59]** Faria aqui o get, se eu tivesse esse modelo aqui inclusive eu conheço API que é feita dessa forma. Você vai falar, mas por que a API é feita dessa forma? A questão é que a gente não deve julgar, porque às vezes tem algumas APIs que foram criadas muito lá para trás com o SOAP, e agora você quer disponibilizar essa API para mais pessoas e tal, sua empresa cresceu, você quer fornecer esses serviços, você não vai pedir mais para as pessoas, os novos clientes principalmente, usarem SOAP. E às vezes os velhos querem trabalhar com REST porque vai ser bem mais simples. Então, você tem o SOAP ali e desenvolver um REST em cima dele vai dar muito trabalho e que a empresa não tem tempo pra isso.

**[04:46]** Aí o que ela acaba fazendo? Ela joga ali um API Gateway conectando no SOAP. Então a API Gateway é configurada pra poder receber esse JSON ali e ela transforma aquilo pro SOAP lá. Isso aqui torna bem fácil a integração. Se você tivesse que fazer a sua interface ser REST e fazer a transformação para o SOAP, ia dar trabalho. Então, acontece muito disso. E aí, nós podemos ter esse mesmo cenário, às vezes, em XML. Aquela mesma operação lá de Create, porém em XML. Olha só como que vai ficar tudo, né? É bem mais difícil de ler o tamanho disso tudo aqui, porque eu vou trabalhar com tags e etc. E tem a parte aqui de pegar um customer também. Então, é interessante fazer essa análise. Essa nossa API, ela não está utilizando, ela não está concentrando muitas operações num endpoint só, porque ela está fazendo essa separação, mas o uso de recursos e verbos é pobre.

**[05:54]** Então a gente poderia considerar que ela está com a mãozinha levantada aqui do poço da varíola para cá. Ela está aqui meio metamorfose com o pântano. Mas se você tá no pântano, você tá mais tendendo ao nível zero do que ao nível um, tá? Pra poder a gente estabelecer essa API que eu trouxe de exemplo aqui. Mas a questão é justamente essa. Você vai encontrar, e é muito mais comum do que você imagina, tá? Eu conheço, inclusive, uma API muito grande que faz transações financeiras, que é aquele modelo ali de ter essa operação concentrada, essa carga muito grande.

**[06:46]** Eu conheço uma API financeira é justamente esse modelo aqui justamente isso aqui e tem um SOAP por trás e aí na hora que você tem uma resposta de erro, aí vem até um SOAP lá no meio o erro, você não tem como saber o que vem porque não é padronizado alguns erros estranhos que acontecem e é justamente eu não tenho maturidade então a gente acaba tendo uma API que não é REST e vai se ter problemas com o tempo porque você vai mantendo isso vai permitindo que os clientes usem e as pessoas vão se incomodar, porque justamente a gente tem que ser maduro ao trabalhar com REST.

**[07:32]** Então, e aí? Provavelmente muitos de vocês já tem a sua API. Qual o nível que você, você tá aí no pântano, né, da varíola ali cheia de problemas, às vezes você tem, você pode entrar em contato comigo também para poder falar, entra em privado, ah, estou convivendo com isso aqui, a questão é, a gente não está julgando, né, mas é uma realidade de muita gente, e isso aqui não é REST, né, você está apenas fazendo ali um Remote Procedure Call usando o HTTP no final das contas. Então, pessoal, é isso aí e até a próxima.

---

← [História do Richardson Maturity Model](../m04-niveis-de-maturidade-de-richardson/f406-m04-a01-historia-do-richardson-maturity-model.md) · [Level 1 - Resources](../m04-niveis-de-maturidade-de-richardson/f406-m04-a03-level-1-resources.md) →
