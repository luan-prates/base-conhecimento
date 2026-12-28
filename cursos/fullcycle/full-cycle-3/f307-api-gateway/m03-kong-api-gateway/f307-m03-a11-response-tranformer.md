---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Kong API Gateway"
aula: 11
titulo: "Response tranformer"
duracao: "07:59"
status: transcrita
conteudo_id: 8396
video_id: "03d0db00-6459-4916-97fc-b5e504bc55d4"
temas: []
---

# Response tranformer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Kong API Gateway](f307-m03-kong-api-gateway.md)

← [Rate limiting ip](../m03-kong-api-gateway/f307-m03-a10-rate-limiting-ip.md) · [Consumers](../m03-kong-api-gateway/f307-m03-a12-consumers.md) →

## Transcrição

**[00:00]** Bom pessoal, na aula anterior a gente viu um pouco sobre o Head Limiting, sobre fazer uma configuração por serviço. Nessa aula a gente vai ver um pouquinho sobre como fazer modificações de header e de body. Então, o Cloning suporta duas maneiras de você fazer a transformação. Antes de ser enviado para a formula da figura que eu acho que é mais legal de a gente ver, ele suporta dois modelos de transformação. O primeiro é antes de mandar para o Upstream. Por exemplo, eu gostaria de adicionar um novo header na minha aplicação toda vez que passasse pelo Cloning e fosse para o meu Upstream. Então, eu gostaria de colocar o header, por exemplo, Request Approxied by Pong. Eu poderia colocar esse header na minha aplicação. E no Response, por exemplo, uma vez que essa requisição veio para o Upstream, eu gostaria de colocar algum header específico ou fazer alguma transformação específica.

**[01:13]** Então, vamos lá. Deixa eu pegar aqui e vou fazer a requisição. A gente vai mexer no Response Transformer, mas você poderia usar o Request Transformer também. Vamos dar uma olhada aqui. Request Transformer, Request Transformation, Cloning, Plugin. Ele tem aqui, lembrando que o plugin é versão, feito pelo Cloning, está em Transformation e suporta a nossa versão. Aqui é o Request. E aqui tem um Response que, a mesma ideia, que você conseguiu colocar, remover elementos do JSON, que você gostaria de colocar header, JSON, append. Você conseguiria fazer várias operações aqui, usando o Response e o Request. Você consegue basicamente fazer as mesmas operações, tanto no Request quanto no Response. No nosso caso, a gente vai configurar no Response, do determinado serviço. A gente vai fazer uma configuração por serviço.

**[02:15]** Então, a gente veio aqui, clicou aqui no serviço, veio aqui em Batch, eu vou querer colocar plugins, eu vou querer adicionar um novo plugin e eu vou colocar aqui, Transformation. Aí eu tenho um Request Transformation, lembra que a gente viu lá. Então, eu gostaria de remover os headers, os bytes, reanimear, fazer replace, adicionar e fazer append. No nosso caso, a gente vai usar no Response, porque é mais fácil da gente ver o resultado. Lembrando que o Request, a única diferença do Request e do Response é que o Request é antes de fazer o envio para o upstream e o Response é depois que o upstream respondeu ao Cloning API Gateway. Vamos lá, então, vamos configurar o Response Transformer. Só vamos ver lá, o meu JSON, ele tem aqui 5 chaves, Vomit Score, Away Score, Championship Match, Email e tem 10 headers. Vamos ver os Requests aí e tudo mais.

**[03:19]** A gente vai adicionar um header e vai adicionar uma chave no JSON. Lembrando que quando a gente fala no Response Transformer, é bem importante manipular o conteúdo de requisições HTTP, em geral, é uma tarefa um pouco difícil, um pouco pesada para o API Gateway, em geral. Então, quando a gente vê aqui o Response Transformer, ele já fala, fica esperto nas transformações de base, porque isso pode consumir memória e pode dar um problema. Em geral, transformações pesadas, tanto no Request quanto no Response, não são recomendadas quando a gente utiliza o API Gateway, o Micro API Gateway, aquele API Gateway já para o microserviço. Vale muito a pena ficar esperto com isso, a gente tende a querer colocar essa funcionalidade no API Gateway, mas pode ser um problema. Então, vamos tentar não mexer muito no Valid. Então, a gente vai adicionar, eu poderia remover, fazer todas as culturações, mas a gente vai adicionar um header aqui, vamos colocar aqui, API 2.bet, eu quero que venha esse header, apertei Enter aqui, beleza, e eu quero adicionar uma informação no Valid, no JSON, daí eu vou colocar essa informação, proxy.py, beleza, lembrando que eu estou fazendo,

**[05:01]** esses elementos são meramente ilustrativos, você não vai querer colocar esse atributo do JSON no seu JSON, e também esse header é meramente ilustrativo, você vai olhar o seu caso de uso aí, que é mais adequado. A gente fez a configuração por service, então eu adicionei um header proxy com o valor, desculpa, eu adicionei no JSON, um atributo proxy 2.by.cong, então vai ter um atributo proxy com o valor by.cong, e um header API 2.bet, então o header API vai vir bet, beleza, eu poderia fazer API, poderia fazer várias coisas, mas eu vou adicionar. Então, adicionei o plugin aqui, o plugin foi adicionado com sucesso, e vamos lá fazer a adicião, eu não tinha nenhum header que falava qualquer API, e eu também não tinha nenhuma informação se era proxiado ou não pelo com. Vamos dar uma olhada se funcionou, bom, o JSON funcionou, aqui, proxy.by.cong, lembra? Foi a configuração que eu fiz aqui no response.transformer, proxy.by.cong, e eu adicionei no JSON. Deu certo, hein?

**[06:12]** Vamos dar uma olhada nos headers, né? Desculpa, os headers aqui, né? Então, vamos lá, era pra ter um header API, aí o header tá aqui, né? Header API bets, né? Que é o valor que eu coloquei aqui, né? API bets, né? Então, veja como é simples, né? Você fazer a configuração de transformação, tanto no inquest, quanto no response do seu API Gauge, né? E lembrando pra gente sempre ficar ciente que isso causa algum problema, pode, em alguns casos, dar algum problema no consumo de memória do API Gauge, né? E que isso, né? Não deve ser um fator que a gente faça com bastante frequência, né?

**[06:58]** A gente não gostaria de ficar adicionando e mexendo no bar e mexendo no header dentro do API Gauge, essas transformações elas devem ser simples, né? Em geral, relacionado a infraestrutura, né? Não relacionado a negócio, né? Então, tome muito cuidado. Tenha funcionalidade, mas muito cuidado nessa configuração que possivelmente e futuramente possa dar algum problema pra você, né? Então, a gente fez a configuração disso, né? Do response transformer, a gente viu que o cong hiperlítico que a gente tem as funcionalidades de transformar a requisição, tanto antes de chegar no AppStream, quanto depois do AppStream. Fizemos isso, funcionou e no próximo vídeo a gente vai ver um pouquinho de segurança, a gente vai colocar um modelo de autenticação pra gente ver como a gente pode aplicar segurança nas nossas APIs simplesmente configurando o API Gauge. Então, até lá pessoal.

---

← [Rate limiting ip](../m03-kong-api-gateway/f307-m03-a10-rate-limiting-ip.md) · [Consumers](../m03-kong-api-gateway/f307-m03-a12-consumers.md) →
