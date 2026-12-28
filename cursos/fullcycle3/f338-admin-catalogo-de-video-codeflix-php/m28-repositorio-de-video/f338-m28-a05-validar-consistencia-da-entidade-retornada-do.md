---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Repositório de vídeo"
aula: 5
titulo: "Validar consistência da entidade retornada do repositório"
duracao: "06:02"
status: transcrita
conteudo_id: 8835
video_id: "e99fc8dc-3ea4-4db0-9a2c-40e62dc78c0d"
temas: []
---

# Validar consistência da entidade retornada do repositório

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Repositório de vídeo](f338-m28-repositorio-de-video.md)

← [Teste de integração e implementar o método de inserir com relacionamentos](../m28-repositorio-de-video/f338-m28-a04-teste-de-integracao-e-implementar-o-metodo-de.md) · [Validar consistência da entidade retornada do repositório item por item](../m28-repositorio-de-video/f338-m28-a06-validar-consistencia-da-entidade-retornada-do.md) →

## Transcrição

**[00:00]** Embora depois a gente utilizar providers aqui para melhorar a escala aqui, ou seja, para a gente testar várias variações de dados e não dados, o que a gente pode fazer aqui? Veja que nós persistimos 4 itens de casa, seja de cada categoria, gênero e cache members. Temos nossa entidade, adicionamos os itens aqui e o grande ponto é, nesse caso aqui, diferente do caso anterior, eu preciso retornar a entidade com os dados e não está. Como a gente não fez esse teste, então não tem essa garantia de que uma repositoria está retornando os dados exatamente como eles devem ser retornados. Por exemplo, esse response aqui desse metric set, ele retorna uma entidade, concorda comigo?

**[00:45]** É que eu retorno o que ele me dá aqui. Então essa entidade precisa ter que conter esses ids, se não, o conteúdo é errado. Então aqui temos uma assertão, vamos fazer um ids, vou usar um assertCount, assertEquals, e agora eu pego o nosso response, o que é esperado? Eu espero que ele tenha me retornado um, pode ser um count mesmo, para ele ficar setanol, por exemplo, count, e aqui no count, o que a gente passa? A gente passa o que é esperado e o que é interável, então o que é que é esperado? A gente espera 4, então eu espero que ele tenha me retornado em response, que é a entidade que foi persistida, pode chamar até de response entityDB, está no banco de dados, vamos falar que essa entidade que está no banco de dados, eu espero que categorias, deixa eu ver se eu criei um get de categorias, sobe aqui ó, vídeo, em casa é nossa entidade de vídeo, não criei, mas aqui eu consigo dar acesso a esse categories aqui, então vou pegar nosso categories, aí diz, então tem que ter um total de 4 categorias, se não estiver até errado, eu dupliquei esses caras aqui, o mesmo vale para categorias, sobre aqui de novo, nosso, entidade, vídeos e as members, então esse total aqui ó, tem que bater, esses 4

**[02:33]** que a gente poderia ter criado variáveis para variar esses valores, esses valores aqui tem que bater, para retornar a entidade executa aqui, com esses dados, se eu boto uma roda aqui, o teste não vai passar, porque o nosso, a inserção está retornando errado, bote R e não passou, porque ele retornou uma entidade diferente do que foi persistido, então agora aqui no nosso repositório, aqui onde a gente converte o objeto da entidade, eu tenho que colocar nessa nossa entidade de vídeo, esses valores, então aqui ó, eu vou criar a nossa entity, variável entity, aqui eu retorno a entity, mas eu preciso colocar nessa entity, as categorias, os gêneros e etc, ou seja, os dados que foram persistidos no banco, então agora eu pego a nossa entity, faço um addCategor, e vou passar a nossa lista, ou seja, as categorias que foram persistidas, e como que eu pego as categorias que foram persistidas?

**[03:44]** Então aqui a gente tem um objeto do módulo, então para eu pegar as categorias que foram persistidas, eu faço aqui ó, pego um objeto, categorias, e aqui eu já tenho as categorias que foram persistidas, que é o nome do relacionamento do módulo, faço um for it, pego as categorias, jogo para a entityCategor, e aqui eu passo isso, passando a categoria para a categoria, aqui eu pego a categoria id, perfeito, como mesmo agora eu vou fazer para o gênero, então eu pego o objeto, que no caso ficou estranho, o objeto podia ser chamado de módulo, vamos ver como é que é para módulo, para ficar mais clarente essa variável, o módulo, faço assim, e eu pego o gênero, jogo para dentro de gênero, e aqui eu pego o gênero id, e o que eu adiciono agora é de gênero, e por último, eu vou adicionar agora os nossos castmembers, castmembers, que é o nome do relacionamento no módulo, eu chamei para conferir, abre o nosso módulo vídeo, que é o que eu estou manipulando aqui, e o nome

**[05:28]** do relacionamento é castmembers, castmembers, castmembers, castmembers id, e aqui eu adiciono castmembers id, e agora sim está implementado, bota aqui de novo, e voilá, passou, então agora eu estou garantindo que os repositórios já estão analisando os dados exatamente como estão persistidos no banco, não tem mais incoerência entre o que está no banco e o que foi retornado, ponto extremamente importante.

---

← [Teste de integração e implementar o método de inserir com relacionamentos](../m28-repositorio-de-video/f338-m28-a04-teste-de-integracao-e-implementar-o-metodo-de.md) · [Validar consistência da entidade retornada do repositório item por item](../m28-repositorio-de-video/f338-m28-a06-validar-consistencia-da-entidade-retornada-do.md) →
