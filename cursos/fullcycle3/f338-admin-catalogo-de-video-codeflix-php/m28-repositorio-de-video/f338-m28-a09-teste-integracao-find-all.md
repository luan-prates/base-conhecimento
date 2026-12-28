---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Repositório de vídeo"
aula: 9
titulo: "Teste integração find all"
duracao: "04:06"
status: transcrita
conteudo_id: 8839
video_id: "8f040001-e767-47f1-a630-9bc98d390da7"
temas: []
---

# Teste integração find all

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Repositório de vídeo](f338-m28-repositorio-de-video.md)

← [Teste integração find by id](../m28-repositorio-de-video/f338-m28-a08-teste-integracao-find-by-id.md) · [Teste de integração método pagination](../m28-repositorio-de-video/f338-m28-a10-teste-de-integracao-metodo-pagination.md) →

## Transcrição

**[00:00]** Vamos agora então fazer o nosso findAll, embora não vamos utilizar ele, mas é importante ele aqui para eventualmente caso seja necessário utilizar em algum momento. A gente pode testar também com os filtros, ordenação e etc. O filtro é o mais importante no final das contas. E beleza, então vamos lá. Então vamos testar aqui o nosso método findAll. TestFindAll. Beleza, o que a gente pode testar no nosso findAll? Vou inserir aqui 10 vídeos. Ok, tem jeito aqui. Completa para mim de novo. Eu estou inserindo 10 vídeos no banco, mandei aqui recuperar 10, mas já trouxe para mim outros testes também. Inclusive aqui eu fiz um pegando os IDs e verificando se estão usando os IDs corretos. Maravilha, ajudou bastante esse autocomplete aqui do Copyright.

**[00:59]** Beleza, vou rodar aqui, obviamente não vai passar, não passou e não tem que passar mesmo. E vamos nele que vamos implementar isso. Agora eu pego o nosso módulo. Módulo. Vou fazer um ORDER BY, vou ordenar pelo NAME ou TITLE, no caso é TITLE. Estou ordenando pelo título, passa na ordem, depois devolvo esse Desk. E eu preciso filtrar também. Os filtros a gente pode fazer conforme a gente fez do GENERAL, por exemplo. Aqui que é o nosso GENERAL. Você tem que copiar daqui o nosso findAll. Não tem problema, não muda nada.

**[01:47]** Beleza, vou copiar o nosso WHERE para ficar mais fácil. Verifico se passou o filtro, se passou o filtro faço um LIKE, no caso aqui pelo TITLE. E aqui eu estou ordenando pelo TITLE. E no final simplesmente retorna um TRUE ARRAY. Perfeito. Vamos rodar aqui agora e vamos ver o que acontece. Olha, ainda está dando um erro por conta do nosso PLUG. Aqui, VIDEOS PLUG TO ARRAY. Estou pegando o RESPONSE também fazendo um PLUG. O RESPONSE é uma entidade, então a entidade aqui, no caso eu quero verificar os IDs, o PLUG em si não vai dar certo. Eu terei que fazer verificação de ID por ID, fazer um FOREACH, alguma coisa do tipo.

**[02:33]** Porque esse PLUG é algo específico do Eloquent. Vamos verificar acertando a quantidade de 10. Ok para mim. CTRL ALT R. Passou. Posso simplesmente deixar assim. Agora vou fazer um teste com o filtro. Por enquanto eu vou duplicar, não se preocupe. O EFILTERS. E neste caso. Vou inserir 10 com um nome relatório e 10 com um nome bem específico. Chamado por exemplo, não nome, mas TITLE. Chamado TITLE e chamado TESTE. E aqui no nosso FILTER, agora eu vou passar aqui, no FIND ALL, passo o FILTER.

**[03:22]** O nome do parâmetro, deixa eu ver se o nome do parâmetro é esse mesmo. FILTER. E no FILTER eu vou passar TESTE. Então neste caso aqui, ele pode retornar para mim apenas 10 registros. Mesmo tendo 20 no banco. E eu ainda vou verificar se no banco tem realmente 20 registros. Vou fazer com DIS. ASSERT. DATABASE AS. No caso DATABASE COUNT. Quantos que tem que ter? 20. Na tabela VIDEOS tem que ter um total de 20 registros. Mas o nosso resultado aqui tem que retornar apenas 10. Está perfeito. Vamos ver. E passou certinho. Então veja que está filtrando com sucesso. Então o nosso FILTER lá funcionou.

---

← [Teste integração find by id](../m28-repositorio-de-video/f338-m28-a08-teste-integracao-find-by-id.md) · [Teste de integração método pagination](../m28-repositorio-de-video/f338-m28-a10-teste-de-integracao-metodo-pagination.md) →
