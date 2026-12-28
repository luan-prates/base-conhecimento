---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 16
titulo: "Implementando o endpoint de listagem de categoria"
duracao: "04:16"
status: transcrita
conteudo_id: 8566
video_id: "f96e7614-f2bf-4e67-a034-8944d3c2b146"
temas: []
---

# Implementando o endpoint de listagem de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Testes integrados do endpoint de listagem de categoria](../m08-api-de-categoria/f330-m08-a15-testes-integrados-do-endpoint-de-listagem-de.md) · [Configurando o object mapper e corrigindo os testes](../m08-api-de-categoria/f330-m08-a17-configurando-o-object-mapper-e-corrigindo-os.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o último endpoint, o listagem de categoria, e também vamos configurar o ObjectMapper na nossa aplicação. Mas vocês vão entender o porquê que a gente vai configurar depois que a gente implementar o endpoint. Então, bora lá! Vamos para o nosso Category API para dar uma olhadinha e declarar a nossa rota. E, opa, show de bola! A gente já tinha declarado essa rota, né, para fazer um teste antes. Então, beleza, a gente pode ignorar. Vamos para o nosso Category Controller e fazer a implementação aqui, né, porque aqui ainda não tem. Então, primeiro eu vou quebrar os parâmetros aqui para ficar um pouco mais simples de enxergar. Beleza! Show de bola! Então, agora a gente vai injetar o nosso caso de uso aqui, ListCategoryUseCase. Beleza, beleza, show de bola aqui também.

**[01:00]** Agora a gente vai passar para cá, né, NewCategorySearchQuery. Deixa eu quebrar uma linha aqui. Então, a gente vai passar. Vamos ver a ordem. Page per page, Terms, Search Direction. Então, beleza. Page per page, Terms, Search Direction. Legal! Então, do nosso listagem é isso apenas. Vamos rodar o nosso teste para ver se ele está passando, mas já adianto que não vai passar, porque a gente precisa fazer uma coisa a mais que a gente vai fazer na próxima aula, que é configurar o ObjectMapper da aplicação. Mas eu vou mostrar o porquê. Vamos ver aqui, tá vendo? O teste falhou. Por que que ele falhou? Ele está falando aqui, né. Então, pô, a gente recebeu uma request, a gente passou alguns parâmetros aqui. Beleza, async, resolver, modern view e a resposta, né. O que que veio de resposta? Deu um 200 e application.json, content-type.json. Ok. Ah, olha aqui o problema. O problema é que o nosso bot, ele voltou com camelCase e não é isso que a gente espera. A gente espera snakeCase. Só que, qual que é o problema? Como este pagination, né, vamos lá até o categoryController de novo. Esse pagination aqui, esse objeto, ele é um objeto de domínio, a gente não consegue colocar aqui um jsonProperty da vida, porque não tem jsonProperty nesse package, né.

**[02:33]** Então, o que que a gente vai fazer? A gente vai configurar o ObjectMapper da aplicação global para que ele use snakeCase. Tá vendo aqui que a gente até injeta um ObjectMapper, só que todas as propriedades, todos os objetos que a gente precisou serializar e deserializar até o momento, eles não precisaram, é, quer dizer, eles precisaram de snakeCase, mas a gente usou a outra abordagem que é anotar os models com jsonProperty. Então, a gente está falando aqui que eu quero conderline, mas ao invés de fazer dessa maneira, a gente também pode utilizar, configurar o ObjectMapper direto para que ele entenda que a gente vai usar snakeCase. E é por isso, também, que a gente criou um controller test aqui específico, tá, não era apenas para encapsular esse cara, é porque aqui a gente vai colocar o import do ObjectMapper.config.java. É aqui que a gente vai importar a configuração do nosso ObjectMapper, né, config e a gente vai colocar aqui, ó. Beleza, só que a gente vai fazer, vou importar aqui já, só que a gente vai implementar esse cara na próxima aula e a gente vai correr e vai ver o teste passando. Fechou? Espero que vocês tenham gostado, né, na aula de hoje a gente terminou a listagem, a gente conectou, né, o endpoint, a rota do endpoint até o caso de uso. A gente viu que falhou por conta dessa, do retorno, né, mas a gente viu que funcionou e retornou um valor. Então, falta apenas a gente configurar o ObjectMapper da aplicação. Vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de listagem de categoria](../m08-api-de-categoria/f330-m08-a15-testes-integrados-do-endpoint-de-listagem-de.md) · [Configurando o object mapper e corrigindo os testes](../m08-api-de-categoria/f330-m08-a17-configurando-o-object-mapper-e-corrigindo-os.md) →
