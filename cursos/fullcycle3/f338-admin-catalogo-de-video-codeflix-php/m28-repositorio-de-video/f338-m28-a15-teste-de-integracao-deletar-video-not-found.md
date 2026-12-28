---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Repositório de vídeo"
aula: 15
titulo: "Teste de integração deletar video not found exception"
duracao: "01:02"
status: transcrita
conteudo_id: 8845
video_id: "4d511845-e0db-4811-a9ba-68e102b488e0"
temas: []
---

# Teste de integração deletar video not found exception

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Repositório de vídeo](f338-m28-repositorio-de-video.md)

← [Teste de integração atualizar vídeo e sincronizar ids](../m28-repositorio-de-video/f338-m28-a14-teste-de-integracao-atualizar-video-e-sincronizar.md) · [Teste de integração deletar vídeo](../m28-repositorio-de-video/f338-m28-a16-teste-de-integracao-deletar-video.md) →

## Transcrição

**[00:00]** Continuando, agora o que é que a gente vai fazer? Justamente o nosso delete. Vamos testar o delete. Bem fácil testar ele. Primeiramente a gente vai testar o nosso notepad de acerto, quando passa um valor inválido. Perceba também que a gente passa o ID, apenas o ID. Isso foi questão de estratégia. Depois de passar a entidade eu odeia, mas tem necessidade? Não. Então vamos testar aqui o nosso notepad de acerto. public function testDeleteNotepad A gente espera. Olha só que já trouxe tudo certinho pra gente. Um expect notepadDeception quando eu passo um fake ID. O celular obviamente não vai passar, não tem que passar mesmo, porque a gente não implementou e vamos implementar este cara.

**[00:46]** Vamos ver se ele completa pra gente. Olha só. Ele retorna um boolean perfeito. Não precisa nem explicar. Algo que a gente já está muito bem acostumado a fazer. Moda aqui de novo e... Voila! Passou.

---

← [Teste de integração atualizar vídeo e sincronizar ids](../m28-repositorio-de-video/f338-m28-a14-teste-de-integracao-atualizar-video-e-sincronizar.md) · [Teste de integração deletar vídeo](../m28-repositorio-de-video/f338-m28-a16-teste-de-integracao-deletar-video.md) →
