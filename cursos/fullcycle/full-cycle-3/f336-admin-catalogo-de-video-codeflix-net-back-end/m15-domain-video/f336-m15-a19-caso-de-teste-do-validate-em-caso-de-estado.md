---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 19
titulo: "Caso de teste do Validate em caso de estado inválido"
duracao: "07:24"
status: parcial
conteudo_id: 9510
video_id: "6f86f40a-9e99-4f0b-a107-df7fc03e5691"
temas: []
---

# Caso de teste do Validate em caso de estado inválido

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Criando a validação externa](../m15-domain-video/f336-m15-a18-criando-a-validacao-externa.md) · [Testes do Validate apos o Update do Video](../m15-domain-video/f336-m15-a20-testes-do-validate-apos-o-update-do-video.md) →

## Transcrição

> A legenda da plataforma termina em 02:26 de 07:24. O restante está pendente.

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E o resultado é que a gente vai dar prosseguimento ao nosso Validate, que a gente está criando aqui na clássica de vídeo, na entidade de regra de gravação vídeo. E, bom, a gente vai verificar agora o caso que dê algum problema. Se esse problema realmente está vindo aqui para o componente que está orquestrando esse Validate. Então, a gente precisa verificar se o Notification Random vai trazer em caso de erro. Lembrando que a gente não precisa testar cada erro, não precisa ir lá e testar o Name, o Title novamente. A Description novamente, porque esses caras a gente já testou bastante no nosso próprio Video Validator Test. Então, é que a gente só precisa verificar se o erro está realmente vindo aqui para o externo da clássica.

**[00:45]** Está realmente vindo aqui para o nosso Render quando eu chamo o Validate. Ok? Então, vamos lá, eu vou criar um cara igual esse aqui. Belezinha, está aqui, né? Nosso Validate. When InvalidState, porém agora, né, Validate, não Throw, né, ValidateWithErrorWhenInvalidState. InvalidState, beleza. E agora para criar o InvalidState, aí sim a gente precisa voltar àquela maneira que a gente fez aqui em cima. Vou pegar aqui novamente. Agora nem precisa ser daquela maneira ali, eu posso fazer aqui direto. Tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã, tchã,

---

← [Criando a validação externa](../m15-domain-video/f336-m15-a18-criando-a-validacao-externa.md) · [Testes do Validate apos o Update do Video](../m15-domain-video/f336-m15-a20-testes-do-validate-apos-o-update-do-video.md) →
