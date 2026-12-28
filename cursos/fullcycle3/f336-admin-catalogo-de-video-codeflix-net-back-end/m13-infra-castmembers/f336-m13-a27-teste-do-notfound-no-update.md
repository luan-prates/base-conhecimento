---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 27
titulo: "Teste do NotFound no Update"
duracao: "02:16"
status: transcrita
conteudo_id: 8985
video_id: "ba9cd293-ecca-439f-8747-31aa7038ef06"
temas: []
---

# Teste do NotFound no Update

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste do Update](../m13-infra-castmembers/f336-m13-a26-teste-do-update.md) · [Teste do List básico](../m13-infra-castmembers/f336-m13-a28-teste-do-list-basico.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula a gente vai fazer um pequeno teste aqui, que é o not found no update também. Então, vou copiar esse cara aqui. Ok, clonei ele aqui. Vou só criar um aqui. Opa! Na verdade, throw when not found. Throw when not found, ok? Aqui também, throw when not found. E agora, então, vou arrancar esse cara aqui, pra ele de fato não existir. Esse new name aqui pode ativar, new name, new type, beleza. Act context, ok. Vou precisar de onde já for, vou precisar disso aqui tudo, né? Só que aí aqui eu crio também um var randomGiz.

**[00:45]** RandomGiz é igual a nosso GizNewGiz aqui, ok? Peguei esse randomGiz, vou colocar aqui. E aí o que eu espero aqui, na verdade não vai acontecer nada disso. Esse carinha aqui eu vou jogar ele pra uma action. Action vai ser igual ao nosso carinha aqui, async, que vai executar esse carinha aqui. Beleza. Então o que eu espero aqui é, vou dar uma wait, né? Action should throw async, isso mesmo, not found, beleza. E eu venho aqui, né? WithMemory, vamos ver se ele já preenche. CacheMember, aqui só que não temos o withId.

**[01:30]** Ele tá até assim, se eu não me engano. Vamos ver aqui que esse carinha vai passar. Então realmente eu espero que ele lance uma exception ali, vamos ver aqui. Throw when not found, vamos dar run nesse cara e vamos ver se realmente ele vai jogar uma exception quando eu encontrar. Vamos lá, tchan tchan tchan. Tá aí, realmente lançou uma exception quando não encontra, lançou uma exception que a gente consegue capturar aqui fora, né? O componente cliente aí do nosso useCase consegue capturar uma exception por fora. Então é o que a gente precisava testar certinho. E bom, nessa aula aqui era isso e até a próxima. Na próxima a gente começa a parte de listagem ali, beleza? Abração, valeu!

---

← [Teste do Update](../m13-infra-castmembers/f336-m13-a26-teste-do-update.md) · [Teste do List básico](../m13-infra-castmembers/f336-m13-a28-teste-do-list-basico.md) →
