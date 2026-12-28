---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 21
titulo: "Customização de size de request no spring"
duracao: "02:51"
status: transcrita
conteudo_id: 10297
video_id: "594263b1-6e77-4e81-bf34-39b695852eb4"
temas: []
---

# Customização de size de request no spring

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Testes manuais de regressão](../m29-api-de-video/f330-m29-a20-testes-manuais-de-regressao.md) · [Boas vindas ao módulo](../m30-application-packing/f330-m30-a01-boas-vindas-ao-modulo.md) →

## Transcrição

**[00:00]** Olá, seja bem-vindo a mais uma aula, e na aula de hoje eu vou ensinar pra vocês a como customizar o Spring para aquele suporte, né, o tamanho de um conteúdo de uma requisição maior que o tamanho padrão que a gente observou nas aulas passadas no teste de regressão manual. Então, é muito simples, né, aqui no Spring. A gente vai abrir aqui a parte de Resources e vamos no Application YAML, né, aqui no Application YAML, ali embaixo, em Servlet, temos aqui algumas configurações, né, de server, temos aqui as configurações, né, Servlet, Compression, Undertow, Spring também, e aí aqui, embaixo, na parte do Spring, a gente tem o DataSource, JPA e o Revit.

**[00:49]** Então, a gente vai incluir aqui embaixo a parte de Servlet, e aí vamos incluir aqui embaixo Multipart, e aqui embaixo a gente vai incluir dois caras. Então, MaxFileSize, a gente vai colocar, por exemplo, 10 GB, é um tamanho bem grande, e MaxRequestSize, vamos colocar aqui 100 GB, para que a gente possa enviar pelo menos 10 arquivos de 10 GB, né, já que a gente tem esses endpoints aí absurdamente grandes. Beleza, é só isso, só isso já está de boa. Vamos executar aqui a aplicação de novo, então, e a gente tenta enviar essa request super longa que a gente estava tentando enviar. Então, cadê, ó, Gerenciamento de Amigos Serviços, Gerenciamento de Amigos Serviços, Gerenciamento de Amigos Serviços, Gerenciamento de Amigos Serviços, Gerenciamento de Amigos Serviços.

**[01:54]** Ó, o nosso servidor já está de pé, eu vou limpar aqui o log dele, vamos enviar essa request para ver o que acontece. Ó, Complete the Initializer, tá vendo, ele já nem reclamou do tamanho da requisição, ou seja, a configuração já aplicou, senão ele já teria lançado aquela exception de erro, e aí ele caiu no suporte do OperationException, que é justamente no método que a gente acabou não implementando, do Genera e do CastMember, aqui nos Validates. Perfeito? Então, é assim que a gente configura o tamanho da requisição aqui no Spring. Muito simples, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes manuais de regressão](../m29-api-de-video/f330-m29-a20-testes-manuais-de-regressao.md) · [Boas vindas ao módulo](../m30-application-packing/f330-m30-a01-boas-vindas-ao-modulo.md) →
