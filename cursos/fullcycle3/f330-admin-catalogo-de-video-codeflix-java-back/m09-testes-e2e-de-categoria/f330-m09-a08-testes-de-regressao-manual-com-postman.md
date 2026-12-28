---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de categoria"
aula: 8
titulo: "Testes de regressão manual com postman"
duracao: "07:54"
status: transcrita
conteudo_id: 8596
video_id: "9421604c-7a71-4225-aee1-9557404f49b3"
temas: []
---

# Testes de regressão manual com postman

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de categoria](f330-m09-testes-e2e-de-categoria.md)

← [Testes e2e de delete de categoria por id](../m09-testes-e2e-de-categoria/f330-m09-a07-testes-e2e-de-delete-de-categoria-por-id.md) · [Boas vindas ao módulo de agregado de genre](../m10-entidade-genre/f330-m10-a01-boas-vindas-ao-modulo-de-agregado-de-genre.md) →

## Transcrição

**[00:00]** Olá! Sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai começar a fazer o teste regressivo. Começar não, né? É uma única aula, é uma aula de um tiro. A gente vai fazendo os testes regressivos aqui através do Postman, um teste manual, pra verificar se a nossa API está funcionando conforme o esperado e combinado com o front-end. Então, vamos lá. Vamos primeiro subir a nossa aplicação no ambiente de desenvolvimento. Então, primeiro de tudo, vamos certificar que o Docker está rodando. Então, docker ps. E eu não tenho nenhuma imagem aqui rodando. Então, eu vou subir com docker compose up-d. Aqui no arquivo que a gente já tinha criado. Então, ele vai subir o ADM de vídeos mysql. Ok. E aí a gente vai vir aqui em infrastructure main java e vamos lá na nossa classe main. E aqui a gente tem até um print hello world. A gente nem precisa mais, a gente pode tirar. E aí vai ficar o development. Então, a gente vai subir a nossa aplicação com o profilo de desenvolvimento. Então, beleza. Eu vou dar um botão direito, run aqui no main, como se fosse um java app normal. Ele vai subir. E excelente, a nossa aplicação funcionou e já demorou cerca de seis segundos para acontecer. A gente também pode usar aqui flyway.gradle.gradle.flywayinfo.gradle.flywayinfo para ver se o nosso banco está com as migrações que ele precisa estar. Eu nem me

**[01:42]** recordo mais se eu deixei migrado ou deixei sem migrar. Mas é importante a gente ver. E version. Beleza, está aplicado a versão 1. Então, tá ok. Bom, vamos lá. Então, eu tenho aqui o postmanzinho, essa coleção de postman que deveria funcionar para a gente testar a aplicação. Ela já tem aqui o body. Então, aqui a gente... Eu tinha deixado meio que um placeholder aqui, mas vamos criar filmes, a categoria mais assistida. E isActiveTrue. Eu vou fazer o teste aqui e eu já sei que vai quebrar. Já sei que vai quebrar. Por quê? Porque está faltando a gente configurar o prefixo do servidor. Está faltando configurar esse API aqui. A gente configurou só a barra Categories. Então, ele deu um not found.

**[02:29]** O que a gente vai fazer para consertar esse problema? A gente vai parar a aplicação, abrir o project, infrastructure, source, main, resources, application. Beleza, aqui a gente já tem a configuração de server. A gente já está configurando a porta, a parte de compressão, customizando o undertow. E aí agora a gente tem que customizar o path, para ele ficar barra API. Então, na verdade é server, servlet, context, path. Servlet, context, path. Deixa eu pegar aqui a propriedade correta para vocês, que é o seguinte.

**[03:20]** Context, path. E aí vai ser barra API. Agora sim a gente pode rodar a nossa aplicação de novo. Até no log, se não me engano, ele aparece. Então, falando que está subindo a aplicação com o context, path, barra API. Aqui, context, path, barra API. Beleza, vamos lá no nosso querido postman de novo. Então, vamos criar o filmes aqui. E excelente, então, created. E voltou aqui o id. Vamos criar o documentário aqui agora. Então, documentários. Vou criar aqui como nulo. E ainda vou manter como executive. Não, vou manter false. Beleza, então, criado. Vamos listar tudo aqui, para ver. Show de bola.

**[04:16]** Então, listou as nossas categorias. Já até tinha umas no banco, mas está aqui. Beleza, show de bola. Listagem funcionando também. Vamos atualizar. Vamos ver o nosso queridinho, que está deletado aqui. Tem dois casos deletados, inclusive. Vamos pegar o nosso documentário pelo IG, e vamos atualizar ali para ativo true. Então, vou colocar aqui, ativo true. O nome eu vou deixar o mesmo nome, mas eu vou usar o name, eu vou deixar movies. Melhor, documentários. Description, que vai ser a mesma também. Então, nulo.

**[05:10]** E aí o executive, que vai mudar para true. Show de bola, então, ok. Vamos listar de novo. Ele, cara, estava inativo, então, beleza. Agora ele está ativo true e sem o delete de add. Agora, a gente vai deletar esse cara. Vamos deletar ele. Ok, no content. Vamos listar de novo aqui. Beleza, ele já não está mais aqui na listagem. E vamos usar o get para o IG. Vamos pegar esse cara. Opa, unsupported media type. Faltou aqui o content type Application.json. Beleza, ele retornou o not found. Esse cara, a gente não precisa ter application.json, forçar application.json para tudo. Ele só está assim porque a gente está colocando aqui, consumes e produces.json. Então, se para esses caras a gente tirar, por exemplo, put, beleza. Delete, aqui para o delete não precisa.

**[06:17]** Só o produces, ok, mas o consumes não precisaria. E no put, ok. No get, também, ele produces.json, mas também não precisa marcar aqui consumes, então, não precisa do media type lá. E aí, ok. E esses caras, ok. Então, vamos executar de novo. E aí a gente vai tirar esse header, que deve funcionar perfeitamente. Todos os testes também vão funcionar perfeitamente. A gente não faz diferença se a gente está enviando o header ou não lá, mas agora ele para de quebrar aqui também, tá vendo. Então, ele não precisa obrigatoriamente consumir.json. Ele consome qualquer coisa, porque não tem nada que vai fazer o bind de requestBody, então é indiferente. Beleza, então todos os testes aqui do nosso... Ah, a gente testou deletar um real.

**[07:05]** Testou, né. A gente deletou um real e também testamos depois fazer o get. Ok. Vamos tentar fazer um get que existe, né. A gente não testou isso. Vamos fazer um get aqui de um cara que existe. A gente já testou direto o get not found. Beleza. Testamos agora o get. Um get bacana aqui. Bom, é isso, galera. A gente fez um teste de regressão. Se vocês não têm essa coleção do Postman, me avisa, que eu vou disponível para vocês, mas eu acho que está disponível no... Se não me engano, no curso que fala sobre a arquitetura e também no nosso GitHub. Eu vou pôr na página principal do nosso repositório. Mas espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes e2e de delete de categoria por id](../m09-testes-e2e-de-categoria/f330-m09-a07-testes-e2e-de-delete-de-categoria-por-id.md) · [Boas vindas ao módulo de agregado de genre](../m10-entidade-genre/f330-m10-a01-boas-vindas-ao-modulo-de-agregado-de-genre.md) →
