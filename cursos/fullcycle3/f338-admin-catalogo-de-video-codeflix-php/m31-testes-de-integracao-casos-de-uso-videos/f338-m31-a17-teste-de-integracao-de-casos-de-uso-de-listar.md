---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração casos de uso vídeos"
aula: 17
titulo: "Teste de integração de casos de uso de listar video testar exception"
duracao: "01:31"
status: transcrita
conteudo_id: 9056
video_id: "adc9e025-9f2d-48fc-ae2b-cfd90e9f6d88"
temas: []
---

# Teste de integração de casos de uso de listar video testar exception

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração casos de uso vídeos](f338-m31-testes-de-integracao-casos-de-uso-videos.md)

← [Teste de integração de casos de uso de listar video](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a16-teste-de-integracao-de-casos-de-uso-de-listar.md) · [Teste de integração de casos de uso de paginar vídeos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a18-teste-de-integracao-de-casos-de-uso-de-paginar.md) →

## Transcrição

**[00:00]** Só pra finalizar aqui o nosso teste de integração do use case de listagem de um vídeo Eu vou criar aqui um segundo cenário onde eu passo, por exemplo, uma id inválida O que que vai acontecer? Porque essa entrada sempre vem do usuário Que vem do controlante, que passa por use case Que passa por repositório, e se o repositório não encontra Ele se torna um exception e sobe para a camada de domínio E depois a gente trata isso lá no kernel do Largo Enfim, então Se eu passo uma id inválida, que é algo que pode sim acontecer Ou seja, eu vou passar uma id de um vídeo que não existe no banco Teste, teste, exception Então eu vou passar uma id inválida Logo, ele se torna um exception, então nem chega nesse ponto aqui E é isso que eu espero, então eu espero que se torne um exception mesmo Tem que se tornar Então qual que é exception?

**[00:51]** Expected exception Não vou testar a mensagem, a mensagem é irrelevante E exception é isso também que eu faço Not found exception Está lá no domínio Vamos ver se eu posso botar esse cara com sucesso Vê aqui, cortou Então se eu passo uma id inválida, ou seja, de qual for Ou seja, uma id de um vídeo que não existe no banco Ele vai se tornar um exception para mim Controla alt f e passou com sucesso

---

← [Teste de integração de casos de uso de listar video](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a16-teste-de-integracao-de-casos-de-uso-de-listar.md) · [Teste de integração de casos de uso de paginar vídeos](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a18-teste-de-integracao-de-casos-de-uso-de-paginar.md) →
