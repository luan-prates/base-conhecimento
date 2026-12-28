---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Gateway de Gênero"
aula: 9
titulo: "Implementação do SearchGenre"
duracao: "05:21"
status: transcrita
conteudo_id: 12026
video_id: "bdd6d787-5b7e-4cc2-9c64-426f5b4e3e84"
temas: []
---

# Implementação do SearchGenre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Gateway de Gênero](f337-m10-gateway-de-genero.md)

← [Testes de integração do SearchGenre](../m10-gateway-de-genero/f337-m10-a08-testes-de-integracao-do-searchgenre.md) · [Introdução](../m11-api-graphql-genero/f337-m11-a01-introducao.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E agora que nós já temos os testes de integração criados para o Search JRE, nós iremos trabalhar na implementação do repositório. Então, vamos abrir aqui o JRE Repository. Nós vamos implementar esse método SearchAsync. Para isso, vamos dar uma olhada aqui no catégorio Repository. Vamos copiar essa definição e nós vamos dar uma olhada naquilo que nós precisamos alterar. Então, vamos colar aqui. Beleza. Nós estamos trabalhando aqui com chamadas assíncronas, portanto, vamos colocar esse método como assíncrono. E aqui o nosso cliente faz uma busca no índice de gênero. Então, vamos alterar aqui para JRE Model, para que ele saiba qual índice utilizar, qual índice correto. Aqui nós fazemos uma busca que dá match no campo Name e nós queremos dar um match no termo Search, que vem do nosso input.

**[00:51]** Perfeito. Nós utilizamos aqui o from e o size para nós fazermos paginação e nós criamos uma SortExpression, uma expressão de ordenação de acordo com o orderBy e o order que foi enviado como parâmetro. Em seguida, nós obtemos uma lista de documentos do tipo JRE Model, porém, nós precisamos transformar esse JRE Model em uma entidade, uma entidade de gênero e é por isso que nós utilizamos o método ToEntity. Bom, eu não sei se nós implementamos esse cara ou não. Deixa eu colocar aqui para nós verificarmos se nós já não temos mais esse erro. Acho que não, acho que nós não temos esse ToEntity aqui ainda. Então, nós vamos trabalhar lá no JRE Model. Temos aqui o fromEntity, mas não temos o ToEntity.

**[01:39]** Então, vamos criar. Vamos criar esse cara sem nenhum problema. JRE, teremos aqui ToEntity e nós teremos a instanciação de um novo gênero, onde primeiro nós passamos o id, em seguida nós passamos o name, depois nós passamos o isActive, em seguida createdAt, em seguida nós precisamos passar a nossa lista de categorias, que é de um tipo diferente de JRE Category Model. Então, vamos utilizar a expressão select para que a gente consiga fazer esse mapeamento. Nós teremos aqui categories, select, então para cada item aqui nessa lista, nós teremos uma nova categoria e aqui nós vamos passar item.id e item.name. Dessa forma nós já temos o nosso método ToEntity, nós podemos inclusive simplificar removendo esse JRE daqui. Vamos voltar ao repositório, agora sim nós não temos erro aqui no ToEntity, porém aqui nós precisamos passar um JRE e nós vamos substituir também categorias por JREs.

**[02:43]** Nós estamos trabalhando agora com gêneros. E por fim nós vamos criar a nossa ordenação. Então, vamos aqui voltar no nosso Category Repository, nós vamos copiar e esse cara aqui também é exatamente a mesma coisa, nós precisamos mudar aqui somente, vamos verificar aqui se nós precisamos mudar alguma coisa. Eu imagino que não, parece exatamente a mesma coisa. Nós inclusive nem referenciamos o tipo do Model que nós estamos ordenando aqui. Temos na verdade aqui Category Model, porém de onde que esse cara está vindo? Ah sim, Category Model está aqui. Deixa eu alterar ele para JRE Model e beleza, não muda em nada porque nós temos exatamente os mesmos campos sendo ordenados nesses dois Models e aqui nós podemos ver que já não temos mais nenhum erro aqui no nosso search, o nosso método aqui que nos retorna a nossa resposta também não tem mais nenhum erro e perfeito, nós já temos o nosso search assim que implementado.

**[03:45]** Porém, nós precisamos verificar se ele está funcionando corretamente. Vamos aqui abrir a nossa aba de testes, Unit Tests, beleza. Eu tenho aqui já o Search JRE aparecendo como ponto de interrogação porque nós não sabemos se ele passou ou não. Vamos executar todos os testes de integração. Lembrando que os containers precisam estar de pé, o container do Elasticsearch precisa estar rodando para que esses testes funcionem. Vamos aguardar alguns segundos, nós temos aqui algum erro no Save JRE, provavelmente porque o meu container não está de pé. Então deixa eu parar aqui a execução, deixa eu voltar no meu Docker Desktop e deixa eu iniciar aqui os testes. Então vou iniciar aqui o meu Docker Compose, perfeito, já foi inicializado tudo, vamos rodar aqui, verificar se nós já conseguimos fazer uma conexão, ainda não, vamos tentar novamente, ainda não, se nós dermos uma olhada aqui no erro é porque a nossa aplicação não conseguiu verificar se o Elasticsearch está de pé.

**[04:49]** Agora nós vamos tentar novamente, e agora eu acho que vai dar certo. Está demorando aqui um pouco, então vou pausar a gravação do vídeo e após a finalização nós voltamos aqui. A execução dos testes já foi finalizada, nós temos aqui que todos os testes foram executados com sucesso, inclusive os testes do Search JRE, nós temos todos os 15 cenários que nós criamos executados com sucesso. E dessa forma nós finalizamos mais um módulo, espero que você tenha gostado, espero que você tenha aprendido e nós nos vemos no nosso próximo módulo.

---

← [Testes de integração do SearchGenre](../m10-gateway-de-genero/f337-m10-a08-testes-de-integracao-do-searchgenre.md) · [Introdução](../m11-api-graphql-genero/f337-m11-a01-introducao.md) →
