---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Vídeo"
aula: 1
titulo: "Introdução"
duracao: "04:13"
status: transcrita
conteudo_id: 12718
video_id: "1d38924b-a03f-4656-b1c4-82ac3c4aa9db"
temas: []
---

# Introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Vídeo](f337-m18-agregado-de-video.md)

← [Testes manuais](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a06-testes-manuais.md) · [Criação de fixture para testes unitários](../m18-agregado-de-video/f337-m18-a02-criacao-de-fixture-para-testes-unitarios.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais um módulo aqui do nosso curso e neste módulo nós começaremos a falar sobre a entidade de vídeo e nós trabalharemos mais especificamente nas camadas de domínio e de aplicação. Bom, antes que a gente comece a criar os nossos testes, antes que a gente comece a pensar na criação dessa entidade de vídeo, eu gostaria de mostrar pra você algumas diferenças que nós teremos em relação ao Admin do catálogo de vídeos. Então eu estou aqui com a classe Vídeo aberta, a classe que nós criamos lá no outro microserviço, no microserviço do Admin, e eu estou aqui com todas as propriedades e métodos que essa classe tem. Bom, nós teremos aqui algumas alterações, nós teremos, claro, primeiramente o ID na própria classe, já que nós não temos um Aggregate Root, assim como nós fizemos para todas as outras classes, porém nós temos aqui duas flags, que são as flags Opened e Published.

**[00:51]** Essa Opened indica se o filme já foi lançado ou não, e essa Published indica se o filme foi publicado ou não na nossa plataforma, porque às vezes o administrador pode cadastrar um filme, mas esse filme vai ficar disponível somente no dia seguinte ou somente daqui a alguns dias, tá? Essas duas flags têm essa diferenciação. E bom, para o nosso caso, para o cenário do microserviço da listagem de vídeos lá no catálogo de vídeos, nós não precisamos dessas duas flags, tá? Por quê? Porque nós estamos interessados somente nos vídeos que já foram lançados e que já foram publicados na plataforma, tá? Então nós vamos ouvir aos eventos de alteração lá nos registros de vídeo, lá nos registros da tabela de vídeo, porém nós vamos salvar os vídeos somente quando eles já estiverem abertos e publicados.

**[01:47]** Então nós nem precisamos aqui dessas duas flags, tá? Porque nós sabemos que se eles estão lá é porque eles estão abertos e publicados. E o que que acontece? Quando nós recebermos um evento de alteração, por exemplo, de um vídeo, que a gente já tenha lá no nosso catálogo de vídeos, mas alguma dessas flags for false, nós precisamos excluir o vídeo, porque imagine um cenário em que por acidente o admin do catálogo de vídeos salva um vídeo e coloca published e opened como true, mas na verdade ainda não deveria ter sido publicado. Então logo em seguida ele vai lá e altera pra false, ele faz um update e altera pra false. Bom, nesse caso, o primeiro evento fez com que a gente salvasse o vídeo lá no Elasticsearch.

**[02:34]** O segundo evento, que é o evento de correção, deve fazer com que a gente exclua o vídeo, tá? Então nós precisamos estar cientes dessas alterações, nós precisamos manipular essas condições lá no nosso código pra que a gente tenha uma consistência no nosso microserviço, tá? Além disso, algumas outras alterações que nós teremos estão relacionadas às mídias, tá? Porque aqui nós temos, por exemplo, o image, que possui simplesmente o path, tá? Ele é um single value, single value object, então nós não precisamos necessariamente o value object lá no nosso microserviço, já que nós estamos trazendo aqui uma abordagem mais simples pra esse microserviço, já que ele é mais orientado a dados, tá? E nós temos aqui o media, esse sim possui mais propriedades, além do file path, possui o encoded path e o status.

**[03:22]** Mas nós não precisamos nem do file path, nem do status, tá? Porque nós estamos interessados simplesmente nas mídias que já foram encodadas, que já estão prontas para serem utilizadas. Então sempre nós vamos obter o encoded path. Nesse caso, basta nós termos ali uma propriedade do tipo string com a URL dessa mídia, no caso do vídeo em si, do filme e do trailer, tá? Então todas essas propriedades, elas deixarão de ser value objects e passarão a ser strings, tá? E bom, eu acho que é isso, tá? As alterações que nós teremos serão essas, são alterações simples, mas que é importante nós ficarmos cientes delas antes de nós começarmos a trabalhar com os testes e a desenvolver as nossas classes, tá?

**[04:09]** Eu espero que você esteja gostando e nós nos vemos na nossa próxima aula.

---

← [Testes manuais](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a06-testes-manuais.md) · [Criação de fixture para testes unitários](../m18-agregado-de-video/f337-m18-a02-criacao-de-fixture-para-testes-unitarios.md) →
