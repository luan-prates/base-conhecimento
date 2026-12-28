---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor api videos"
aula: 8
titulo: "Usar adaptador da api com status code personalizado"
duracao: "03:34"
status: transcrita
conteudo_id: 9322
video_id: "35c54b8c-e88b-4ad9-a819-85547812327d"
temas: []
---

# Usar adaptador da api com status code personalizado

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor api videos](f338-m34-refactor-api-videos.md)

← [Padronizar as keys do default resource da api](../m34-refactor-api-videos/f338-m34-a07-padronizar-as-keys-do-default-resource-da-api.md) · [Criar e usar helpers no laravel](../m34-refactor-api-videos/f338-m34-a09-criar-e-usar-helpers-no-laravel.md) →

## Transcrição

**[00:00]** o que nós podemos fazer agora que é interessante, nós já criamos aqui o nosso método JSON que pega o nosso objeto e já faz a conversão dele para JSON, retornando exatamente, passando justamente para o nosso default resource, eu vou aplicar esse mesmo padrãozinho aqui nos outros, onde eu tiver que retornar apenas uma instância, ou seja, apenas um registro, o que a gente faz nesses outros, eu vou fazer isso, e aqui agora a gente tem exatamente um problema, não um problema, mas por quê? Porque o nosso CREATET ele vai dar um response de full, que é o response de full, com status code de 200, porém no nosso CREATET a gente espera exatamente um response do tipo 201 então se eu faço isso daqui, vou até fazer um return aqui em cima, sem perder alguém já tem? Então returna, isso daqui já quebra, por quê?

**[00:49]** Porque ele vai dar um response de 200, por mais que isso aqui funcione, o response vai ser 200 vamos testar, link no nosso video API test, vou link no nosso CREATET e veja que ele falhou, por quê? Ele deu um status de 200, embora inserido no banco o status code veio errado, então o que a gente tem que fazer? Vou dar uma refatorada no nosso adapter, que é o nosso JSON aqui, e aqui no receboobjeto, eu vou receber aqui também o status code, vamos receber um inteiro, chamado statusCode, e eu vou deixar o statusCode de full de 200, de forma que eu não obrigo a passar esse valor, e aqui nesse nosso default response, eu faço simplesmente o que a gente fez aqui, acertando o statusCode, simplesmente copio ali, e aqui eu passo o statusCode, aqui por default vai ser sempre 200, pronto, nosso JSON está ok, e agora eu recebo o statusCode, agora no nosso video controller, posso deletar isso daqui, só que aqui eu vou passar o statusCode específico deste caso aqui, deixa eu dar um CTRL X no statusCode 201, e aqui eu passo, eu tirei da parte errada, acabei no fim que

**[02:35]** eu perdi a área de transferência, não tem problema, então aqui a gente faz o nosso return, APIAdapter, no nosso método estático JSON, aqui eu passo o data, o response, e eu passo o statusCode, pronto, mais fácil, vou rodar o teste aqui, ver se não quebrou nada, perfeito, volta aqui no nosso adapter, e no nosso video controller, e eu vou fazer esse response para todos, então no update, vou retornar aqui agora, utilizando o nosso adapter, então veja, estou utilizando o adapter, em todos, eu não preciso passar no statusCode, pode ser o default, no destroy não preciso, porque lá é um response no content, então se eu rodar os testes aqui, o último é o perfeito, exatamente como tem que ser, então é isso aí, e bora para a nossa próxima aula.

---

← [Padronizar as keys do default resource da api](../m34-refactor-api-videos/f338-m34-a07-padronizar-as-keys-do-default-resource-da-api.md) · [Criar e usar helpers no laravel](../m34-refactor-api-videos/f338-m34-a09-criar-e-usar-helpers-no-laravel.md) →
