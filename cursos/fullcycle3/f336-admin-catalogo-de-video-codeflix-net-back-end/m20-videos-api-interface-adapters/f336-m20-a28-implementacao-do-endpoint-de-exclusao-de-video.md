---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos API - Interface Adapters"
aula: 28
titulo: "Implementação do endpoint de exclusão de vídeo"
duracao: "05:36"
status: transcrita
conteudo_id: 11044
video_id: "62fe8129-4847-4655-b939-799058b0fbf0"
temas: []
---

# Implementação do endpoint de exclusão de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos API - Interface Adapters](f336-m20-videos-api-interface-adapters.md)

← [Teste do endpoint de exclusão de vídeo com Id não cadastrado](../m20-videos-api-interface-adapters/f336-m20-a27-teste-do-endpoint-de-exclusao-de-video-com-id-nao.md) · [Adicionanado novas validações nos testes de exclusão de vídeo](../m20-videos-api-interface-adapters/f336-m20-a29-adicionanado-novas-validacoes-nos-testes-de.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. E nessa aula nós iremos finalmente criar a implementação do nosso método de exclusão de vídeo lá no nosso Vídeos Controller, pessoal. Uma vez que nós já finalizamos os testes end-to-end para exclusão de vídeo. Então nós vamos abrir o nosso Vídeos Controller e aqui no final dessa classe nós iremos criar um novo método. Esse método precisa ser assíncrono e ele retornará uma task de um IActionResult. Nós chamaremos esse método de DeleteVideo. Beleza. Nós vamos aqui adicionar os annotations correspondentes. Então, nós vamos adicionar HTTP DELETE, que é o tipo desse método HTTP. Beleza. Nós vamos dizer que nós iremos receber um ID na rota dessa requisição, desse método. Nós também iremos dizer que essa API ou esse endpoint produzirá um response type com status code. Status codes.

**[01:01]** Quatrocentos... Na verdade, duzentos e quatro, pessoal. Desculpa, duzentos e quatro. No content. Nós não vamos passar um tipo específico aqui, como nós passamos para os demais testes, como aqui nós temos, por exemplo, API Response de vídeo, Moral Output para atualização de vídeo. Nós não vamos fazer isso, porque aqui, como o próprio status code já diz, é sem conteúdo. Nós estamos retornando um body vazio, uma vez que nós excluímos o vídeo, então não há porquê retorná-lo, beleza? Porém, nós temos também um cenário, pessoal, que nós inclusive testamos na aula anterior, que é o seguinte, nós vamos precisar retornar um problem details quando o nosso status code for 404, que significa not found, ou seja, o ID que o usuário nos enviou e não foi encontrado no nosso banco de dados. Beleza, então aqui como parâmetro nós vamos receber da nossa rota, from out, um guide, nós daremos o nome de ID, e um cancellation token, já que nós estamos trabalhando com método assíncrono. E agora é bem simples, né? Basta nós chamarmos o nosso mediator, que tem um método send, send assíncrono, que por sua vez envia um delete video input, Aqui nós precisamos passar o id recebido como parâmetro e o cancellation token. E perfeito. Nós já estamos chamando aqui o nosso use case para exclusão de vídeo e agora basta simplesmente nós retornarmos um no content. E é isso, pessoal. Esse daqui é o endpoint de exclusão de vídeo. Vamos dar um build aqui na nossa solution.

**[02:51]** para verificar se o projeto, na verdade, está compilando. E agora basta nós executarmos todos os três casos de teste que nós geramos para esse endpoint específico. Vamos esperar aqui que o projeto compile novamente, que a nossa API suba e que os testes sejam executados. Temos um caso de teste para uma exclusão de vídeo simples, básico, um caso de teste para exclusão de vídeo com relacionamentos e um caso em que o ID do vídeo não é encontrado, e todos os testes passaram. Porém, vocês aí já podem ter percebido que nós esquecemos de um passo muito importante nos nossos testes, né, pessoal? Nós não definimos ali nos nossos testes que, quando um vídeo for excluído, as mídias também precisam ser excluídas lá do nosso provedor, lá do nosso GCP, Google Cloud Provider. Por quê? Sempre que nós excluímos um vídeo, nós estamos chamando o nosso Storage Client Service para excluir tanto o trailer quanto a mídia principal do vídeo quando esses estejam definidos. E eles estão definidos. E aí já percebemos algo bastante estranho, né? Nós não verificamos se essas mídias foram excluídas, porém nós deveríamos ter recebido um erro, certo? Porque nós não estamos aqui com as credenciais definidas, Então, nós estamos, inclusive, passando um path de uma mídia inválida, que não está lá no nosso GCP. Então, de todas as formas, nós deveríamos receber um erro aqui e nós não estamos recebendo o erro, o que é bastante estranho. Então, nós vamos precisar investigar isso, entender o que está acontecendo, complementar os nossos testes e corrigir o nosso use case, caso esteja incorreto. Vamos só dar uma olhada aqui no use case dele de vídeo. E nós temos aqui, pessoal,

**[04:46]** Na linha 32, quando o trailer não é nulo, nós precisamos excluir o trailer, chamando o nosso storage service, e a mesma coisa para a mídia. Nós deveríamos também fazer a mesma coisa para as imagens, então nós já temos aqui um ponto que nós precisamos complementar, mas nós iremos primeiro trabalhar nos nossos testes, e em seguida nós iremos ajustar aqui o nosso use case de exclusão de vídeo, e entender por que nós não tivemos uma exceção nesses dois testes que nós executamos aqui. Para esse terceiro caso aqui, quando nós temos um erro 404, está certo, nós não temos que mudar nada aqui, porque a exceção acontece aqui, na hora de buscar o vídeo do repositório. Ele nem chega a chamar o nosso Storage Service. Beleza, pessoal? Nós vamos fazer todos esses ajustes na próxima aula. Eu espero que vocês tenham gostado. Vejo vocês lá.

---

← [Teste do endpoint de exclusão de vídeo com Id não cadastrado](../m20-videos-api-interface-adapters/f336-m20-a27-teste-do-endpoint-de-exclusao-de-video-com-id-nao.md) · [Adicionanado novas validações nos testes de exclusão de vídeo](../m20-videos-api-interface-adapters/f336-m20-a29-adicionanado-novas-validacoes-nos-testes-de.md) →
