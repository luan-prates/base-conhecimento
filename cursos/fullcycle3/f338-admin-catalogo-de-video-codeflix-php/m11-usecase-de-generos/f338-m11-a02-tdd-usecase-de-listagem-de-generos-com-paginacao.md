---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Usecase de gêneros"
aula: 2
titulo: "TDD usecase de listagem de gêneros com paginação"
duracao: "09:03"
status: transcrita
conteudo_id: 7938
video_id: "e366cfac-f522-4163-b44b-c2cfa791a31b"
temas: []
---

# TDD usecase de listagem de gêneros com paginação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Usecase de gêneros](f338-m11-usecase-de-generos.md)

← [TDD usecase de listagem de gêneros](../m11-usecase-de-generos/f338-m11-a01-tdd-usecase-de-listagem-de-generos.md) · [TDD usecase de listagem de genre](../m11-usecase-de-generos/f338-m11-a03-tdd-usecase-de-listagem-de-genre.md) →

## Transcrição

**[00:00]** Continuando o nosso useCase de listagem de gêneros, o que a gente vai fazer agora? Eu preciso falar que esse nosso cara daqui, ou seja, este nosso useCase, nosso useGêneros, ele tem que retornar para mim um DTO. Como que eu faço isso? Eu vou garantir isso através do teste. Vou armazenar aqui o response dele, o nosso response do useCase, e aqui a gente faz uma seção para verificar se ele retornou um DTO. Então eu faço assert instanceOf, o que é esperado? A gente vai esperar um DTO de saída, no caso vai ser um gênero, output DTO, e o que a gente tem de saída é isso.

**[00:50]** Se eu rodar agora, obviamente não vai passar, porque esse cara ainda não existe, esse output aqui, ou seja, esse DTO de saída. Vou rodar aqui de novo. Falhou. Tem que falhar mesmo. Vamos criar esse cara então. Deixa eu abrir o armazenamento dele. Ele vai ficar aqui. Vou copiar aqui, usar o namespace e tudo mais. Vou pegar o nome certinho. Bastante cuidado no nome da classe, no nome do arquivo.

**[01:35]** E para adiantar para a gente, eu pego aqui. Veja que eu pego aí. A gente vai retornar um array com os itens, o total, o endPage, o lastPage, o firstItems, firstPage, show, show, ou seja, todas as informações de gênero. É isso que eu preciso. Se eu rodar o teste, obviamente não vai falhar, porque lá no nosso useCase agora, ele precisa retornar a instância do nosso ListGermsOutputDto. Aqui os imports eu vou deixar assim, para ficar mais organizado.

**[02:21]** Pega a P7. Perfeito. Então, para garantir que eu retorne, a gente tem a nossa empúdica entrada. Vamos pegar aqui o nosso repositor. Temos o nosso repositor. Eu pego o paginate, que não retorna exatamente categorias, retorna um stress. Aqui tem o paginate, que tem as categorias, nesse caso. Aqui no paginate, ele tem os parâmetros, que a gente pode passar. O primeiro parâmetro é o filter. A gente pega aqui o nosso inputFilter.

**[03:11]** O que mais temos aqui? O próximo é o itemOrder. A gente pega o nosso inputOrder. O que mais? O paginate é para trazer. A gente pega aqui o nosso inputPage. E por último, o totalPage. Perfeito. Isso vai dar um response para a gente, o nosso repositor retorna isso para a gente. E agora retorna aqui, um new ListGenOutput.getO retornando este exato. Então, o que é que a gente tem aqui? O nosso ListGenOutput.getO.

**[03:56]** Então, o que é que a gente tem aqui? O nosso ListGenOutput.getO. Os itens, que são os próprios itens em si. Itens. A gente pega o nosso response. Lembrando que esse response vai me devolver uma interface, que é o paginate. Então, a gente tem todos esses dados aqui. Perfeito. O que mais? Temos o total. Então, response. Total. Mais lastPage, ou currentPage. Ou currentPage. O nosso response.

**[04:44]** Temos isso. Próximo item da lista. LastPage. Pega o nosso response. LastPage, que é o que apresenta lá redor da internet pra gente. FirstPage. E lastPage. Acabando, finalmente. E o front. Response.

**[05:34]** Vou esperar um total aqui. Tem que ter um total aqui em cima, perfeito. Certinho. Modo teste de novo, pra gente ver se tá passando. Não sei se tá reparando exatamente como a gente mandou o click. Opa, não passou. Por que? Paginate. Ah tá, porque o nosso mocker que a gente criou do repositor não tem o método paginate. Não tem problema, então vamos usar o paginate. Porque aqui, esse cara, a gente não mulcou o método paginate. Mas esse paginate aqui, ele vai dar um trabalhinho, porque se a gente olhar aqui, o nosso teste, fica até agora.

**[06:22]** Veja que o paginate, a gente já jogou pro método específico. Ele tem vários itens que retorna pra gente. Então retorna um item com array, retorna um total. Eu poderia criar uma class pra abstrair isso daqui pra mim. Seria interessante. Seria uma opção. A gente pode criar um, por exemplo, um scrub aqui pra retornar isso pra gente também. Eu posso simplesmente copiar isso aqui. Mas pensa que a gente pode ter repetido isso em vários lugares. Considere isso. Continuamos o nosso mulc paginate aqui. Então, ao invés de mulcar dessa forma, o que a gente fez aqui? Mulc paginate.

**[07:10]** Perfeito. Aqui a gente faz um... Exatamente como eu fiz aqui. Posso copiar. E aqui, no mulc paginate, já está o nosso list mulc paginate. Depois a gente pensa uma maneira de reaproveitar isso daqui. Portanto, vai repetindo em todos os eqs. Vai ficar bem chato fazer isso em todo lugar. Já que é a mesma coisa. Legal. Falta de novo o nosso teste.

**[07:56]** Ainda está falhando. Vamos ver por que. Mulc repositor. Deixa eu ver aqui no código. Ah tá. Eu joguei pra dismulc repo, que a gente está chamando simplesmente mulc repo. Falta de novo. Ainda está falhando. Agora a questão mulc.jo. Mulc paginate interface. Vamos ver. Está falando aqui que o nosso... A gente não tem superjanei de interface. Deixa eu ver aqui. Nesse caso que a gente copiou. Essa é a desvantagem de copiar. Aqui, a. Superjanei de interface. Não importei isso.

**[08:42]** Aqui está mulcando isso. Volta aqui. Falta de novo. E finalmente. Passou. Estou dando certinho. Desmultou as dificuldades aqui. E a gente já tem agora a garantia que o nosso user está recebendo uma entrada específica. Ele vai ter um retorno específico. E é isso.

---

← [TDD usecase de listagem de gêneros](../m11-usecase-de-generos/f338-m11-a01-tdd-usecase-de-listagem-de-generos.md) · [TDD usecase de listagem de genre](../m11-usecase-de-generos/f338-m11-a03-tdd-usecase-de-listagem-de-genre.md) →
