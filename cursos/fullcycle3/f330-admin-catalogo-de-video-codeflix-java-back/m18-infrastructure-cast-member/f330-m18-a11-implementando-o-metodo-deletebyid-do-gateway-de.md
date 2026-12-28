---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure cast-member"
aula: 11
titulo: "Implementando o método deletebyid do gateway de castmember"
duracao: "01:20"
status: transcrita
conteudo_id: 9118
video_id: "ff336d3f-8570-40dc-9378-afdbe833e684"
temas: []
---

# Implementando o método deletebyid do gateway de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure cast-member](f330-m18-infrastructure-cast-member.md)

← [Testes integrados do método deletebyid do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a10-testes-integrados-do-metodo-deletebyid-do-gateway.md) · [Testes integrados do método findbyid do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a12-testes-integrados-do-metodo-findbyid-do-gateway.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje vamos implementar o deleted, que a gente fez no TDD nas últimas aulas. Então agora a gente vai implementar de fato o dito cujo. Então, beleza, aqui tem o nosso deleted. Então a gente vai fazer o seguinte, esse cara a gente vai renomear, esse cara vai ser aMemberId, a gente vai pegar o aMemberId, getValue, então final.var.id, beleza, e agora a gente vai brincar com esse cara. Então, this.castMemberRepository exists by id, this.castMemberRepository deletes by id, simples assim.

**[00:50]** Essa é a implementação. A gente está verificando se ele existe, se ele existe a gente chama o deleted. É claro, não é um cenário de concorrência, isso não garante. Alguém pode deletar antes, mas aí tudo bem, é um cenário muito particular, muito específico. O que importa é a gente só dar uma pré-validada antes de executar esse deleted aí. E show de bola, agora todos os nossos testes estão passando corretamente. Adoro o TDD. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do método deletebyid do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a10-testes-integrados-do-metodo-deletebyid-do-gateway.md) · [Testes integrados do método findbyid do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a12-testes-integrados-do-metodo-findbyid-do-gateway.md) →
