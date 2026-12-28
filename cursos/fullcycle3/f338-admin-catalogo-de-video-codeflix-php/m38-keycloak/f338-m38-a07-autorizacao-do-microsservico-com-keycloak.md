---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Keycloak"
aula: 7
titulo: "Autorização do microsservico com keycloak"
duracao: "06:42"
status: transcrita
conteudo_id: 9586
video_id: "cd7639b9-1796-4d29-9ea9-2c49b447d3de"
temas: []
---

# Autorização do microsservico com keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Keycloak](f338-m38-keycloak.md)

← [Autenticação da api com keycloak](../m38-keycloak/f338-m38-a06-autenticacao-da-api-com-keycloak.md) · [Desabilitar middlewares nos testes e2e](../m38-keycloak/f338-m38-a08-desabilitar-middlewares-nos-testes-e2e.md) →

## Transcrição

**[00:00]** Então o que a gente vai fazer agora? A gente já conseguiu garantir que somente o usuário autenticado tenha acesso ao nosso microserviço, agora a gente vai fazer também todo o papel de autorização, verificar se ele realmente pode fazer essa operação dentro deste microserviço. Então vamos lá, a gente já sabe o que o usuário tem, agora o nosso papel é simplesmente garantir isso. Então vou vir aqui na nossa rota, vou por enquanto fizer na rota mesmo, take routes, API, nós temos a nossa rota aqui de teste. Como que eu recupero então o token? Basicamente, você pode utilizar aqui a passagem original, nela você pega o token, se eu pegar aqui o user, eu consigo pegar o user, só que o user não vai ter nenhuma informação porque a gente não tem usuário no banco de dados, se eu tivesse usuário no banco de dados, ele já tornaria o usuário para gente todo bonitinho. No caso aqui eu vou pegar o token, só que ele me dá todo o payload do token. Só para mostrar aqui, vou dar um dd nessa informação para a gente ver o que nós temos, beleza? Vou botar aqui o nosso postman, vou tentar restar aqui de novo e vamos ver. Aqui o nosso preview e está aqui o token, então veja que ele me deu o token aqui no formato string. Então como ele deu esse cara aqui no formato string, eu posso simplesmente fazer aqui um JSON decode. JSON decode. Vou decodificar esse token, e agora o token foi expirado, mas tem um ponto bem importante também, porque o timeout desse nosso token que gera aquilo está bem curto. Você pode mudar essas configurações aqui, você pode vir aqui no seu próprio keycloak, no seu helm, pode vir aqui em tokens e mudar aqui o lifetime dele. Enfim, vou botar aqui. O que eu vou fazer para facilitar aqui, para

**[01:45]** evitar mudar as configurações etc? Vou autenticar de novo. Autentico de novo, lembrando também que quando você autentica, você pode vir aqui no seu próprio keycloak, por isso é bem interessante você brincar com isso. Vamos ver aqui as sessões. A gente gerou duas sessões, porque eu autentiquei duas vezes. Você pode usar o logout das sessões, ver as informações, qual o browser foi aberto, de onde foi aberto, informações de IP, enfim, tem tudo aqui. Pode ver as sessões, está aqui o IP, enfim, quem foi o usuário. Aqui nós temos o nosso payload. Ainda não tem o payload, então eu vou autenticar de novo. Também autenticando três vezes, não tem problema. Pega o nosso token válido, está válido por enquanto, acho que no river é essa request, e voilá. Veja, está bonitinho aqui o nosso token, maravilha. Então, o que eu vou fazer? Eu vou armazenar isso aqui, já que é o payload, temos aqui o nosso payload. Veja que no payload nós temos todas as informações que eu preciso. Então, nós temos o nosso Helm Access, então eu vou armazenar esse novo variável. Helm Access, passar por aqui, recebe o nosso payload, Helm Access, lembrando que talvez pode não ver essa informação, então a gente utiliza aqui o nosso NoSQL Operator. Do nosso Helm Access, a gente pode pegar aqui o nosso rows, pegamos aqui o nosso rows, pegamos o nosso Helm Access, lembrando que pode ser nulo, então logo, como se aqui retorne um array, em vez de ser um array de tokens, como se fosse um array, e não tiver

**[03:28]** nada, se isso aqui for nulo, alguma coisa do tipo, ou for um array vazio, então a gente tem um array vazio aqui, para evitar isso. Vou botar um dd só para a gente ver todos este usuário, venho neste token, perfeito. E agora como que eu valido então? Para verificar se o usuário tem essa permissão aqui, o admin catálogo, eu faço simplesmente um array, vou botar bem bugadão aqui, verifico se o usuário tem essa permissão, ou seja, tem esse papel, marque de essa variável, pass, true, perfeito, retorna um true, falso, retorna um true, maravilha! Então esse é o que a gente precisa, basicamente é isso, a gente extraiu isso aqui do nosso payload, fiz manual, porque esse package infelizmente ainda não oferece isso, então uma vez que a gente fez isso, ver se ainda dá tempo, ainda dá tempo, o que eu vou fazer? Eu posso criar aqui um gate para isso, vou vir aqui dentro de app, providers, temos aqui o nosso office provider, e aqui dentro de boot, eu vou então criar um novo gate. Qual que vai ser o nome desse gate aqui? Vou chamar ele de admin catálogo, pode ser qualquer nome, vou passar uma função de callback, nessa função de callback se

**[05:10]** eu passar aqui um usuário, ele já estaria para mim o usuário autenticado, como eu não preciso da informação do usuário, então eu não vou passar nada. Vou recortar isso daqui, vou trazer aqui para o nosso gate, onde que deve ser, corta a nossa pass, off, eu pego o nosso access, payload, e aqui no final simplesmente retorne. Retornar true ou falso para indicar se o usuário que eu estou verificando aqui, o usuário autenticado, tem essa permissão ou não, mas tem este true ou não. Apenas isso, defini o nosso gate, e como que eu utilizo ele então? Eu só vou mandar um sucesso. Para mim utilizar esse cara então, aqui nesse array, eu vou passar uma outra verificação, que é o nosso cam, e o nome do gate que eu acabei de criar, que chama admin catálogo, então estou verificando que não só o autenticado, ou seja, precisa estar autenticado, mas também precisa ter a permissão admin catálogo. Então basicamente é isso, bem simples. Volto aqui, retorno um sucesso, porque esse usuário tem a permissão para fazer isso. A convolução de casca que eu deixo, cria um novo usuário, faz o processo de autenticação por ele, mas esse usuário você não coloca essa permissão, você vai ver, vai dar certinho, ou seja, esse usuário mesmo ele estando autenticado, ele não vai conseguir acessar o nosso microserviço.

**[06:32]** É um ponto bem importante, porque a gente fez o processo de autenticação, evitando a dupla latência, e o processo de autorização. Então é isso aí, e bora para as nossas próximas aulas.

---

← [Autenticação da api com keycloak](../m38-keycloak/f338-m38-a06-autenticacao-da-api-com-keycloak.md) · [Desabilitar middlewares nos testes e2e](../m38-keycloak/f338-m38-a08-desabilitar-middlewares-nos-testes-e2e.md) →
