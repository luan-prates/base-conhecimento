---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Keycloak"
aula: 4
titulo: "Instalar e configurar package de guard o keycloak"
duracao: "04:52"
status: transcrita
conteudo_id: 9583
video_id: "2e818191-071c-4c79-94c9-50266d6a9330"
temas: []
---

# Instalar e configurar package de guard o keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Keycloak](f338-m38-keycloak.md)

← [Usuários e chaves do keycloak](../m38-keycloak/f338-m38-a03-usuarios-e-chaves-do-keycloak.md) · [Definir guards de autenticação de api no laravel](../m38-keycloak/f338-m38-a05-definir-guards-de-autenticacao-de-api-no-laravel.md) →

## Transcrição

**[00:00]** Então agora que a gente já tem o nosso Kikloker rodando ali bonitinho, a gente já criou todo o usuário, todas as questões de permissão já foi falado ali. Então o que é o nosso próximo passo agora? É criar o nosso guard pra garantir que este token que chegou pra gente, ele é um token válido. Ou seja, o usuário fez a autenticação lá no frontend, ele armazenou este token e quando ele for bater no nosso pé quente ele manda este token pra gente na request. Então a gente valida se este token é válido ou não. Então, um ponto importante aqui, por que a gente está fazendo desta forma? Nós temos a nossa chave pública salvada neste nosso microserviço e então quando este token chegar, baseado nesta nossa chave pública, a gente vai garantir que este token foi gerado pela chave privada. A gente vai conseguir validar esta request.

**[00:45]** Então basicamente este é o processo. Com isso a gente não precisa, eu até poderia fazer isso, só que imagina, cada request é o nosso microserviço aqui. Eu pego esta request, pego este token que chegou, mando para o microserviço que é o nosso eCloak, ou seja, mando lá para o eCloak e o eCloak fala, não, este token é válido, beleza. Aí a gente vai e simplesmente libera o que tiver que liberar. Agora com este processo, trabalhando com chave pública e privada, tendo a chave pública neste microserviço, a gente evita esta dupla latência. Então chegou a regressão, eu valido se o token bate, foi gerada realmente por aquela chave privada, beleza. Bateu, deixa passar. Ou seja, o nosso papel agora é isso. Então para isso a gente vai criar um guard. Eu poderia criar este guard manualmente, mas existe este package, embora ele é um package com poucos commits, que é meio arriscado quando você utiliza um package assim, mas a gente pode também, caso queira, é relativamente fácil, criar um guard customizado.

**[01:38]** Então veja que é algo simples. Talvez depois eu mostre como um bônus deste curso, enfim, como criar este guard. Então o que eu vou fazer? Para facilitar o nosso lado aqui, por hora a gente vai simplesmente utilizar este package. Então ele fala quais são os requerimentos dele, mostra um pouco do fluxo de autenticação, que é o que a gente vai fazer basicamente, e aqui nós vamos ter a instalação dele. Aqui o comando, rolar nosso projeto, o .j, instala ele aqui. Próximo passo. A gente tem que fazer esta nossa publicação. Eu já vou explicar essas configurações, embora aqui está bem explicadinho, bem fácil de entender. Feito a instalação, beleza.

**[02:24]** E vamos publicar aqui. Veja que publicou o nosso config keycloak. Vamos abrir este arquivo de configuração para entender ele. Ele é bem importante. Então aqui em config temos o nosso keycloak. Aqui temos a informação mais importante de todas. Então este helm public key. Ele vai pegar esta variável de ambiente, keycloak helm public key. Eu tenho que criar esta variável de ambiente lá no src.env. Deixa eu criar aqui. Primeiramente o nosso .env.example. O que ele vai ter? Neste cara aqui? Basicamente aquela chave pública. Vamos ver agora o nosso .env. E armazena a chave pública, ou seja, a chave pública do nosso helm nele. Lembrando, como eu disse, eu não preciso colocar aquelas informações. Está sendo um tracinho.

**[03:09]** Begin public key. E lá é barra N. Está sendo um tracinho, um tracinho, cinco vezes. No caso, end public key. Eu não preciso colocar isso, porque este package aqui já faz isso. Mas dependendo se você for fazer o guard manualmente, teria que fazer aquelas questões que eu já falei. Feita esta ressalva, feita esta constelação. O que mais a gente tem aqui? Vou fechar para fazer mais leitura. Ele pergunta, load user from database? No caso, a gente nem tem um database de usuário. Ou seja, eu não estou trabalhando com uma tabela de usuários. Então, esta informação eu posso passar para a falsa. Vai para a falsa direto. Poderia jogar aqui também na variável de ambiente lá no nosso arquivo .env. Fica para o critério fazer isso. Estas outras opções estão bem documentadas também.

**[03:54]** Para a gente pegar aqui um método customizado para recuperar o usuário, para definir o provável de usuário, enfim. E outra que a gente vai precisar também para evitar problemas, é esta aqui, ignore resources validation. Se eu deixar aqui como falsa, ele vai tentar, no momento em que a gente receber o token, validar isso. Ou seja, validar os resources de acesso do usuário. Então, vai dar uma série de problemas. O que você vai fazer? Passa a patrulha. Apenas isso. E caso você queira saber mais sobre o que é isto aqui, eu vou explicar quando chegar na hora. Mas, basicamente, são os resources que recebe ali e eu vou mostrar depois quando realizar o payload do nosso token. Então, beleza. Passo isso para falsa. São estas configurações que a gente precisa. E é isso. Então, o package está instalado.

**[04:40]** Ele está devidamente configurado. No nosso .env aqui tem a variável que ele precisa. E é isso que a gente precisa para utilizar este package aqui. Então, é isso aí. E bora para a nossa próxima aula.

---

← [Usuários e chaves do keycloak](../m38-keycloak/f338-m38-a03-usuarios-e-chaves-do-keycloak.md) · [Definir guards de autenticação de api no laravel](../m38-keycloak/f338-m38-a05-definir-guards-de-autenticacao-de-api-no-laravel.md) →
