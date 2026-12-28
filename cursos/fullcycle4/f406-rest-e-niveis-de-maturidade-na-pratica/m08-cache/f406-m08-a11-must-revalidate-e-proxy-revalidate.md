---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Cache"
aula: 11
titulo: "Must-revalidate e proxy-revalidate"
duracao: "04:54"
status: transcrita
conteudo_id: 14871
video_id: "94231697-b93d-4252-9b85-59fc0df1dacd"
temas: []
---

# Must-revalidate e proxy-revalidate

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Cache](f406-m08-cache.md)

← [No-cache e No-store](../m08-cache/f406-m08-a10-no-cache-e-no-store.md) · [Melhorando uso de cache na API Node.js](../m08-cache/f406-m08-a12-melhorando-uso-de-cache-na-api-node-js.md) →

## Transcrição

**[00:00]** Salve, beleza? Continuamos essa saga aqui no nosso curso de REST. Agora nós vamos falar sobre revalidação dessas respostas que nós podemos ter em todos os lugares. Isso é muito importante porque às vezes o browser e os intermediários, eles podem decidir continuar utilizando uma versão stale ali da resposta, uma versão obsoleta, e isso pode trazer aquelas consequências que a gente conversou lá dos problemas ao trabalhar com cache. Muitas vezes é importante que tanto o browser quanto os intermediários, quando eles perceberem que o cache está expirado, que eles não continuem utilizando esse obsoleto, que eles sejam forçados a utilizar, a revalidar e pegar a informação atualizada.

**[00:53]** Então, nós temos duas diretivas que podem ser adicionadas ali no cache control e elas são usadas somente na resposta, tá? Então tem o must revalidate e o prox revalidate. Para situações que eu quero apenas forçar que o prox, no caso ali o Nginx, faça a revalidação, eu passo ele no meu cache control. Então pegando um exemplo aqui eu poderia colocar, a gente vai colocar tudo como vírgula, né? Coloco o prox revalidate. Então, isso aqui vai fazer com que somente o Nginx seja forçado a revalidar, mas se o browser quiser continuar utilizando versão obsoleta, ele consegue. Então, isso aqui serve em situações que você queira garantir que os seus intermediários, quando expirar, eles batam aqui na API novamente.

**[01:49]** Mas tem o comportamento que é forçar todo mundo a revalidar, que é o must revalidate. Então, ao fazer isso, isso aqui vai forçar com que o Nginx, o browser e outros intermediários também que possam estar fazendo o cache, todo mundo, quando expirar, ele vai fazer a chamada novamente. E aí, claro, tudo isso aqui combinado com o e-tag, nós temos uma otimização mesmo quando eu estou revalidando o cache, porque mesmo que eu estou revalidando, eu posso ter o if non-met lá no Nginx, né, para poder fazer já a verificação e nem bater na minha API. E tenho já essa verificação no próprio Express, ou teria na minha própria API REST construída com a linguagem que eu quisesse.

**[02:42]** API REST construída com a linguagem que eu quisesse, então percebe que mesmo que o meu cache passou o tempo, ele pode não ter mudado ainda e eu consigo fazer essa revalidação, então esse must revalidate aqui, ele é muito utilizado para justamente garantir, olha, não fica usando, eu não preciso usar ele sempre, mas para justamente forçar que eu reuse tá, e esse comportamento de reusar para justamente forçar que eu reuse. Esse comportamento de reusar ou não, isso depende também da ferramenta que você está fazendo. Normalmente o browser é uma ferramenta que, quando ele vê que expirou, ele vai tender a fazer a chamada para poder fazer o fresh ali do cache e não usar o stale, tá? Então, isso também é muito importante.

**[03:30]** No final das contas, para a gente poder ter um bom cache, é você entender o contexto dos seus dados e fazer ali as combinações do max age, se é public, se é private com must validate ou proxy validate, mas o que eu esqueci aqui também, além disso, do no store, no cache, enfim, é fazer todas essas combinações aí para que você faça um vocabulário mais rebuscado e otimize as suas chamadas. E aqui, antes da gente fazer a versão final da nossa API, vem a provocação. Você já teve algum tipo de implementação na sua API que provavelmente você já desenvolveu?

**[04:16]** Talvez esse que é um dos detalhes que está faltando para poder fazer a sua otimização? Pois é. Muitas vezes o que falta é a gente ter esse conhecimento da base, né? Muitas vezes as coisas da base é que vão resolver os nossos problemas e às vezes a gente fica procurando coisas em outros lugares. É o que eu falei lá no começo do curso. Você chegou nesse ponto aqui, você já abriu, já expandiu a sua cabeça pra web e pro REST de uma outra maneira que você não imaginaria show de bola, então na próxima aula nós vamos ter a versão final para a gente poder fechar a nossa API REST é isso aí e até a próxima

---

← [No-cache e No-store](../m08-cache/f406-m08-a10-no-cache-e-no-store.md) · [Melhorando uso de cache na API Node.js](../m08-cache/f406-m08-a12-melhorando-uso-de-cache-na-api-node-js.md) →
