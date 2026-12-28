---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração usecases de gêneros"
aula: 5
titulo: "Testes de integração usecase de listagem de vários gêneros"
duracao: "04:13"
status: transcrita
conteudo_id: 8037
video_id: "794d29d5-65ba-4b17-bccd-2c9ef37abed8"
temas: []
---

# Testes de integração usecase de listagem de vários gêneros

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração usecases de gêneros](f338-m13-testes-de-integracao-usecases-de-generos.md)

← [Testes de integração usecase de listagem de gênero](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a04-testes-de-integracao-usecase-de-listagem-de-genero.md) · [Testes de integração usecase de atualizar gênero](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a06-testes-de-integracao-usecase-de-atualizar-genero.md) →

## Transcrição

**[00:00]** Então agora nós vamos testar a listagem de vários itens, simplesmente para verificar se está certinho, se está refinando, se tem algum erro no nosso use case ali, beleza. Vou abrir aqui o meu terminal, o meu bash, está abraçando para pegar o último comando, agora a gente vai listar, list general. Vamos abrir aqui o nosso teste. Ele vai ser bem semelhante a isto aqui, posso até copiar e implementar as carreiras, de forma geral. Vamos mudar as versões que a gente vai mudar. Vamos mudar o nosso profil, mudar o general.

**[01:09]** No caso aqui eu vou criar, por exemplo, 100, 100 registros, e quando eu chamo o nosso use case execute, agora o DTO de entrada é outro, execute que espera, ele espera um DTO, nosso general input DTO. Isto aqui, eu posso passar um ID para ele filtrar, etc. Uma coisa, acho que este cara está errado, aqui eu estou utilizando este DTO de entrada, o de listagem.

**[01:58]** Na verdade, o meu teste aqui, eu estou utilizando o de listgeneral, listgeneral, que é o que a gente está testando agora. Corta o correto, vamos ver este listgeneral, para não ter confusão. Agora sim, é isto aqui, tem um outro DTO de entrada, o que me permite passar os filtros, que é isto aqui, um listgeneral input DTO, agora sim. Neste cara aqui, eu passo as opções dele, que é, por exemplo, eu posso passar um filter, um water, e qualquer outra coisa que eu queira. Vou simplesmente passar aqui a instância dele, vou mandar os valores de full, e cortei.

**[02:46]** E agora, eu sei que eu já tenho 100 registros lá, e eu quero que me retorne um DTO de saída, eu vou fazer as nossas seleções. Faço um DITO, ASSET, nem preciso verificar no banco de dados, pois estágio vai existir, não é para poder verificar aqui, mas é para a parte de teste de infra, no que eu posso verificar, por exemplo, ASSET EQUALS, verificar a quantidade de DITO retornado, por exemplo, ASSET COUNT, ASSET EQUALS. O que o meu DITO vai ter? Quantos registros eu espero que ele me retorne? No caso, a gente tem que trabalhar na compaginação, então tem que retornar 15, mesmo tendo 100 registros. Aqui eu pego o nosso response, e pego a propriedade itens, retorna para mim os itens.

**[03:31]** Eu vou ver que a quantidade realmente tem, a quantidade no banco, e neste DTO de saída tem uma propriedade chamada TOTAL. Pago o teste, falhou, falhou, por que, por que? Nosso FIND OUT, recebeu um ARRAY, vou ver aqui por que. Aqui no ITEMS, a gente tem um ARRAY com os itens, como é um ARRAY, ele espera um inteiro no ASSET EQUALS, ou seja, eu estou verificando inteiro, vou fazer um COUNT. Rodei, passou, maravilha, é isso aí, mais um teste passando, mais um teste em degração, e mais uma garantia que as coisas realmente estão funcionando.

---

← [Testes de integração usecase de listagem de gênero](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a04-testes-de-integracao-usecase-de-listagem-de-genero.md) · [Testes de integração usecase de atualizar gênero](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a06-testes-de-integracao-usecase-de-atualizar-genero.md) →
