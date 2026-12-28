---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Level 2 - HTTP Verbs"
aula: 12
titulo: "Status code 500"
duracao: "07:33"
status: transcrita
conteudo_id: 14804
video_id: "2d9f606a-616a-4b42-8ffa-8224c612a8a4"
temas: []
---

# Status code 500

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Level 2 - HTTP Verbs](f406-m06-level-2-http-verbs.md)

← [Status code 400](../m06-level-2-http-verbs/f406-m06-a11-status-code-400.md) · [Content negotiation - Content-Type](../m06-level-2-http-verbs/f406-m06-a13-content-negotiation-content-type.md) →

## Transcrição

**[00:00]** Salve dados, beleza? Continuamos a nossa saga aqui no nosso curso de REST para poder encerrar essa parte de status codes. Vamos falar dos status codes 500. Então vamos aqui para a tela. Como eu já havia dito, quando acontece um erro do servidor, que é culpa do servidor e não do cliente, nós temos essa faixa aí de 500. Nós temos o 500 como 400 como um erro mais genérico, o servidor não sabe lidar ali com um erro. O 501, às vezes você coloca uma rota prévia ali que não está gateway normalmente é utilizado por intermediários, né?

**[00:50]** Você tem ali um proxy reverso, um servidor na frente do seu server, e ele está recebendo várias solicitações, está repassando para o seu, e ele não obtém resposta, né? Então, ele acaba retornando esse erro aqui e quando o servidor não está avaliado, enfim, aí tem o gateway que está em out, quando o seu gateway, ali o seu servidor na frente não está conseguindo responder no tempo hábil, tem vários tipos de erros. Mas quase sempre a gente vai usar aqui o internal server error mesmo como a parte mais genérica. E agora ficou muito fácil a nossa aplicação, porque nós centralizamos o tratamento de erros aqui nesse midor. Então, se caso acontecer algum erro que a gente não sabe o que é, depois de tudo o que aconteceu, se ainda assim, se ainda assim eu tenho, porque se ele passou para baixo aqui é um erro, né?

**[02:00]** Então na verdade não precisa nem do if. Eu faço um res status 500, nem do if. Eu faço um res status 500, pende, internal server error, status code 500 e aí um erro inesperado aconteceu. Aqui é complicado pegar a mensagem porque às vezes o erro que aconteceu pode conter algum código SQL ou algo assim, das bibliotecas que estão manipulando a nossa aplicação, né? Então não é legal fazer isso. Eu já tenho aqui a parte para poder fazer debug, aí entraria numa outra história de como tratar erros, a gente poderia criar códigos, organizar isso de uma forma melhor, mas aí isso já é outra história, né? Mas vamos só certificar que isso aqui está ok.

**[02:49]** A gente estava testando na última aula a questão aqui de criação do Customer, né? Eu vou chegar aqui de forma genérica e colocar um erro aqui XPTO, só para ver se isso vai aparecer lá para a gente. O teste é bem simples, né? Então, eu tenho que rodar aqui mais uma vez. E aí, já vou efetuar o teste ali e... Ele deu o erro. Erro XPTO. Eu deixei de fazer alguma coisa errada aqui, né? Porque ele mostrou o erro aqui, ele vai passar por esse não é, vai passar por esse não é, vai passar por esse não é Agora por que que ele tá...

**[03:38]** Deixa eu ver se ele chegou aqui Ele deveria chegar nesse ponto vou dar de novo aqui a aplicação ele estourou o erro aqui no register a gente está poteando o erro pra cá que na hora que acontecer em register service ele vai passar esse erro aqui vamos só colocar algo aqui em cima a minha forma de debug Às vezes é exatamente essa Não estou fazendo porque é na aula Ah, já sei porquê Eu não vou poder usar aqui Está tudo certo na verdade Eu vou explicar o porquê É uma outra coisa que está acontecendo na aplicação É até bom acontecer para não acontecer com vocês.

**[04:47]** Toda vez que eu subo aqui o servidor com o Express, ele vai chamar o register lá, então ele nem cria, ele não consegue nem criar o servidor, né? Então é por conta disso. Eu tenho que usar um outro lugar, não dá para usar aqui, infelizmente. Vamos pegar então o serviço de produto. dá pra usar aqui, infelizmente. Vamos pegar então o serviço de produto. Na hora de criar aqui o produto eu posso estourar o erro. Estava bem estranho mesmo. Então vamos lá. Tem que rodar de novo aqui. Está rodando bonitinho, beleza, então vamos lá. Ele tá estourando o erro ali na criação, mas ainda assim, agora voltamos de novo ao problema, vê se ele tá chegando aqui, aí eu faço chamada novamente.

**[05:51]** Também tem o caso do produto, eu vou deixar assim, eu tenho que fazer uma mudança, não adianta tentar testar logo de cara, tudo que a gente tenta fazer sem, às vezes, pensar direito, não dá certo. Então, aqui, na hora de criar, estou fazendo esse trecho aqui, então, esse trecho vai ficar envolvido por um try-catch, e eu tenho que fazer aquele next passando o erro, senão ele não vai conseguir capturar mesmo. Então, é até importante essa questão aqui do tratamento de erros, né? Eu preciso mudar também o desenho das minhas ações conforme eu estou fazendo aqui no Express.

**[06:40]** Então, API HTTP, tá aí, ó. O erro inesperado aconteceu. Então, show de bola, a gente conseguiu fazer essa parte também. E aí, vai de cada framework, ou como você quer fazer os tratamentos específicos, aí já seria uma outra história, já seria um outro curso, a gente está focado aqui em como organizar isso pro REST daria pra poder criar outras estruturas porque senão esses ifs aqui iriam aumentar bastante fazendo com que toda hora a gente refatória esse arquivo que é muito importante ele pode quebrar a qualquer momento e aí a minha aplicação não inicia, mas aí a gente poderia usar design patterns e outros conceitos que não convêm aqui ao curso.

**[07:29]** Show de bola, pessoal. Então, vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [Status code 400](../m06-level-2-http-verbs/f406-m06-a11-status-code-400.md) · [Content negotiation - Content-Type](../m06-level-2-http-verbs/f406-m06-a13-content-negotiation-content-type.md) →
