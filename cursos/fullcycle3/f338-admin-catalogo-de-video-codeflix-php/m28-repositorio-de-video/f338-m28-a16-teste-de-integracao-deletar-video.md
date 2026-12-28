---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Repositório de vídeo"
aula: 16
titulo: "Teste de integração deletar vídeo"
duracao: "02:02"
status: transcrita
conteudo_id: 8846
video_id: "53224b2b-68bc-4c23-a762-f7f0d34c161d"
temas: []
---

# Teste de integração deletar vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Repositório de vídeo](f338-m28-repositorio-de-video.md)

← [Teste de integração deletar video not found exception](../m28-repositorio-de-video/f338-m28-a15-teste-de-integracao-deletar-video-not-found.md) · [Registrar e alterar o trailer no banco](../m29-medias-do-video/f338-m29-a01-registrar-e-alterar-o-trailer-no-banco.md) →

## Transcrição

**[00:00]** Então agora a gente vai testar onde eu realmente deleto um, ou seja, um vídeo válido. Então, o que que a gente vai fazer, a implementação aqui já está ok, lembrando que a gente trabalha com soft-delete, ou seja, exclusão lógica, isso é bem importante para nunca excluir o registro efetivamente, então vamos clicar com o nosso delete de verdade, então public function, teste, delete, vamos ver se o compile implementa para a gente, vamos criar um vídeo, passo esse aqui, verifico se ele existe no banco, ele está pegando outro teste que a gente já fez, como base, verifico se existe no banco, vejo que vai retornar a trupe, que realmente existe no banco, esse teste a gente quer passar, e mando deletar, passamos o vídeo de válido, só que agora a gente não vai fazer um Missing Database, agora a gente vai utilizar aquele, deixa eu ver aqui, Asset, que fez aquela exclusão lógica, que é justamente o soft-delete, soft-deleted, aí eu passo com aquela tabela, no caso vídeos, e vou verificar se esse registro aqui foi excluído, que é justamente o que o compile está mandando aqui, vou completar aqui, perfeito, vou rodar então, opa, vamos ver porquê, vamos ver aqui, o que está errado, ele encontrou isso, só que está deletado, está ok, realmente deletou, eu passei um Not Soft-Deleted, aí não passa mesmo, agora

**[01:51]** sim, então veja que foi um teste bem simples, a implementação é mais simples ainda, o teste não torna de graça, sendo muito, e é isso.

---

← [Teste de integração deletar video not found exception](../m28-repositorio-de-video/f338-m28-a15-teste-de-integracao-deletar-video-not-found.md) · [Registrar e alterar o trailer no banco](../m29-medias-do-video/f338-m29-a01-registrar-e-alterar-o-trailer-no-banco.md) →
