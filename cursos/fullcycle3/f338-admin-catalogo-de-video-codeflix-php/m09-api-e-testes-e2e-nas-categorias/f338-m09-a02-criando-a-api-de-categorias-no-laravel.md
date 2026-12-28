---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API e testes e2e nas categorias"
aula: 2
titulo: "Criando a api de categorias no laravel"
duracao: "05:54"
status: transcrita
conteudo_id: 7854
video_id: "0d99936c-84a9-47cf-9b93-81498618824d"
temas: []
---

# Criando a api de categorias no laravel

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API e testes e2e nas categorias](f338-m09-api-e-testes-e2e-nas-categorias.md)

← [Boas vindas ao módulo](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a01-boas-vindas-ao-modulo.md) · [Começando com os testes e2e no laravel](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a03-comecando-com-os-testes-e2e-no-laravel.md) →

## Transcrição

**[00:00]** Primeira coisa que nós vamos fazer então no nosso projeto, vamos agora enfiar a API nele, ou seja, a comunicação do nosso projeto, ele poderia ser através de um CLI, ele poderia ser um web, enfim, mas vai ser através de um API REST. Então a primeira coisa que a gente tem que fazer é declarar as nossas rotas, mas antes de declarar as rotas em si, eu te convido aqui no terminal, com CTRL J, nós dou o comando php types route list, para listar todas as rotas, veja que a gente tem apenas umas rotas de pool, contando com a rota barra, ok, então nós temos apenas essas rotas. Agora o que nós vamos fazer, a gente vai vir aqui dentro de routes, como é um projeto web, no caso API, a gente declara as nossas rotas aqui dentro, eu posso até remover essa rota de pool, deixar que não saia aqui bem ninho, removo essa request que a gente não vai utilizar ela, deixo aqui apenas o import do nosso route.

**[00:58]** Ok, a gente declara a nossa rota aqui para a listagem, no caso, dos endpoints do nosso API de categorias. Eu vou mostrar aqui as configurações, é importante caso você não saiba o que é isso, ficar claro, vamos olhar aqui dentro de apps, provide, how to search provider, é nesse provider aqui que a gente declara todas as rotas do nosso projeto. Temos aqui as nossas rotas web, se você quiser até remover esse cara daqui, normalmente eu removo e tiro esse prefixo aqui, esse prefixo na rota, porque por depool, as nossas rotas de API, vai ter o prefixo API, é singular o trabalho, e vai utilizar o arquivo de rotas routes API, que é justamente esse API.php, e como o nosso projeto não vai ter web, você até pode remover esse cara daqui.

**[01:48]** Eu vou deixar ele aqui, porque não vai trabalhar em nada a gente, mas é importante que você saiba que nesse nível de customização, eu quero remover meu barra API ali, pode remover esse prefixo, eu não quero trabalhar com esse web, já que eu não tenho web. Normalmente eu até deleto esse arquivo aqui, quando o meu projeto é simplesmente API Refresh, mas eu vou deixar aqui simplesmente para a gente não perder aquele rota barra ali, embora não muda nada, porque eu perdi obviamente essa rota barra lá no nosso API.php, e fazer um response para dizer que a API está ok, fazer um health check, enfim. Outro ponto importante também, por default o larval tem mecanismos, middles de segurança que aplica por default na rota de API, então veja que tem esse cara aqui, é o rate limit, é justamente para alimentar a quantidade de acessos, ou seja, a quantidade de requisições pelo mesmo usuário, então veja que ele pega o usuário que está autenticado, ou o IP do usuário, então ele verifica, se esse IP fez muitas requisições em menos de um minuto, ou seja, mais de 60 requisições em menos de um minuto, ele vai bloquear esse usuário por um determinado tempo, então já tem middles de segurança para aplicar isso por default no próprio arquivo, então ele valida isso, ponto bem importante.

**[03:01]** Qualquer framework digno ele já traz isso pronto para a gente, é que você não precisa mudar nada e já está ok. Estão feitas essas configurações, vamos declarar aqui nossa rota, vou declarar uma rota barra, para quando, por exemplo, bater no nosso URL do nosso projeto, barra API, ali a gente tem um health check, só para saber se essa API está respondendo, se está tudo ok. Declara como get, rota barra, aqui eu passo uma função callback, aqui eu simplesmente faço um return, response, JSON, o IDFU status code vai ser 200, aqui eu vou passar um array para indicar, por exemplo, messages, success, obedição success, ok, tanto faz, só para saber que quando bato nessa endpoint que barra está respondendo, ok.

**[03:52]** E agora a gente declara a nossa rota, efetivamente a nossa rota para responder o nosso recurso, o nosso resource de categorias. Vamos utilizar um route, para rotas de API eu vou declarar uma por uma, ou seja, um para listagem, outro para listagem de uma única categoria, outro para cadastro, outro para edição, para deletar, coisas do tipo. Mas, obviamente, a gente vai utilizar o que o Laro já dispõe para a gente, o nosso API resources, que é isso daqui, API resources, então basta simplesmente passar o nome do resource, ou seja, qual que é o recurso que a gente está lidando aqui, no caso, categorias, categorias, que é a pluralização da nossa rota, e só isso. E aqui eu passo o nome do controller, agora o que eu passo é o nosso categor controller, não precisa fazer mais nada, ele já declara todas as rotas de API REST para este cara daqui.

**[04:45]** Eu só vou importar assim, para ver o que está mais em fruto dos nossos próximos imports. Agora se eu boto no nosso terminal, e roto novamente o nosso XAML Outlist, veja que tem todas as rotas aqui para gestão das categorias. Veja o GET para listagem das categorias, o POST para cadastrar, este aqui para listar uma categoria em específico, este daqui para alterar, este daqui para deletar, e está pronto, só isso. E a partir de agora, o que a gente pode fazer? Eu já tenho a nossa API, ou seja, a nossa rota de API aqui, que já bate no nosso controller, nosso controller está teoricamente ok, tem alguns bugzinhos que eu vou mostrar, e agora fazer o teste indie to end, obviamente agora você já pode pegar aquele seu ARL, abrir no Postman, no Insonia, ou até mesmo no Westcode, a inscrição que tem para ele aqui, e fazer os testes.

**[05:34]** Aí fica seu critério, mas eu te convido a não fazer o teste visual pelo menos não por enquanto, a gente tem a ansiedade de fazer assim, mas aguenta um pouco mais e vamos fazer pelos nossos testes. Então é isso aí, nossa API está pronta, e agora é correção de bugs, testes, e finalizar. Vambora!

---

← [Boas vindas ao módulo](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a01-boas-vindas-ao-modulo.md) · [Começando com os testes e2e no laravel](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a03-comecando-com-os-testes-e2e-no-laravel.md) →
