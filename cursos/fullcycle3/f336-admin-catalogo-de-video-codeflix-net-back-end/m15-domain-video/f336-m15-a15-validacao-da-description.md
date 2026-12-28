---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 15
titulo: "Validação da description"
duracao: "07:18"
status: transcrita
conteudo_id: 9506
video_id: "d49771f6-8a31-4776-b21b-bd807932df0d"
temas: []
---

# Validação da description

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Validação de título obrigatório](../m15-domain-video/f336-m15-a14-validacao-de-titulo-obrigatorio.md) · [Exemplo agregado video com validação interna](../m15-domain-video/f336-m15-a16-exemplo-agregado-video-com-validacao-interna.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Esteja muito bem-vindo, muito bem-vindo a mais uma aula. E a aula que a gente vai partir, então, para validar a description, né? A gente volta aqui no nosso vídeo Validator Test. Vou novamente copiar esse carinha aqui. Vai ser bem parecido agora, só que aqui vai ser Return Error when Description is Empty. When Description is Empty. Essa aula vai ser focada na descrição vazia, ok? Primeiro, a gente vai fazer o teste aqui. Então, aqui, agora, eu posso pegar, então, um title, né? Picture.getValidTitle. E aí, na description, que eu vou fazer isso, ok? E aí, eu espero, então, que o que ele me retorne aqui seja Description is required.

**[00:47]** Ok? Bom, só para a gente ver se está tudo certinho, vamos rodar esse teste. Está aqui. Return Error when Description is Empty. Vamos rodar. Ok, não passou. É o que a gente esperava mesmo, não passar. Espera, né? Que a Notification Validation Handler has errors to be true, mas encontrado falso, né? Então, vamos lá. Aqui no nosso vídeo Validator, a gente já tem o ValidateTitle. Agora, a gente vai... Na verdade, vamos escrever aqui, por enquanto, as validações description. Depois, a gente cria um método a parte para ele, então. Então, vamos ver aqui. If string.isNullOrWhitespace video.description Aí, eu dou, na verdade, um UnderlineHandler.handleError Description Ah, aqui, na verdade, o Copyright quase acertou, mas quase.

**[01:54]** Opa! Description is Recorded. Ok, então, é isso que a gente espera. Vamos ver. Run. Opa, e passou. Beleza. Bom, como essa aula ficou curta, então, já vamos pegar também o Description, a validação do tamanho total do Description. Então, eu vou vir aqui. E vou pegar uma Description inválida, uma Description muito grande. Então, vamos ver aqui no Get. GetValidDescription, acho que eu tenho aqui. GetValidType, GetValidDescription. Então, eu vou criar também uma GetTooLongDescription. Get, em vez de Valid, vai ser TooLongDescription.

**[02:45]** E aí, aqui, o que eu vou pegar? Eu vou pegar o Faker, mas aí eu vou gerar um Lowering. Opa, Lowering. E aqui eu vou... Parágrafo? Não, na verdade, podem ser letras mesmo. E aí, se eu tenho um limite de 4.000, eu vou gerar 4.001, ok? E aí, 4.001 é para ele me dar o erro. Então, vamos lá. Bom, aqui é o Instant, né? Vou cortar esse cara primeiro. Return Error when Description is TooLong. Ok? E aí, o que eu espero aqui é... Description... Não, desliguei.

**[03:33]** Mas, sim, igual estava lá em cima. Description should be less or equal to 255 characters long. Aqui vai ser 4.000. 4.000, né? 4.000 characters long. Description should be less or equal to 4.000 characters long. Aí depende de como a gente prefere falar. Mas, é isso, então. Aqui eu coloquei... Opa, aqui eu tenho que dar um Get. Fixture gets TooLongDescription. Beleza, e aí ele me dá o erro da descrição muito longa.

**[04:19]** Ok. Então, bom, vamos rodar esse teste aqui. Vamos ver. TooLongDescription. É para ele não passar, né? Ah, eu acabei deixando, né, o... Has errors that are false true, mas está false. Mas eu acabei deixando aqui também, né? Length. Então, deixa eu colocar esse cara aqui. Belezinha. Agora, então, vamos lá no nosso validator, vídeo validator. E vamos colocar aqui também a questão do limite de caracteres da nossa description. Então, vídeo.description.length maior que 4.000.

**[05:06]** 4.000, mas aí novamente, né? A gente vem aqui. 4.000. Talvez ele consiga. Introduce a variable. Ok. Não era isso, mas vamos lá, então. DescriptionMaxLength. 4.000 caracteres. Eu venho aqui, então. Agora sim, se for maior que DescriptionMaxLength. DescriptionMaxLength. Eu venho aqui e dou um render. Render. Ponto. Render o error. E aí, eu faço igual eu fiz aqui no outro, né? Eu dou um name-off.

**[05:51]** Inclusive, né, eu deveria ter feito um name-off ali. E eu acabei vacilando. Vou copiar esse carinha aqui, exatamente lá. Tchan, tchan, tchan. Vou vir aqui. E aí, o name-off vai ser, na verdade, da description. Ok? Description. Should be less than or equal. E aqui, em vez de title, né, vai ser DescriptionMax. DescriptionMaxLength. Ok? E aqui, na verdade, a gente vai acabar fazendo igual. Só pra ficar legal. Escalar aqui. Pegar aqui. Beleza. Interpolar. E mandar a escala. O que a gente tá tendo de erro aqui? Opa. Deve fechar, né? Vem aqui, fecha a escala.

**[06:37]** Beleza. Em tese, agora, vai passar o certo dos limitares. Belezinha? Vamos ver. Run. E tá lá. Passou todos, né? Aqui o render description was too long. Retornou um erro. É isso aí. É o que a gente precisava. Então, tá ok a description também, né? Opa, agora atualizou. Tudo belezinha aqui no nosso validator, né? Então, description tá ok. Title tá ok. Na próxima aula, a gente parte pras próximas validações. E pra já fechar o validator e voltar lá pra nossa entidade de raiz de área de ação vídeo, beleza? Muito obrigado por estar comigo e até a próxima aula. Valeu, hein?

---

← [Validação de título obrigatório](../m15-domain-video/f336-m15-a14-validacao-de-titulo-obrigatorio.md) · [Exemplo agregado video com validação interna](../m15-domain-video/f336-m15-a16-exemplo-agregado-video-com-validacao-interna.md) →
