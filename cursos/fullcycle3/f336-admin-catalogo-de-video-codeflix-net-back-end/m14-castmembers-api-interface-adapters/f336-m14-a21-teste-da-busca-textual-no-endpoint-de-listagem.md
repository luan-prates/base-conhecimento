---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 21
titulo: "Teste da busca textual no endpoint de listagem"
duracao: "04:50"
status: transcrita
conteudo_id: 9175
video_id: "c13ab2d1-777a-44c7-8db6-3042e39331c5"
temas: []
---

# Teste da busca textual no endpoint de listagem

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Ajustando o endpoint de listagem para a paginação](../m14-castmembers-api-interface-adapters/f336-m14-a20-ajustando-o-endpoint-de-listagem-para-a-paginacao.md) · [Ajuste para a busca textual no endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a22-ajuste-para-a-busca-textual-no-endpoint-de.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E, bom, nessa aula aqui a gente vai partir, então, para a busca textual, beleza? Bom, e para a busca textual, novamente, a gente vai pegar lá o nosso teste de integração. Eu achei que ele estava aberto aqui, mas não estava, mas vamos pegar de novo. E pegar, copiar ali como a gente fez, né, os parâmetros que a gente usou. Que é o padrãozinho que a gente está seguindo, esses parâmetros aqui foram os que usamos. E esses aqui, né, para a gente receber. Ok, e aqui a gente usa também, né, aquele GetEndingProCacheMembersListByNames. Vamos ver se a gente já tem esse cara lá. Ok? Então, ok, vamos voltar ao nosso teste, ListCacheMembersAPITest. Aqui no nosso teste, a gente duplica esse cara.

**[00:48]** Vamos lá, duplica esse carinha. Beleza, duplicamos, deixa eu só confirmar, está duplicado mesmo. Paginated e Paginated aqui, SearchByText. SearchByText, ok? É isso que a gente vai fazer, SearchByText. Aqui vamos colar aqueles parâmetros que a gente pegou. Tchã, tchã, tchã, vou vir aqui. Ah, na verdade, colei novamente o teste, né. Deixa eu só pegar aqui certinho, esses são os parâmetros. Belezinha, esses são os parâmetros, aqui também a gente substituiu esse cara. Colocando esses parâmetros aqui.

**[01:36]** Bom, belezinha até aqui, estava reclamando aqui do inline, porque não tinha ainda, né, o search, os parâmetros não eram esses, mas agora é. Então a gente já parou de reclamar, já está o SearchByText, beleza. Vamos ver se a gente já tem o nosso CacheMembersByNames, ah, já temos. Então a gente já cria aqui a nossa NamesToGenerate, né, só importar a lista. Beleza, pego aqui o NamesToGenerate, né, e vou passar o NamesToGenerate aqui. Beleza, então ele vai acabar gerando uma lista com aqueles nomes, né, e aí eu vou inscrever essa lista no banco. Ok, na hora que eu for passar aqui para o nosso, para o nosso ListCacheMembers, né, o nosso Endpoint, na hora que eu for fazer a chamada, esse cara eu também passo o Search, ok?

**[02:25]** Então vem aqui, vamos lá, e também passo um Search. Search, beleza. E aí eu pego o Search que veio ali dos meus parâmetros. Deixa eu só fazer um pouco diferente aqui, para ficar melhor, né, está ficando muito vertical, nossa, tem algo que está até aqui, é, eu acho que é só esse cara mesmo que ficou muito grandinho, né, mas então vamos lá. Deixa eu pegar aqui e quebrar ele para cá, quebrar aqui os parâmetros dele também. Bom, beleza, ficou legal aqui, o Search eu passei, beleza. E aí a gente tem aqui ExpectedQuantityItemsReturned, ExpectedQuantityTotalItems, a gente vai precisar desses caras, então vem aqui.

**[03:13]** Esse daqui, Data, é o tanto que retorna, né, então, na verdade o total é aqui em cima, TotalItems, e aqui é o Expected, vamos lá, ExpectedQuantityItemsReturned, beleza, quantidade de itens que retorna. Bom, entende aí isso do nosso teste, vamos ver aqui se já apareceu bonitinho, SearchByText, ok, SearchByText, e a gente executa esse cara. E vamos ver como que vai acontecer aí. Vai lá, está rodando, bom, ele vai acabar criando itens com aqueles textos que a gente passou, com aqueles nomes, e vai fazer um search por aqueles nomes, né. Vamos ver.

**[04:09]** Vamos lá, vamos buscando, opa, quebrou um ali, quebrou outro, o que ele está reclamando se a gente for ver? Poxa, esperava, né, que o total fosse 3, mas ele encontrou 9, esperava que o total, enfim, né, todos aqui encontraram 9 se a gente for ver, porque a gente inseriu 9 itens e ele não está filtrando, está trazendo tudo. Então, é isso aí que a gente vai fazer na próxima aula, só alterar ali para o filtro funcionar e ele filtrar bonitinho, ok. Bom, o teste está ok, na próxima aula, só para a gente quebrar certinho, na próxima aula a gente faz ali um pequeno ajuste lá no nosso controller para retornar bonitinho. Bom, obrigadão pela presença e até a próxima aula. Valeu!

---

← [Ajustando o endpoint de listagem para a paginação](../m14-castmembers-api-interface-adapters/f336-m14-a20-ajustando-o-endpoint-de-listagem-para-a-paginacao.md) · [Ajuste para a busca textual no endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a22-ajuste-para-a-busca-textual-no-endpoint-de.md) →
