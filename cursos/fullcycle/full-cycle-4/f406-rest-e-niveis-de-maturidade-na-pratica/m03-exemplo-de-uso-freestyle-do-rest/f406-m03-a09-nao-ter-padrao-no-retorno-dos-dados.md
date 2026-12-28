---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Exemplo de uso freestyle do REST"
aula: 9
titulo: "Não ter padrão no retorno dos dados"
duracao: "03:52"
status: transcrita
conteudo_id: 14747
video_id: "5efa0eea-16c5-455b-aa96-a9ae02814011"
temas: []
---

# Não ter padrão no retorno dos dados

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Exemplo de uso freestyle do REST](f406-m03-exemplo-de-uso-freestyle-do-rest.md)

← [Difícil de cachear](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a08-dificil-de-cachear.md) · [História do Richardson Maturity Model](../m04-niveis-de-maturidade-de-richardson/f406-m04-a01-historia-do-richardson-maturity-model.md) →

## Transcrição

**[00:00]** Salve, belezas? Continuamos aqui a nossa API Freestyle no nosso curso de REST. Vamos falar sobre um assunto que pode ser muito menosprezado. Só cuspir um JSON e está bom. E não é assim. Quando eu estou acessando alguma coisa aqui da minha API, ela precisa ter um retorno padronizado. Quando tem erro, eu preciso ter uma mensagem que é robusta que deixe claro o que está acontecendo na hora que eu estou retornando o sucesso preciso de ter de fato um padrão esperado, tanto quando eu vou lidar com coleções, quanto com um retorno só, se eu fizer aqui o login, retorna ali o token se eu enviar credenciais inválidas ele não está retornando o JSON. Isso aqui já é uma negligência enorme, né?

**[00:47]** Então, eu estou trabalhando bem com os media types, mas vamos pegar aqui o caso da order, né? Se eu chegar e cadastrar um customer, depois cadastrar categoria, até que não é obrigatório, vamos criar um produto do produto a gente tem que criar um item do carrinho aí eu tenho que pegar o cookie e jogar lá só pro order pra gente poder criar a nossa order. Então aqui na order está retornando o order com o payment, a gente não tem um padrão, não tem uma diversificação, é apenas cuspindo os dados se vira aí, é justamente isso, nós precisamos de ter um padrão mais confiável.

**[01:46]** Nesse tipo de situação, a qualquer momento, esse order pode sumir, e aí o payment fica dentro dele. Qualquer momento que eu estiver acessando essa API, pode vir qualquer coisa. Quando eu não tenho padrão, as coisas vão fazendo aquela metamorfose. Isso é horrível, tanto para o front-end, pro seu cliente. Se você tiver uma API pública então, poxa, você vai ter uma baita de uma impressão ruim. E as pessoas, se você colocou na sua documentação lá assim, eu tenho uma API REST, e você tem um retorno desse aqui, talvez você tinha olhado antes e achado que isso aqui tá ok, isso aqui não tá ok. Isso aqui tinha olhado antes e achado que isso aqui está ok, isso aqui não está ok, isso aqui precisa melhorar, eu preciso de ter um padrão. Não estou falando que a gente não poderia ter a order e o payment, mas porque eu tenho a order e o payment dessa forma, mas quando eu quero listar, por exemplo, os produtos aqui, eu tenho que tirar, deixa eu tirar essa parte aqui da consulta, inclusive eu até deixei aquele user ID ali como referência que eu tinha explicado.

**[02:53]** Aí aqui eu tenho o product com o total, então significa que se eu for lá em categories, eu vou ter categories com total, às vezes eu posso ter um formato totalmente diferente, tem a paginação ainda, imagina cada endpoint aqui tendo um padrão totalmente diferente. Isso é muito complicado. Fora a questão aqui dos erros, que uma hora vem um JSON com a mensagem com um erro, num 200. Às vezes pode vir uma mensagem, pode vir um formato diferente do erro que está acontecendo. Nós precisamos de uma padronização. Esse é o ponto. Também nós vamos atacar isso durante as próximas aulas. Maravilha, pessoal. Então, vendo esses problemas, já está claro determinadas mudanças que têm que acontecer.

**[03:40]** Agora nós vamos pegar os níveis de maturidade do Richardson e ir implementando até chegar a glória do REST, então vamos continuar nossa saga, é isso aí e até a próxima

---

← [Difícil de cachear](../m03-exemplo-de-uso-freestyle-do-rest/f406-m03-a08-dificil-de-cachear.md) · [História do Richardson Maturity Model](../m04-niveis-de-maturidade-de-richardson/f406-m04-a01-historia-do-richardson-maturity-model.md) →
