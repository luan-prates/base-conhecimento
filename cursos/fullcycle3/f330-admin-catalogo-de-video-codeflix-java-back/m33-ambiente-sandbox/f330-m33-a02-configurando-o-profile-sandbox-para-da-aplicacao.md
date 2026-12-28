---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Ambiente Sandbox"
aula: 2
titulo: "Configurando o profile sandbox para da aplicação"
duracao: "06:48"
status: transcrita
conteudo_id: 10712
video_id: "ba1da8aa-0fce-49dc-836c-04829b91ba14"
temas: []
---

# Configurando o profile sandbox para da aplicação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Ambiente Sandbox](f330-m33-ambiente-sandbox.md)

← [Introdução ao módulo](../m33-ambiente-sandbox/f330-m33-a01-introducao-ao-modulo.md) · [Atualizando o profile development para ser tudo em memória](../m33-ambiente-sandbox/f330-m33-a03-atualizando-o-profile-development-para-ser-tudo.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e bom, estamos aqui com o nosso código, então a gente vai dar procedência para criar, a gente vai criar primeiro o ambiente de sandbox, depois a gente vai ajustar o profile de development, e depois também ajustar mais ainda o ambiente de sandbox. Então vamos trabalhar no profile sandbox agora, então vamos lá, como eu falei o profile sandbox, ele é mais ou menos o que a gente tem hoje como development, que ele vai ser o profile integrado a nossa caixinha de areia, o nosso mundo aqui, então eu vou copiar ele, vou copiar e vou colar aqui, sandbox, legal, ele já vai estar com todas as dependências aqui, e a gente até pode já testar ele, então vamos fazer o seguinte, vamos vir aqui, docker docker, primeiro, deixa eu ver se o docker está de pé, beleza, docker-compose-d.env.local, então deixa eu só copiar aqui, .env.local, deixa, ah, pera aí, acho que ele está pedindo isso porque, ah tá, tem aqui uma dependência, mas, eu não vou, tem mais algum lugar que eu precise desse cara, não tem, então vamos fazer o seguinte, eu vou comentar tudo isso aqui, eu não vou executar a minha aplicação aqui, eu só quero subir o kikloke, o rabbit e o mysql, docker ps, beleza, tudo subindo, agora, se a gente vier aqui, ó, a gente tem

**[01:44]** o nosso main aqui pronto, vou editar as configurações, a gente tem variáveis de ambiente aqui, kikloke, isso aqui, não tem, a gente nem precisa, o cloud project, tá, tem algumas coisinhas aqui, eu vou, na verdade, ó, eu vou fazer o seguinte, eu vou, nem vou mudar aqui, eu vou mudar direto aqui no nosso main mesmo, no profile default vai ser o sandbox, só por enquanto, depois a gente volta para o development, e aí ele vai subir como sandbox, então vamos executar, vamos ver só, só ver o que tem aqui com o profile development, ah tá, então o development, tá, vamos ver aqui, ó, google cloud config, esse cara, na verdade, a gente vai mudar para que ele execute um qualquer profile, que não seja development e que não seja test, então vamos mudar para que não seja development e não seja test, beleza, vamos ver onde mais a gente tem aqui o development, storage config, aqui é um missing bin, a gente pode mudar esse cara para, em memory vai ser, vamos inverter aqui ó, vai tirar esse cara aqui, vamos colocar pra cá, esse carinha aqui a gente coloca

**[03:28]** aqui no de cima, e aí vamos até passar esse aqui pra cima, então esse cara aqui vai ser test e development, test development, e na verdade a gente tem dois test, test end-to-end e test integration, né, então deixa eu só ver aqui ó, active profile, test integration e test end-to-end, beleza, então development, test integration e o test end-to-end vai ser em memory, qualquer um que não seja um desses três vai cair aqui no missing bin que vai configurar o bin verdadeiro, ou seja, sandbox e production vai cair aqui, development vai cair em memory, esse cara, vamos até ver aqui ó, onde mais a gente colocou, aqui ó, o google cloud config, se não development e não test, só que na verdade é test integration e not test end-to-end, beleza, ok, então qualquer um que não for esses três carinhas

**[05:19]** ele vai cair aqui, vamos dar uma olhada aqui no que a gente tem mais de config, bom, no sandbox isso aqui tudo vai ser configurável, ok, isso aqui também, isso aqui a gente já ajustou, beleza, parece que tá 100%, vamos rodar a aplicação então aqui, vamos executar e aí em 10 ela deveria subir apontando para todos os containers que estão executando no nosso docker, vamos ficar aqui de olho no log, beleza, no active profile então ele vai cair no sandbox, conectou o mysql, create a new connection com rabbit, legal, então aparentemente nosso profile sandbox está funcionando corretamente, a gente até pode vir aqui e tentar enviar um, ele vai dar 401, não autorizado, ok, então tá funcionando corretamente, então esse é o básico do profile sandbox, já já a gente vai deixar ele mais profissional, mas já tá executando, na próxima aula a gente ajusta o development que vai ser tudo em memória e a gente continua aqui profissionalizando o nosso sandbox, então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Introdução ao módulo](../m33-ambiente-sandbox/f330-m33-a01-introducao-ao-modulo.md) · [Atualizando o profile development para ser tudo em memória](../m33-ambiente-sandbox/f330-m33-a03-atualizando-o-profile-development-para-ser-tudo.md) →
