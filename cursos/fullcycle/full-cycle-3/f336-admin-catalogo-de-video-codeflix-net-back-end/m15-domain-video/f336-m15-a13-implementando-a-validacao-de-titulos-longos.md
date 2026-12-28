---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 13
titulo: "Implementando a validação de títulos longos"
duracao: "03:28"
status: transcrita
conteudo_id: 9504
video_id: "d550e3ab-e694-40ef-a584-abf7e9ab8cd6"
temas: []
---

# Implementando a validação de títulos longos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Testando o validator para títulos muito longos](../m15-domain-video/f336-m15-a12-testando-o-validator-para-titulos-muito-longos.md) · [Validação de título obrigatório](../m15-domain-video/f336-m15-a14-validacao-de-titulo-obrigatorio.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E bom, nessa aula aqui, a gente vai dar pra segmento, né? A gente fez aqui o set, né? Do nosso título, quando ele é maior que 255 caracteres. E agora, a gente vai partir pra implementar essa validação de fato. Eu vim aqui no Video Validator. Então, eu vou ter o Validate, aqui onde eu tenho o vídeo, né? E também o meu Error Random. Então, o que eu farei? Eu vim aqui, vai ser bem rápida essa aula, até. Vou ali no vídeo. Então, eu pego o Title e o Length, né? Se ele for maior do que 255 caracteres, então, eu dou um Handle, e aí eu uso o meu Handler, e dou um HandleError. Eu tenho aqui HandleError, ok? E aqui, eu posso passar direto a String, né?

**[00:48]** Então, eu falo aqui, olha, Title should be, né? Vamos só pegar certinho a frase que a gente colocou. Title should be less or equal to 255 characters long, ok? Então, vamos lá. Então, Title should be less or equal to 255 characters long, ok? Bom, então, se o vídeo for maior, ele vai lá e dá um HandleError, que aí o nosso HandleError aqui, ele tá usando o NotificationValidationHandle, então ele vai acabar acumulando isso em uma notificação.

**[01:38]** Então, vamos lá, vamos executar esse teste e ver se agora tá ok. Vamos pegar aqui. Vou dar os dois testes, né, pra garantir que o outro continua passando. Vamos lá. E, belezinha, ambos passaram. Isso é muito bom, né? Só que aqui, tem um pequeno item que a gente pode estar melhorando, né, um pouquinho. Então, aqui, na verdade, eu vou acabar trocando esse cara aqui. Vou colocar aqui pra interpolar. Nesse cara aqui, eu vou pôr NameOf, e aqui eu ponho VideoTitle. Video.title. Ok? Que aí vai o seu título. E esse Equals to 255 aqui, eu vou substituir por uma constante.

**[02:25]** Eu vou criar aqui uma constante também. Na verdade, eu vou pôr lá embaixo, né, as nossas constantes. Na verdade, eu vou pôr em cima aqui mesmo, né. Vou pôr logo após as nossas propriedades privadas. Vai ser Private, Const, Int, Title, Max, Max. Ok? Que vai ser 255. Vou vir aqui e coloco esse cara aqui. Ok? Bom, após esse Refractoring, vamos vir aqui e a gente executa novamente e vê se tudo continua rodando, belezinha. Vamos verificar. Beleza! Então, os nossos testes aí estão passando, né.

**[03:10]** Então, bom, nessa aula era isso. Aqui foi bem rápido, né, implementar aqui o nosso TitleLength, né, 255. Na próxima aula, a gente faz a verificação se o Title foi fornecido, né, se ele é nu ou um espaço em branco. Beleza? Então, na próxima aula, a gente parte pra essa outra implementação aí. Obrigadão por estar comigo mais uma aula e até a próxima. Valeu! Abração!

---

← [Testando o validator para títulos muito longos](../m15-domain-video/f336-m15-a12-testando-o-validator-para-titulos-muito-longos.md) · [Validação de título obrigatório](../m15-domain-video/f336-m15-a14-validacao-de-titulo-obrigatorio.md) →
