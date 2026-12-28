---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Gateway de Vídeo"
aula: 5
titulo: "Testes de Integração do DeleteVideo"
duracao: "03:36"
status: transcrita
conteudo_id: 12735
video_id: "e2b37163-e781-4bb9-864e-7b30fbc885fd"
temas: []
---

# Testes de Integração do DeleteVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Gateway de Vídeo](f337-m19-gateway-de-video.md)

← [Implementação do SaveVideo](../m19-gateway-de-video/f337-m19-a04-implementacao-do-savevideo.md) · [Implementação do DeleteVideo](../m19-gateway-de-video/f337-m19-a06-implementacao-do-deletevideo.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e como eu já adiantei na aula anterior, na aula de hoje nós iremos começar a trabalhar com o Delete Async lá no repositório de vídeo. Portanto, como primeiro passo, nós iremos primeiro criar os testes de integração. Nós vamos aqui na pasta vídeo do projeto de testes de integração, criar aqui um novo diretório que será o diretório DeleteVideo. E aqui dentro nós teremos uma classe que será a classe DeleteVideoTeste. E nós teremos dois cenários. O primeiro cenário é um cenário de sucesso, onde nós criamos ali uma lista de vídeo-models, nós enviamos essa lista lá para o Elasticsearch, nós salvamos, nós iremos criar uma lista de 10 entidades, de 10 vídeo-models, na verdade. Nós iremos escolher um desses itens de forma aleatória, um desses IDs, e iremos pedir para que o nosso Use Case exclua esse vídeo com esse ID específico.

**[00:52]** E bom, o resultado esperado é que nós recebamos um output de sucesso, que a gente não tenha nenhuma exceção sendo lançada, e também que o vídeo, que o documento, de fato tenha sido excluído lá do Elasticsearch. Outro cenário é o cenário onde nós temos também uma lista de vídeos lá, uma lista de documentos lá no Elasticsearch, porém nós enviamos um ID que não existe para o nosso Use Case. Nesse caso, nós esperamos que uma exceção seja lançada. Vamos lá. Eu já vou copiar aqui toda a implementação desses dois cenários específicos. É uma implementação simples, algo que nós já fizemos também para as outras entidades, e nós teremos aqui o seguinte. Nós temos a nossa Vídeo Test Feature, claro, eu vou importar o Using dela, e também vou referenciar a nossa Collection aqui.

**[01:38]** Então, eu vou colocar Collection, e o nome da nossa Collection é o nome da parte da Feature. Beleza? Deixa eu fechar para melhorar a visualização. Como eu já adiantei, primeiro nós temos aqui uma lista de vídeos, que nós chamamos de Vídeos Example. Nós indexamos todos esses vídeos no Elasticsearch, então nós criamos um Delete Video Input com um desses vídeos. Nós pegamos aqui o vídeo no índice número 3, obtemos o ID desse vídeo, então enviamos para o Mediator. Nós então fazemos o seguinte, verificamos se o vídeo foi de fato excluído. Para isso, nós executamos novamente, ou na verdade nós utilizamos novamente o Elastic Client, utilizamos o GetAsync para obter o vídeo com o ID input.id. Nesse caso, nós esperamos que o found seja igual a false, ou seja, que não haja nenhum documento com esse ID.

**[02:28]** E é esse o resultado que nós esperamos aqui. Para o cenário de erro, nós temos aqui um setup bem semelhante, com a única diferença de que no Delete Video Input, nós enviamos um New Guide, ou seja, é um ID que não está lá no Elasticsearch. Nesse caso, nós esperamos que ao enviar o nosso input para o Use Case, através do Mediator, a gente receba uma exceção. É por isso que nós verificamos aqui que a nossa Action deve lançar uma Not Found Exception com a mensagem Vídeo, o ID correspondente, Not Found, ou seja, vídeo não encontrado. Beleza? Aqui nós temos um método dispose, que exclui todos os documentos do Elasticsearch. Mas, para garantirmos que esse método será chamado, nós precisamos que esta classe implemente o Idisposable.

**[03:15]** Certo? Então nós temos aqui a nossa classe de testes de integração para o Delete Video, e na próxima aula nós faremos a implementação desse método lá no repositório, para que a gente veja todos esses dois testes funcionando, sendo executados com sucesso. Espero que vocês tenham gostado. Vejo vocês na nossa próxima aula.

---

← [Implementação do SaveVideo](../m19-gateway-de-video/f337-m19-a04-implementacao-do-savevideo.md) · [Implementação do DeleteVideo](../m19-gateway-de-video/f337-m19-a06-implementacao-do-deletevideo.md) →
