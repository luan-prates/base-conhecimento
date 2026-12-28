---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 11
titulo: "Implementando o endpoint de delete de vídeo por id"
duracao: "02:51"
status: transcrita
conteudo_id: 10278
video_id: "29c1fdda-780d-48cf-af1c-8bada8618902"
temas: []
---

# Implementando o endpoint de delete de vídeo por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Testes integrados do endpoint de delete de vídeo por id](../m29-api-de-video/f330-m29-a10-testes-integrados-do-endpoint-de-delete-de-video.md) · [Testes integrados do endpoint de listagem de vídeo](../m29-api-de-video/f330-m29-a12-testes-integrados-do-endpoint-de-listagem-de-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai implementar o deleteById, que é o método talvez mais simples que a gente tem aqui no nosso CRUD, o de todos os domínios. Então, bora lá. Sem mais delongas, vou apertar shift, shift aqui e vou pular para a Video API. Lá embaixo, a gente vai criar o método com o retorno void, deleteById, e ele recebe aqui o path variable, nameId, stringId, aqui a gente vai colocar, vamos copiar esses dois caras aqui, trazer para cá, então, deleteAVideoByIdIdentifier, 204 no content, vídeo deleted, eu vou omitir o successfully, porque pode ser que o vídeo nem estava lá, então a operação foi concluída, vídeo deletado, 404 não vamos jogar, porque se não tiver vídeo não tem problema, 422 também não, e 500, caso dê algum erro genérico, então, deleteMappingValueId, e a gente até pode colocar aqui já, então, responseStatus, no content, caso que ele termine sem lançar

**[01:47]** alguma exceção. Vamos agora, shift, shift, vídeoController, e trazer aqui o private, final, deleteVideoUseCase, alt, enter, addConstructorParameter, final, e aqui, object.requiresNoneNull, e vamos trazer aqui, deleteById, beleza, final, dis.deleteVideoById, executeId, aqui, show de bola, vamos executar agora o nosso teste, para garantir que está tudo certo, esse é um teste bem dummy, não tem muito como errar aqui, e não deu outra, então, o teste passou com sucesso, não tem muito segredo, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de delete de vídeo por id](../m29-api-de-video/f330-m29-a10-testes-integrados-do-endpoint-de-delete-de-video.md) · [Testes integrados do endpoint de listagem de vídeo](../m29-api-de-video/f330-m29-a12-testes-integrados-do-endpoint-de-listagem-de-video.md) →
