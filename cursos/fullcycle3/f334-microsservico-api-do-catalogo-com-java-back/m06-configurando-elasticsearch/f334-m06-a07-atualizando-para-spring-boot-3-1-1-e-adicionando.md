---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Configurando ElasticSearch"
aula: 7
titulo: "Atualizando para spring boot 3.1.1 e adicionando testcontainers"
duracao: "04:35"
status: transcrita
conteudo_id: 11166
video_id: "3c0a0609-c426-49ee-8381-aedf370b270b"
temas: []
---

# Atualizando para spring boot 3.1.1 e adicionando testcontainers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Configurando ElasticSearch](f334-m06-configurando-elasticsearch.md)

← [Configuração de testes integrados sem elasticsearch](../m06-configurando-elasticsearch/f334-m06-a06-configuracao-de-testes-integrados-sem.md) · [Configuração de testes integrados do elasticsearch com testcontainers](../m06-configurando-elasticsearch/f334-m06-a08-configuracao-de-testes-integrados-do.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai fazer um rápido update do Spring, porque no Spring 3.1 veio com um suporte nativo, um suporte mais endossado para o testcontainer e a gente vai fazer essa atualização rapidinha aqui então para poder já começar o testcontainer do jeito certo, do jeito mais atualizado. Então a gente está na versão do Spring Boot 3.0.6, esse cara aqui está reclamando que tem uma vulnerabilidade nessa versão de auto-configuration e aqui a gente está na 3.18, então vou abrir aqui o meu navegador, eu acho que eu já tenho o testcontainer aberto com a versão mais recente que é a 3.18.3, então deixa eu atualizar aqui para 3.

**[00:52]** O Spring Boot, vamos ver qual que é a versão mais recente aqui no Maven Repository, colocar qualquer uma aqui, é a 3.1.1, então 3.1.1 e agora a gente tem o Spring Boot testcontainer também, Spring Boot testcontainer, cadê você, eu acho que é traço, traço, o filtro está meio ruim aqui, não está trazendo o cara que a gente quer, vamos ver aqui, Spring Boot testcontainer, cadê, cadê, cadê, testcontainer, bom vamos aqui, vamos aqui que a gente testa, é só mudar esse finalzinho para testcontainers, vamos dar um refresh para ver se é isso mesmo, mas eu tenho quase certeza que é, beleza, já deu o cinque aqui no projeto, vamos só ver se ele trouxe essa lib do testcontainers, Spring Boot testcontainers, trouxe sim, então beleza, é uma lib tão nova que nem o indexador do Maven está funcionando direito e nem o Google ali, para vocês verem, mas beleza, já atualizamos o projeto, agora o que eu vou

**[02:36]** fazer aqui, eu vou rodar todos os testes para garantir que tudo está passando com sucesso e a missão desse vídeo era só esse mesmo, trazer o testcontainer aqui que a gente vai utilizá-lo, é, opa, deu, quebrou um testezinho aqui, vamos ver, variable input has an invalid expected string input, será que é isso aqui? Não, não é esse né, ele está reclamando, bom, a gente vai ter que dar uma olhadinha aqui, ele estava esperando string, fui string, aqui, vamos ver se ele vai passar, agora sim, ele não deixou, ele só pode enviar strings, ele não suporta outra coisa aqui, ok, ele passou a validar, acho que não deveria validar nas versões anteriores, como atualizei o string, devem estar atualizados também, pode

**[04:21]** ser que adicionar uma validação aí, ok, os testes continuam passando com sucesso e versão do string atualizada, então por hora é isso, vejo vocês na próxima aula.

---

← [Configuração de testes integrados sem elasticsearch](../m06-configurando-elasticsearch/f334-m06-a06-configuracao-de-testes-integrados-sem.md) · [Configuração de testes integrados do elasticsearch com testcontainers](../m06-configurando-elasticsearch/f334-m06-a08-configuracao-de-testes-integrados-do.md) →
