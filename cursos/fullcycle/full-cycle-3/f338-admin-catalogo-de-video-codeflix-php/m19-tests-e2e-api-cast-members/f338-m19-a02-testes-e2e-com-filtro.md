---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Tests e2e Api cast members"
aula: 2
titulo: "Testes e2e com filtro"
duracao: "05:14"
status: transcrita
conteudo_id: 8155
video_id: "6c66aa4c-196b-42c6-a0f0-de67ce230126"
temas: []
---

# Testes e2e com filtro

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Tests e2e Api cast members](f338-m19-tests-e2e-api-cast-members.md)

← [Iniciando os testes e2e no laravel](../m19-tests-e2e-api-cast-members/f338-m19-a01-iniciando-os-testes-e2e-no-laravel.md) · [Testes e2e recuperar cast member](../m19-tests-e2e-api-cast-members/f338-m19-a03-testes-e2e-recuperar-cast-member.md) →

## Transcrição

**[00:00]** Algo que nós podemos, não só podemos, mas devemos testar aqui também, são, por exemplo, a gente já testou aqui o page, a gente pode testar também o nosso filtro. Aquele total page a gente já testou no teste de integração, e agora a gente pode fazer uma cobertura maior, onde a gente testa também um filtro. Então, para fazer isso, eu vou criar um novo teste, que se chama TestPageMakerWithFilters. Primeiramente eu vou criar aqui 10, no caso 20 registros, vou criar 10 registros com nomes aleatórios, porém eu vou criar outros 10, cujo name seja Test, então aqui vai ter 10 com nomes aleatórios e 10 com nomes que eu defini, lembrando que dessa forma isso vai funcionar, porque o nosso CastMembers da coluna name não é única, se fosse única isso aqui não funcionaria, pois vai ter apenas um para conseguir fazer o nosso teste aqui.

**[01:07]** Então eu não vou testar o page, agora eu vou passar um para um filter, onde eu vou filtrar o teste. E o que a gente espera? Eu vou esperar que me retorne 10, então deixa eu validar aqui a quantidade, vou copiar daqui, eu espero que a resposta seja ok, dados de 200, não tem nenhum excepto nem nada, beleza, e que ele me retorne apenas 10 registros. Modo aqui, e falhou, olha só, está falando que a gente está esperando 10, mas retornou 15, então não aplicou o nosso filtro. Então para resolver isso, se eu abrir aqui o nosso repositório, o repositório de CastMember, controlei, eu preciso expor ele, vem aqui no paginate, aqui eu estou simplesmente mandando o filtro para cá, criei aqui e dá certo.

**[02:00]** Só para dar um dê dê aqui, um dê dê, bota aqui o nosso teste novo, veja que o filtro está chegando lá certinho, então o problema não é no parâmetro do filtro, ele realmente está chegando aqui, o negócio é que ele não está pegando essa query, eu já sei o que é, mas eu vou mostrar como a gente debug isso aqui, existem outras formas de debugar, você pode instalar o Laravel DebugBar que ajuda bastante, bastante mesmo, mas aqui eu vou trocar, trocar aqui um dê dê, só para a gente ver a query que está aparecendo, então pego aqui a query, e nessa query eu passo um QSQR, depois eu vou mostrar exatamente qual query ele tem aqui, perfeito, é isso que eu preciso, bota aqui de novo, e veja que não está aplicando o filtro, por que que não está aplicando o filtro?

**[02:53]** Por que? Aqui eu simplesmente fiz carry, recebe, botou eu mandar carry, recebei a carry já com o filtro, só isso, e o mesmo valeu que pode é mais, isso resolve os nossos problemas, então eu vou rodar o teste novo, para verificar agora se pegou o nosso order, agora sim, veja que tem o nosso filtro, e tem o nosso order, maravilha, agora sim, então eu volto aqui, removo esse debug, a gente corrigiu o bug, então veja que no nosso teste a gente pegou um bug, é importante, eu vou fazer uma alteração aqui, eu acho que esse mesmo bug aqui, eu acho que eu não testei nos outros Coordinate, aqui veja que eu não testei, eu vou corrigir também depois de rodar todos os testes para ver se não quebrou nada, mas vamos corrigir outro bug, embora não o módulo deles, o Coordinate, aqui eu joguei direto, então aqui vai dar certo, porque eu fiz tudo na mesma carry, beleza, o de General está ok, só o de categoria, que ainda tinha bug também, já corrigi também, depois rodou todos os testes para ficar tranquilo, como eu fiz quebrando a carry dessa forma, aí eu preciso da variável carry, recebe, roda o teste de novo, e passou, maravilha, agora eu vou rodar todos os testes, ctrl j aqui, ctrl alt r para rodar todos os testes nesse arquivo, e agora eu vou rodar todos os testes de forma geral, ctrl alt l, olha, tem um teste falhando aqui, e é lá no Cast Member, faz parte desse módulo aqui, a gente já corrigiu

**[04:35]** também, o nosso Unit Test na linha 45, o nosso createAt, a gente corrigiu isso, mas em algum lugar eu não rodei todos os testes do arquivo, então tá, deixa eu abrir esse teste então, aqui é createAt, outro bug corrigido, ctrl alt l para rodar todos os testes, e perfeito, bora!

---

← [Iniciando os testes e2e no laravel](../m19-tests-e2e-api-cast-members/f338-m19-a01-iniciando-os-testes-e2e-no-laravel.md) · [Testes e2e recuperar cast member](../m19-tests-e2e-api-cast-members/f338-m19-a03-testes-e2e-recuperar-cast-member.md) →
