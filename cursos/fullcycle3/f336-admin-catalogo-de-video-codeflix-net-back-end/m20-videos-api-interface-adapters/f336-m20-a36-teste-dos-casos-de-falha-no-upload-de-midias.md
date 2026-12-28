---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos API - Interface Adapters"
aula: 36
titulo: "Teste dos casos de falha no upload de mídias"
duracao: "06:40"
status: transcrita
conteudo_id: 11052
video_id: "df4ea88b-6e7a-4e9e-bef1-1318a4905d56"
temas: []
---

# Teste dos casos de falha no upload de mídias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos API - Interface Adapters](f336-m20-videos-api-interface-adapters.md)

← [Teste dos casos de sucesso do upload do trailler e do mídia principal do vídeo](../m20-videos-api-interface-adapters/f336-m20-a35-teste-dos-casos-de-sucesso-do-upload-do-trailler.md) · [Implementação do endpoint de atualização de mídia de video](../m20-videos-api-interface-adapters/f336-m20-a37-implementacao-do-endpoint-de-atualizacao-de-midia.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. E nessa aula eu gostaria de construir com vocês os cenários de teste de falha. Os cenários onde o usuário envia alguma informação incorreta para o nosso endpoint. Então o nosso endpoint faz a tratativa desse erro e nos retorna uma mensagem de erro correspondente e que seja clara para o usuário do que aconteceu. Beleza? O primeiro caso de teste, pessoal, que nós iremos criar, se chamará Error 422. When MediaType is invalid. Is invalid. Que é o seguinte, quando nós enviarmos aqui, pessoal, para o nosso endpoint, uma MediaType inválida, seja lá o que for, não sei, por exemplo, Thumb, nós definimos aqui que o correto seria Thumbnail, então se o usuário nos envia Thumb, abreviado, o nosso endpoint não vai conseguir fazer o mapeamento, então deve ser retornado uma mensagem de erro dizendo que o MediaType é inválido, e seja lá qual for o valor. Se for diferente desses cinco valores aqui que nós especificamos, então, a nossa API deve retornar uma mensagem de erro e o status code 422. Beleza? Então vamos lá. Vamos aqui definir o nosso fact-trait, para esse caso específico. Vamos atualizar o display name do nosso teste, de acordo com o nome do método que nós criamos. Perfeito. Nós vamos aqui adicionar uma lista de vídeos no nosso banco de dados, como nós fizemos para todos os demais testes. Nós vamos precisar também de um vídeo válido, então eu vou pegar aqui o vídeo ID também de número 2, né? Por que não? Poderíamos escolher outro, mas não tem necessidade. Agora nós precisamos de um Media Type. Beleza. E o Media Type, pessoal, eu vou colocar aqui Thumb, que foi o exemplo que eu dei para vocês de um tipo inválido.

**[01:58]** Nós vamos precisar gerar um arquivo também. Então nós vamos aqui chamar o nosso GetValidMediaFileType. Poderia ser o GetValidImageFileType. Vamos até colocar imagem porque nós estamos falando aqui de Thumb. E agora nós já podemos chamar o nosso endpoint, né? Nós vamos chamar aqui da mesma forma como nós fizemos para os demais casos de teste. Passando o VideoID, o MediaType, e o file, porém ao invés de nós esperarmos aqui um objeto qualquer, agora nós esperamos um problem details. Beleza? Nós vamos fazer também algumas validações básicas. O nosso response não deve ser nulo, o nosso status code deve ser 422, que é unprocessable entity, e o nosso output não deve ser nulo. Então eu vou copiar essas três validações aqui e eu vou ajustá-las. Aqui o status code deve ser unprocessable entity, E o nosso output, ele deve não ser nulo. Então, should not be null. Perfeito. Então, o que esse output deve conter, pessoal? Vamos lá. Output.type Como nós sempre fazemos para o nosso problem details, nós verificamos o type. should be Quando nós temos o E402, o type ele vem como unprocessable entity. Perfeito. E agora nós precisamos validar o nosso detail. E o detail, pessoal, nós vamos definir no mapeamento que nós fizermos entre o media type e o nosso use case input, que nós precisamos transformar o que o usuário está nos enviando no use case input.

**[03:51]** e o useCaseInput que nós temos aqui para o upload de mídias, se nós dermos uma olhada, o uploadMidiasInput, ele possui essas propriedades aqui. Então, quando o usuário nos enviar um media type banner, nós precisamos setar a propriedade bannerFile e videoId. O videoId é a única propriedade que não é opcional, que é obrigatória, certo? Bom, quando o usuário nos enviar algo que não seja válido, uma mídia que não seja válida, nós teremos a seguinte mensagem. Nós vamos defini-la aqui e depois nós precisamos referenciá-la quando nós estivermos fazendo essa validação. Nós teremos, entre aspas simples, MediaType is not a valid MediaType. Então nós repetimos o valor que o usuário nos enviou e dizemos de forma explícita que esse valor não é válido. É isso, pessoal.

**[04:43]** Para essa validação específica nós não temos mais nada aqui a ser adicionado. Agora nós vamos replicar esse caso de teste aqui. E nós vamos testar o caso em que a nossa API nos retorna 404. Isso acontece quando video ID is not found. Quando o ID do vídeo não é encontrado. Então nós estamos enviando, ao invés de pegar aqui um ID da nossa lista de exemplos, nós estamos enviando um guide qualquer, um ID que não existe no nosso banco de dados, certo? Nós vamos mudar aqui para banner, então banner é o media type correto, porém agora nós estamos enviando um vídeo ID que não existe. Aqui nós vamos esperar também um problem details, porém ao invés de um processable entity nós teremos um not found, beleza? E agora nós vamos verificar aqui quais são Qual é o type e o detail para esse caso específico de erro. Nós podemos utilizar algum outro caso de teste aqui, por exemplo, o Update Vídeo. Vamos olhar aqui o Update Vídeo. Onde nós também temos um caso de teste semelhante a esse. Então vamos ver aqui. Erro 422. Erro 400 e... Cadê o 404? Vamos ver se nós temos. Erro 404, isso. Quando o vídeo é de Not Found, exatamente igual.

**[06:12]** E aqui o type e o detail continuam sendo o mesmo. Nós vamos manter até porque esse detail aqui, ele é a mensagem de erro que vem lá do nosso repositório. Então por isso que é a mesma mensagem de erro sempre. Vamos lá, agora nós vamos colar aqui o nosso upload medias API test. E é isso pessoal, esses daqui são cenários de erro que nos importam para os testes end-to-end. Eu espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Teste dos casos de sucesso do upload do trailler e do mídia principal do vídeo](../m20-videos-api-interface-adapters/f336-m20-a35-teste-dos-casos-de-sucesso-do-upload-do-trailler.md) · [Implementação do endpoint de atualização de mídia de video](../m20-videos-api-interface-adapters/f336-m20-a37-implementacao-do-endpoint-de-atualizacao-de-midia.md) →
