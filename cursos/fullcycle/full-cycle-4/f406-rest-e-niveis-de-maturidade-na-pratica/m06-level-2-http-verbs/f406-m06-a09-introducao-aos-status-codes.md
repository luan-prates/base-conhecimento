---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Level 2 - HTTP Verbs"
aula: 9
titulo: "Introdução aos status codes"
duracao: "04:34"
status: transcrita
conteudo_id: 14801
video_id: "73dc8023-a143-4197-8434-f367006eb477"
temas: []
---

# Introdução aos status codes

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Level 2 - HTTP Verbs](f406-m06-level-2-http-verbs.md)

← [Padronização das respostas da API](../m06-level-2-http-verbs/f406-m06-a08-padronizacao-das-respostas-da-api.md) · [Status code 200](../m06-level-2-http-verbs/f406-m06-a10-status-code-200.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continua a nossa saga aqui no nosso curso de REST. Agora nós vamos falar sobre status codes, e é outro assunto que é muito subestimado em APIs. Na verdade, nós como desenvolvedores subestimamos demais, porque a gente dá mais valor ao retorno, à representação do retorno, e óbvio que ele tem que ser bom, como a gente fez a padronização na última aula, criamos uma maneira ali para não ficar rateando, né? Tem que ficar fazendo o 2JSON. Mas o status code, ele é essencial para essa comunicação de HTTP, porque é ele e não a sua representação que diz qual é o tipo da resposta representando o resultado do que aconteceu no servidor. A sua resposta é apenas uma informação adicional para ter um contexto do que aconteceu. Então, se você quer ter uma API no nível 2, é necessário também trabalhar com os status codes e não só trabalhar com eles, mas trabalhar de forma correta, porque existe muita confusão às vezes em qual status code utilizar, a gente vai ver principalmente ali no not found tem gente que retorna um 200, está errado isso, enfim então, eu trouxe aqui a documentação dos status codes que está lá no site da Mozilla, que é bem fácil de olhar, nós temos essas categorias aqui de status code, nós temos essas categorias aqui de status code.

**[01:26]** Nós temos status codes que começam de 100 e vão até ali a 599. Então nós temos a faixa deles que representa o que o seu servidor está querendo retornar como resposta. Às vezes o seu servidor vai apenas retornar uma informação, ela não é um resultado de um processamento, por exemplo vai trafegar um arquivo grande aí pela rede e pode ser ineficiente. Quando o servidor processa algo com sucesso, nós temos a casa dos 200, mas nós temos várias formas de representar esse sucesso.

**[02:18]** Quando eu acessei alguma coisa e a URL mudou ou eu preciso redirecionar o usuário, a gente retorna ali os status codes da casa de 300. Significa que a gente tem todos esses status codes aqui, mas já é criada essa faixa para que novos status codes que vão surgindo, eles entrem ali nessa categoria. Se caso eu enviar um dado para a API e eu como cliente estou enviando um JSON inválido ou os dados ali inválidos na hora de criar um produto, a responsabilidade do erro é minha. Então nós usamos o status code da casa 400 para frente. Aí tem vários também. E se caso aconteceu um erro no servidor que não é culpa do cliente vamos supor, o servidor tentou conectar com o banco de dados, não conseguiu, ele não processou a solicitação, ele vai e retorna lá um erro.

**[03:11]** O servidor está sobrecarregado, não consegue processar a solicitação, também retorna um erro ali todos da casa de 500. Então, se tem uma API que quer estar no nível 2, nós temos que trabalhar muito bem com esses status codes. Muitas vezes a resposta que você está retornando, consulte para ver se não tem um outro status code que é mais adequado. Isso muda totalmente a jogada porque quem está recebendo vai ver que o contexto ali é totalmente diferente. Vai ver que a API tem uma linguagem muito mais sofisticada para representar aquele estado. Então, é tudo isso que a gente está usando. A resposta muito bem feita, são os status codes, depois vão vir os media types, para que a gente tenha uma linguagem com muitas possibilidades para representar cada vez melhor essa comunicação.

**[04:07]** Quanto mais elementos que eu utilizo, melhor vai ser essa comunicação com a minha API. Então, a gente vai fazer a implementação disso. Nós vamos nos concentrar ali principalmente no 200, no 400 e no 500, pra que a gente tenha essa parte resolvida aí da nossa API. Então, pessoal, é isso aí e até a próxima.

---

← [Padronização das respostas da API](../m06-level-2-http-verbs/f406-m06-a08-padronizacao-das-respostas-da-api.md) · [Status code 200](../m06-level-2-http-verbs/f406-m06-a10-status-code-200.md) →
