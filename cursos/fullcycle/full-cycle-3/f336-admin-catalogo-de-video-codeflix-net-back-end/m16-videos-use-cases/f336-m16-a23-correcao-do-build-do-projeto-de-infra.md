---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 23
titulo: "Correção do Build do projeto de Infra"
duracao: "01:41"
status: transcrita
conteudo_id: 9897
video_id: "ee7ac1c0-7811-42e3-a787-5b08ce14afe4"
temas: []
---

# Correção do Build do projeto de Infra

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Refactoring do use case CreateVideo para facilitar a leitura](../m16-videos-use-cases/f336-m16-a22-refactoring-do-use-case-createvideo-para.md) · [Teste para criar video com a Thumb](../m16-videos-use-cases/f336-m16-a24-teste-para-criar-video-com-a-thumb.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula aqui eu vou fazer apenas uma correção. Aqui os nossos testes estão passando conforme a gente viu na última aula, porém, se a gente vier aqui tentar dar um build, ele vai acabar quebrando, né? Por quê? Porque o nosso CatMemberRepository, a interface, e o nosso GeneralRepository, a interface deles, a gente criou um novo cara, né? Então começou a quebrar a nossa implementação falando que não tem, né? Que é o GetById. A gente vai só vir aqui, implementa a interface, ele vai gerar aqui embaixo, aqui, aqui, no último. E, enfim, a gente só por enquanto vai só gerar mesmo aqui, só pra gente não quebrar também o nosso build.

**[00:46]** Vamos lá, vamos lá no outro. GeneralRepository aqui. Vai lá e também, né? Já implementa a interface. Daqui a pouco a gente vai entrar na parte de, na parte aqui da infra e aí a gente vai partir, implementar tudo certinho, implementar isso aqui, implementar o próprio vídeo repositório e etc. Bom, aqui era só pra trazer isso aí, né? Que talvez alguns de vocês tenham percebido aí, né? Que a gente acabou fazendo os testes que estavam rodando lindo ali, porém, acaba que o nosso application, perdão, o nosso infra parou de buildar por causa disso. Agora tá tudo buildando novamente certinho, beleza? Essa aula aqui era só pra trazer esse ponto aí, pra gente corrigir, que na próxima aula a gente parte ali pra trabalhar com a parte do histórico, ele vai ser bem legal.

**[01:35]** Beleza? Obrigadão! E muito obrigado por estar comigo mais uma aula. Até lá!

---

← [Refactoring do use case CreateVideo para facilitar a leitura](../m16-videos-use-cases/f336-m16-a22-refactoring-do-use-case-createvideo-para.md) · [Teste para criar video com a Thumb](../m16-videos-use-cases/f336-m16-a24-teste-para-criar-video-com-a-thumb.md) →
