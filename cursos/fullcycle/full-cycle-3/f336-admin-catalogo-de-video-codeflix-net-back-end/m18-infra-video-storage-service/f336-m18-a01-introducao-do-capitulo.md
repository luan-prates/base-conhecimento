---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra Video - Storage Service"
aula: 1
titulo: "Introdução do capítulo"
duracao: "02:19"
status: transcrita
conteudo_id: 10776
video_id: "32bafcc2-4c41-4b0c-87b0-d86240feba00"
temas: []
---

# Introdução do capítulo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra Video - Storage Service](f336-m18-infra-video-storage-service.md)

← [Encerramento do capítulo](../m17-videos-repository/f336-m17-a39-encerramento-do-capitulo.md) · [Criação de Recursos no GCP](../m18-infra-video-storage-service/f336-m18-a02-criacao-de-recursos-no-gcp.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. O meu nome é Igor e de agora em diante eu estarei guiando vocês pelo desenvolvimento do microserviço Admin no catálogo de vídeos até a sua conclusão. Eu trabalho há mais de oito anos com desenvolvimento de software e em todos esses anos a principal linguagem de programação que eu tenho utilizado no meu dia-a-dia é o C-Sharp, portanto eu já possuo uma certa familiaridade com o .NET, tenho trabalhado em projetos para grandes empresas como o Itaú, XP Investimentos e mais recentemente aceitei o desafio de trabalhar para uma empresa estrangeira, a Byresdev, onde eu tenho aprendido bastante e é justamente esse o meu objetivo, compartilhar todo o conhecimento adquirido nesses anos trabalhando com desenvolvimento de software com vocês e eu espero que vocês gostem, tá bom pessoal?

**[00:49]** Além de me apresentar o objetivo dessa aula também é dar uma breve introdução sobre o que nós veremos no decorrer deste módulo. Não sei se vocês lembram, mas nos use cases que nós criamos relacionados a entidades de vídeo, nós tínhamos em alguns deles uma interface e storage service, que nós estávamos chamando quando nós precisávamos armazenar as nossas mídias, o vídeo em si, o trailer, banner, thumb, então todas essas mídias nós não estávamos enviando para o nosso repositório, porque o nosso repositório na verdade persiste os dados no banco de dados relacional MySQL e esse tipo de storage não é muito adequado para as mídias que nós queremos salvar, portanto nós vamos implementar esse serviço de storage fazendo a integração com o GCP Storage, que é um serviço adequado e ideal para o que nós precisamos fazer, que é armazenar essas mídias de uma forma segura, de uma forma que nós consigamos acessar a qualquer momento, de forma simples na cloud, beleza?

**[01:53]** Eu vou mostrar para vocês todo o processo, desde a criação de uma conta no GCP, criação de um projeto, criação de buckets, criação de contas de serviço e como nós conseguimos atribuir permissões a essas contas de serviço, como nós conseguimos configurar o client do GCP no nosso projeto, então vai ser muito legal, é desafiador, porém é muito interessante, eu creio que vocês vão gostar e vejo vocês na próxima aula.

---

← [Encerramento do capítulo](../m17-videos-repository/f336-m17-a39-encerramento-do-capitulo.md) · [Criação de Recursos no GCP](../m18-infra-video-storage-service/f336-m18-a02-criacao-de-recursos-no-gcp.md) →
