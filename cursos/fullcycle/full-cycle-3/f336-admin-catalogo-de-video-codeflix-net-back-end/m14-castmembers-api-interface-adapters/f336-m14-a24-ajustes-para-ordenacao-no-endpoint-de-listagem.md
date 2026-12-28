---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 24
titulo: "Ajustes para ordenação no endpoint de listagem"
duracao: "06:17"
status: transcrita
conteudo_id: 9178
video_id: "f70e9385-1699-4725-b52a-3a169a3176bd"
temas: []
---

# Ajustes para ordenação no endpoint de listagem

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Teste da ordenação no endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a23-teste-da-ordenacao-no-endpoint-de-listagem.md) · [Introdução ao módulo de vídeos](../m15-domain-video/f336-m15-a01-introducao-ao-modulo-de-videos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos e muito bem-vindas a mais uma aula. E bom, nessa aula aqui eu vou dar continuidade com o nosso teste. Na verdade a gente fez o nosso teste ali referente à ordenação, a listagem de coordenação. E agora a gente vai partir aí para implementar. Na verdade é um pequeno ajuste que a gente vai ter que fazer lá no Controller, no Cache Memory Controllers. Vou tirar esse breakpoint aqui que eu havia colocado em uns testes que eu havia feito. Mas vamos lá. Aqui a gente passou ali já no teste, aqui a gente já está passando. O nosso ORDER BY e ORDER a gente está passando aqui. Só que esse SEARCH ORDER aqui, na verdade, esse cara aqui vai ser o próprio ORDER. Ele não vai ser o SEARCH ORDER não. Aqui eu não preciso necessariamente passar o LIST CACHE MEMORY INPUT.

**[00:50]** Porque aqui na verdade eu vou transformar esse cara na CARRY STRING, e a CARRY STRING não vai receber o meu SEARCH como sendo ASCII ou DESCII. Ela vai receber ali na verdade ele como sendo uma STRING mesmo. Então eu posso mandar assim. O DIR como ORDER e o SEARCH como ORDER BY eu posso só dar um NEW aqui. É um objeto anônimo mesmo. E aí lá no meu Controller, vamos lá no Controller, o que eu faço? Eu faço a mesma coisa. Eu vou fazer o DIRECTION, GEAR. FROM CARRY STRING GEAR Também FROM CARRY STRING também NODAL ORDER Belezinha.

**[01:46]** E aí aqui eu vou fazer exatamente igual, esses dois caras. O que vai ser? Se o GEAR da DIRECTION não GEAR NULL, então eu venho aqui e GEAR vai ser igual a GEAR. Se também o nosso ORDER for diferente de NULL, a gente vem aqui e coloca o ORDER Na verdade é o GEAR e o SEARCH. Na verdade eu coloco o SEARCH Como? Ah, na verdade aqui é SEARCH então. Deixa eu só corrigir. O SEARCH como SEARCH. Só que aí aqui, agora assim, a gente faz o TO LOWER Se for igual ou igual? Se for igual na verdade A ASK Aí eu trago o nosso SEARCH ORDER ASK Caso contrário SEARCH ORDER ASK Ok? Beleza.

**[02:43]** Aqui tá dando erro, né? Se for igual a SEARCH Belezinha. E vamos ver. Em tese é isso. Vamos ver se agora vai rodar, vai passar bonitinho. Esse carinha aqui. Ah, na verdade ele já tá verdinho aqui porque eu havia feito um outro teste antes e eu acabei colocando pra ele dar certo em todos mas vamos lá. Na verdade a nossa última aula a gente fez o teste e somente dois estavam passando, né? Vamos lá. Rodando Passou, passou, passou e tudo passou. Belezinha. Ok. Vamos rodar então todos aqui só pra gente fazer um teste certinho. Todos aqui referentes aos nossos endpoints do CACHEMEMBER A gente dá RUN Vamos ver se vai tudo passar certinho aí porque tem aquele lance também do do do DISPOSE, né?

**[03:42]** Não tava resetando o banco, mas vamos ver. Passou, passou Passou, ok. Ok, então o que a gente tem aqui? Temos o LIST CACHEMEMBER, né? Então fechamos o LIST CACHEMEMBER, que era o nosso último UPDATE CACHEMEMBER, GET CACHEMEMBER DELETE CACHEMEMBER e CREATE CACHEMEMBER Vamos rodar todo mundo junto aqui pra ver Opa, na verdade eu acho que eu dei o DEBUG, né? Deixa eu dar o STOP aqui Saiu É, acho que agora vai de DEBUG mesmo, mas a gente a gente coloca pra rodar rapidinho Vamos lá ele vai rodar debugando, mas é só pra gente ver se tá tudo passando belezinha, ok?

**[04:34]** Vamos deixar ele rodar rodando os testes acho que a gente não vai conseguir a gente não vai conseguir ver ele rodando o teste, mas ok, tudo tranquilo aqui a gente consegue ver a completude dos testes, tá indo tá passando ok vamos ver se tá tudo certinho opa, parou em um breakpoint aqui deixa eu só tirar esse breakpoint deixar rodar não quero parar em nenhum breakpoint, né? Acabei clicando ali do lado, acabei clicando no DEBUG mas até bom que a gente vê certinho ali como estão tudo vamos ver aqui o TESTEXPLORER bom, é aqui ele mostrou que 30 testes 30 testes que a gente rodou, os 30 passaram então, perfeito, fechamos a parte da API do nosso CACHEMEMBER agora já tá tudo belezinha ok, então já tá a gente fez o endpoint pra criar, o endpoint pra detectar o endpoint pra buscar detalhes, o endpoint pra detectar e o endpoint pra atualizar, então é isso aí que a gente precisava de endpoints pro CACHEMEMBER e a gente chega ao final desse capítulo, beleza?

**[05:58]** muito obrigado pela presença até aqui, muito obrigado por estar comigo e na próxima aula a gente dá prosseguimento pros próximos videos de case na verdade a gente vai pra próxima agregação na verdade raiz de agregação e entidade que vai ser a de vídeo beleza? bom, muito obrigado e até a próxima aula, abração, valeu!

---

← [Teste da ordenação no endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a23-teste-da-ordenacao-no-endpoint-de-listagem.md) · [Introdução ao módulo de vídeos](../m15-domain-video/f336-m15-a01-introducao-ao-modulo-de-videos.md) →
