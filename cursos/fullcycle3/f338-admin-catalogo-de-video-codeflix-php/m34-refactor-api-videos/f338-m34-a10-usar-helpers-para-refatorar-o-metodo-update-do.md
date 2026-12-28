---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor api videos"
aula: 10
titulo: "Usar helpers para refatorar o método update do controlador do video"
duracao: "01:09"
status: transcrita
conteudo_id: 9324
video_id: "41f829e2-82cc-410a-bd6c-3b1dbfc3f038"
temas: []
---

# Usar helpers para refatorar o método update do controlador do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor api videos](f338-m34-refactor-api-videos.md)

← [Criar e usar helpers no laravel](../m34-refactor-api-videos/f338-m34-a09-criar-e-usar-helpers-no-laravel.md) · [Boas-vindas ao módulo de teste manual da api de videos](../m35-teste-manual-api-videos/f338-m35-a01-boas-vindas-ao-modulo-de-teste-manual-da-api-de.md) →

## Transcrição

**[00:00]** Agora que a gente já adaptou todo o nosso processo de refatoração do Numestor, agora a gente pode fazer o mesmo no nosso método update. Então nele aqui, eu vou remover tudo isso daqui, que é a parte verbosa, a parte repetida, a parte que não deve ter. Lembrando que eu poderia ter trabalhado com alguns patterns, talvez com composition, faria sentido? Talvez sim, talvez não. Achei dessa forma mais simples, mas se você trabalhar com composition, ou seja, compondo isso daqui, criar um objeto que é chamado composition e compondo, ou seja, criando esses arquivos e compondo esse objeto final, seria válido também, com muito cuidado, claro. Com muito cuidado para usar patterns, não vira muito viés. Vou copiar isso daqui, jogo isso daqui para cá, para o nosso update, e tá pronto.

**[00:49]** O update foi refatorado, vou voltar aqui para dar o nosso teste, e passou com sucesso. Para desencargo de consciência, eu vou dar aqui todos os testes, ver se ele vai passar. É isso aí, e passou com sucesso.

---

← [Criar e usar helpers no laravel](../m34-refactor-api-videos/f338-m34-a09-criar-e-usar-helpers-no-laravel.md) · [Boas-vindas ao módulo de teste manual da api de videos](../m35-teste-manual-api-videos/f338-m35-a01-boas-vindas-ao-modulo-de-teste-manual-da-api-de.md) →
