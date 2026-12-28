---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases video media"
aula: 8
titulo: "Limpando storage no caso de uso delete video"
duracao: "04:29"
status: transcrita
conteudo_id: 10046
video_id: "494f703d-bee4-422d-9ad2-df4d24eca9dc"
temas: []
---

# Limpando storage no caso de uso delete video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases video media](f330-m26-use-cases-video-media.md)

← [Implementando o caso de uso de update media status](../m26-use-cases-video-media/f330-m26-a07-implementando-o-caso-de-uso-de-update-media-status.md) · [Introdução ao módulo](../m27-video-domain-events/f330-m27-a01-introducao-ao-modulo.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje é uma aula rápida, só pra gente fazer um pequeno reparo que acabou passando. Que é o seguinte, a gente vai mexer lá, aproveitando que a gente tá mexendo já nos casos de uso, a gente vai mexer aqui no caso de uso de cadeia de delete de vídeo, ó. Delete de vídeo. Aqui ele tá bastante simples, mas na verdade é que a gente pode, faltou incluir aqui, por exemplo, uma chamada ao Media Resource Gateway pra gente excluir as mídias depois que o caso de uso é deletado, né. É super importante a gente fazer esse clean up dos nossos resources, né.

**[00:45]** Então vamos colocar aqui, ó, ele, é, objects.requiresNoneNull, e aí depois que ele faz o deleteById, diz.mediaresources.clear, e aí passando aqui, então, o nosso querido id, vamos colocar por uma variável, né, Ctrl-Alt-V, é, e aí vídeo id, e aí vamos passar o vídeo id pra cá, e aqui o final var. Perfeito, e aí vamos lá só dar uma ajustada no teste, que é o seguinte, a gente agora vai precisar mocar o Media Resource Gateway, a gente vai precisar colocar aqui também, e aí no cenário válido, a gente vai falar aqui também, ó, do Nothing Run Media Resource Gateway Clear Resources, inclusive ele é void, é, ele é void.

**[01:53]** E aí a gente vai esperar que o Media Resource Gateway tenha passado, pelo menos uma vez, com esse Clear Resource aqui. Vou dar nossos testes. E, bacana, é isso, e aí lá também no, cadê, no teste de Infrastructure Search, é, teste, eu acho que a gente nem tem ainda, Application, é, nem temos testes integrados aqui pros use cases de vídeo, então é isso mesmo, né, a gente ainda pode dar, vamos executar aqui todos os testes da nossa aplicação pra ver se tá passando.

**[02:44]** Beleza, todos eles estão passando aqui bonitamente, aí vai começar a rodar os testes de infraestrutura, cadê, tá dentro de Application, mas ainda são os testes integrados, é, dentro de infraestrutura, para o Package de Application, vamos lá, vai começar a rodar os End-to-End, os End-to-End, então já passou aqui o do Cast Member, categoria, falta de gênero, né, de gênero, e aí depois finalizar a parte da infrastructure.

**[04:02]** Perfeito, de gênero passou também, agora os de infraestrutura mais rapidinho, excelente, todos os 400 testes passaram e já estamos ficando com bastante testes, hein, galera, excelente, é sinal de qualidade. Bom, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o caso de uso de update media status](../m26-use-cases-video-media/f330-m26-a07-implementando-o-caso-de-uso-de-update-media-status.md) · [Introdução ao módulo](../m27-video-domain-events/f330-m27-a01-introducao-ao-modulo.md) →
