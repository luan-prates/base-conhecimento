---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 19
titulo: "Teste e2e e upload das imagens do video"
duracao: "05:57"
status: transcrita
conteudo_id: 9211
video_id: "b298e7ef-69e1-464d-8f2d-5705345b2df2"
temas: []
---

# Teste e2e e upload das imagens do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Teste e2e e upload do trailer do video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a18-teste-e2e-e-upload-do-trailer-do-video.md) · [Deletar arquivos após os testes](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a20-deletar-arquivos-apos-os-testes.md) →

## Transcrição

**[00:00]** Agora então o que a gente vai fazer? Nós vamos fazer o upload das imagens, que é no caso a thumb, o banner, a thumbhalf e coisas do tipo. Então pra gente conseguir simular esse teste, eu poderia utilizar esse mesmo arquivo aqui, porque o tipo pra gente, ele pode estar sem problema, dependendo da avaliação que a gente aplica ali no domínio, mas por enquanto é ok. Mas o que é que eu vou fazer até mesmo pra já pensar nesse próximo passo? Então eu vou criar aqui um image, file, image video file, vamos criar uma imagem fake, vou até copiar essa linha aqui, só que esse cara aqui vai ser do tipo, posso até fazer assim, fake image, pra não ter que passar type nem nada do tipo, ou posso passar até dimensões, veja que legal, vou chamar ele aqui de image.png, é um tipo permitido. Então pra esse caso aqui eu já vou passar o nosso banner, vou pegar aqui o nosso image, vou pegar o mesmo image tanto pra banner quanto pra thumb, tá tudo, vou enviar o nosso thumb, thumb, eu só vou deixar com o prefixo file mesmo, porque eu vou olhar os contratos do front-end lá, ou seja, como o front-end está preparado pra trabalhar, todos esperam com o sufixo file, então eu vou colocar o sufixo file sem problema. Como eu mudei, tem que mudar aqui também, mudar aqui ó, para file, e video file, perfeito. Então eu volto

**[01:49]** pra cá, então eu tô passando o nosso banner, o thumb, agora eu passo só o thumb health, thumb health, e os três eu passei a imagem, beleza. Tem aqui o nosso video controller, então vamos pegar nossas outras variáveis, pode ficar ficando bem verboso, então vamos agora passar o nosso banner file, nossa variável de banner file, pra ter um nome bem coerente, file, vamos agora criar aqui o nosso thumb file, e por último, o thumb health, thumb health, file, thumb health, perfeito. Então eu criei todos aqui, e agora eu passo simplesmente passando o nosso título de entrada, vamos mandar primeiro o nosso banner, vamos mandar agora o thumb, e agora vamos mandar o nosso thumb health, thumb health, e agora eu vou

**[03:31]** o nome certinho aqui, tá perfeito, agora a gente passou todos pra cá, já vem aqui o nosso resource, e já manda aqui os nossos variáveis, então vamos retornar aqui o nosso vídeo, aí depois tem que conferir também no contrato do front-end, ou seja, como que o front-end vem implementado, isso aqui retorna o resource que ele espera, vídeo-pass, enfim, depois é algo mais simples, vamos tentar marcar o banner, o banner file, o valor de pool, aí nós temos o thumb, thumb, e temos o thumb health, perfeito, e agora por último a gente faz as exceções, agora vamos pegar o thumb, banner, pegar o thumb, como é que eu deixei aqui, no resource, aqui é interessante deixar com este padrão, perfeito, então eu vou verificar se fez o upload dos 5 arquivos, pra verificar, antes de rodar o teste, o que é que eu vou fazer, vou diretar aqui, tudo está dentro de app, beleza, vejo que nosso

**[05:13]** app está limpo aqui, vou rodar este teste, fez o upload certinho, e está aqui os nossos 5 arquivos, os 2 vídeos e as 3 imagens, então funcionou, funcionou perfeito, então com isso a gente conseguiu garantir que está fazendo o upload dos arquivos, tanto as duas mídias de vídeo, e também das 3 imagens do vídeo, então veja que eu mando isso para o meu controller, meu controller manda para o user case, meu user case faz o que eu tenho que fazer, ou seja, delega isso para quem a gente quer delegar, e no final das contas a gente consegue usar o nosso response através do nosso video resource, então veja que todo o nosso fluxo está funcionando certinho e principalmente respeitando sempre os princípios da arquitetura limpa, sem nenhuma camada violar a outra, é isso aí, e bora para a nossa próxima aula.

---

← [Teste e2e e upload do trailer do video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a18-teste-e2e-e-upload-do-trailer-do-video.md) · [Deletar arquivos após os testes](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a20-deletar-arquivos-apos-os-testes.md) →
