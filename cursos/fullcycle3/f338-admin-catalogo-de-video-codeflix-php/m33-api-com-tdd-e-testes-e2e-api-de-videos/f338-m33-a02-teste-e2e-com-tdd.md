---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 2
titulo: "Teste e2e com tdd"
duracao: "04:08"
status: transcrita
conteudo_id: 9060
video_id: "8247614d-1604-4f14-bcef-23c3d53cfd3b"
temas: []
---

# Teste e2e com tdd

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Boas-vindas ao módulo de testes ponta a ponta da api de vídeos](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a01-boas-vindas-ao-modulo-de-testes-ponta-a-ponta-da.md) · [Teste e2e com tdd etapas red green e refactoring](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a03-teste-e2e-com-tdd-etapas-red-green-e-refactoring.md) →

## Transcrição

**[00:00]** Então nessa reta final agora do nosso projeto, o que nós vamos fazer? A gente vai fazer o nosso teste. A primeira coisa que eu vou fazer é criar o teste. Mesmo não tendo os endpoints, mesmo não tendo o controller pronto ainda, vamos criar o nosso teste. Abri aqui o meu terminal, o meu bash, você pode vir aqui, PHP, Python, make, dois pontos, teste, nossos testes de API tá dentro de API, da página API, e eu vou chamar esse cara aqui de vídeo API com sufixo teste. Nunca esqueça o sufixo teste. Clico no diretor certo, tornei de testes, feature API e tá aqui o nosso vídeo API teste. Assim como foi a dinâmica dos outros testes, a gente pode seguir a mesma dinâmica, obviamente que a gente pode melhorar algumas coisas ou outras, sempre é interessante a gente melhorar, mas o que é que eu vou fazer?

**[00:51]** Eu poderia deixar nossas rotas com nomes, embora nomes pra APIs é meio estranho, rotas pra APIs, mas com a dinâmica possível, é interessante também porque facilitaria aqui pra mim colocar simplesmente nome, depois se eu mudo os endpoints tá tranquilo, mas a ideia é, por exemplo, se eu mudo algo, é que ele quebra os meus testes, então por isso eu particularmente prefiro setar fisicamente, não fisicamente, eu prefiro setar fixamente os nossos endpoints, então eu clico aqui, shortcut, endpoint, qual que é o endpoint desse cara aqui? Parra API, vídeos, então esse é o endpoint dessa API, assim como a gente fez aqui, por exemplo, genres etc, é a dinâmica que eu vou seguir a mesma. O primeiro teste que a gente pode fazer, esse que obviamente vai falhar, vai ser justamente quando eu tento recuperar sem ter nada no banco, ou seja, que eu não tenho nada no banco, porque toda vez que eu auto-teste, a gente até essa configuração aqui dentro do nosso testcase, ele faz o refresh database, então a gente tem sempre as tabelas zeradas. Então se eu tento fazer aqui um request JSON para o nosso endpoint, que nem existe ainda, endpoint, o retorno aqui, esse response, vai ser com o status code de 404, então eu pego o nosso response, response polarável, o status code vai ser HTTP, 4 font, uns pés a mais, font, que é justamente um 404, então esse é o status code, então aqui já está ok. Na

**[02:32]** realidade, não que está ok, eu estou fazendo errado ainda, porque vai dar 404 realmente, porque esse endpoint não existe, mas o meu teste aqui, ele é para testar empty, ou seja, eu estou testando a questão de vídeos empty, vou colocar teste vídeos empty, porque estaria colocando contextos desnecessários, um dos recursos, um dos princípios do OpenCode, aqui vai passar, porque esse endpoint realmente não existe, então vai dar um 404 e está ok. Passou, mas não deveria, porque esse endpoint nem existe. Então, o status code que eu preciso aqui, na realidade, é um ok. Funcionou agora? Vai falhar, e tem que falhar mesmo. Essa é a dinâmica de teste, não tem que falhar. Por que? Porque esse endpoint nem existe. Mesmo que eu venha aqui agora e crie esse endpoint, então aqui dentro de routes, routes, API, vou criar aqui o nosso endpoint, aqui é o nosso route, eu vou criar aqui um API resource, o endpoint é vídeos, e o controller nem existe ainda, que vai ser um vídeo-controller. Esse vídeo-controller nem existe, eu defini o name space dele aqui, e, obviamente, agora vai dar um erro, porque esse cara não existe. Mas, essa é a dinâmica de teste, então a gente continua fazendo nosso teste aqui na próxima aula. Se você roda agora, vai ter um erro de implementação, é um erro do teste em si. Veja que tem um erro de implementação.

---

← [Boas-vindas ao módulo de testes ponta a ponta da api de vídeos](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a01-boas-vindas-ao-modulo-de-testes-ponta-a-ponta-da.md) · [Teste e2e com tdd etapas red green e refactoring](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a03-teste-e2e-com-tdd-etapas-red-green-e-refactoring.md) →
