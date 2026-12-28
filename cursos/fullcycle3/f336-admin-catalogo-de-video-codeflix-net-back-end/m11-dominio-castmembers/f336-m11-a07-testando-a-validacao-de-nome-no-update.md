---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domínio - CastMembers"
aula: 7
titulo: "Testando a validação de nome no update"
duracao: "05:14"
status: transcrita
conteudo_id: 8853
video_id: "b95fafd3-4847-4e3c-ac42-b175943ab4d9"
temas: []
---

# Testando a validação de nome no update

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domínio - CastMembers](f336-m11-dominio-castmembers.md)

← [Implementando o update](../m11-dominio-castmembers/f336-m11-a06-implementando-o-update.md) · [Introdução ao capítulo](../m12-use-cases-castmembers/f336-m12-a01-introducao-ao-capitulo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na última aula ali a gente implementou o nosso Update, porém ele está sem validação. Então, nessa aula a gente vai fazer a validação dele. Porém, inscrevendo o QGD, primeiro a gente vai lá no nosso teste, Cache Member Test, e aqui eu fiz o Update, então eu vou copiar esse cara. Eu vou colocar aqui um Update throwsError whenNameIsInvalid. Ou, na verdade, Don'tUpdate, também poderia ser. Don'tUpdate whenNameIsInvalid. Vamos deixar o Update throwsError mesmo.

**[00:46]** Update throwsError whenNameIsInvalid. Esse aqui vai ser o Update, opa, aqui na verdade, ah não, aqui era Update mesmo. Cache Member, ok. Então, o que eu vou fazer? Eu vou fazer igual eu fiz nesse segundo teste aqui. Esse cara, né. Eu espero que eu receba, na verdade, vamos descrever aqui. Então, eu vou copiar. Na verdade, eu vou ter um New Type, e aí eu vou ter o meu Cache Member já criado ali, e eu vou executar o New Type aqui. Porém, na verdade, a minha alteração é o New Name e o New Type. O New Type é ok, eu vou gerar um random. New Name vai vir da nossa Theory, dos casos de teste aqui da Theory.

**[01:31]** Theory, ok. Então, vamos lá, beleza. Vamos colocar aqui. Bom, os Inlines, a gente pode trazer aqui, a gente vai aproveitar. Esses são os caras aqui. São, na verdade, uma pequena amostra aí dos caras que devem ser invadidos, né. Então, vamos lá. Ok, então, aqui eu preciso receber um String. Que vai ser, né, o Name. O novo Name, na verdade. New Name. Ok, e aqui ele já vai, olha só o New Name. Aqui ele está reclamando, mas novamente, a gente vai dar uma exclamação só para falar, está tudo bem, assume que não vai ter Null, mas vai ter Null, mas é para a gente testar o erro mesmo, então, manda bala. Ok, e aqui eu quero testar esse Update.

**[02:16]** Então, eu vou colocar ele dentro de uma Action, var Action, igual, né. Esse cara aqui. E aqui eu vou fazer, então, Action.ChooseTrueEntityValidationException. Na verdade, não, conforme a gente viu, é a... Ah, na verdade, é assim, é a EntityValidationException, né. Olha só, ele já acertou aí para a gente. Então, eu quero que ele jogue, né, uma EntityValidationException aí para a gente. E também, eu quero que ele retorne a mensagem, né. WithMessage. E a mensagem aqui, para não ficar redundante, a gente pega a mesma mensagem que a gente já pegou aqui em cima. Não fica redundante não, né. Vamos refazer, reescrever a rota.

**[03:02]** A gente pega NameShouldNotBeEmptyOrNull. Ok, então, NameShouldNotBeEmptyOrNull. Certinho, ele vai jogar essa mensagem quando tentar dar o Update para um nome inválido, que é os nomes que a gente colocou aqui. Então, a gente espera. Eu vou dar esse teste, né, claro que ele não vai passar ainda. Eu abro ele aqui, tento rodar. Não vai passar porque a gente não implementou. Ok. Vou zoar. Isso, quebrou tudo, né. Porque ele fala que, poxa, ele esperava um exception, porém não recebeu o exception, né. Foi embora e executou, né. But no exception was true. Então, o que a gente fará, vai ser ele dar esse exception que ele queria, né. E ali no nosso Cache Member, é bem simples, né. A gente precisa apenas chamar o Validate, para validar.

**[03:47]** Validate. E aí, a gente valida a nossa entidade em raiz de agregação. Então, vamos lá, vamos rodar esse cara novamente. E tá lá, tá passando. Tudo bonitinho. Então, ok. Beleza, passando, né. Tá jogando o exception que a gente esperava, né. Tá validando aí, então, se a gente voltar aqui, Cache Member. Na verdade, a nossa entidade, né. Ele tá criando, que é o que a gente precisa, né. Tá atualizando, que a gente eventualmente vai precisar atualizar também. Não tem relacionamento com o nosso Cache Member. Ele é bem mais simples, né. Ele se valida, a única regra é que o nome não pode ser vazio.

**[04:35]** E é o que a gente tem aqui. Tá tudo acontecendo, belezinha, do jeito que a gente precisa, né. Atualizando os dados, validando ali o que tem de regra da nossa agregação, né. Da nossa raiz de agregação aí, entidade Cache Member. Então, acho que aí a gente fechou Cache Member, né. Pelo menos a parte do domínio, né. Que é essa parte aqui do agregado. Tá belezinha, né. O agregado tá se validando, tá tudo bonitinho. Nas próximas aulas, a gente parte aí pro próximo capítulo, que vai ser entrando nas questões da Application, né. Nas questões ali dos Use Cades. Beleza? Bom, muito obrigado por estar comigo mais nessa aula. E até a próxima, então. Abração, hein. Valeu!

---

← [Implementando o update](../m11-dominio-castmembers/f336-m11-a06-implementando-o-update.md) · [Introdução ao capítulo](../m12-use-cases-castmembers/f336-m12-a01-introducao-ao-capitulo.md) →
