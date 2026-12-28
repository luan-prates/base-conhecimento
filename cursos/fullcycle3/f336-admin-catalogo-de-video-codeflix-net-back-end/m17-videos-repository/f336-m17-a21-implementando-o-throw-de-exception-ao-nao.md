---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 21
titulo: "Implementando o throw de Exception ao não encontrar o video"
duracao: "06:26"
status: transcrita
conteudo_id: 10358
video_id: "1efdad39-43bc-4190-8047-f6f312403c66"
temas: []
---

# Implementando o throw de Exception ao não encontrar o video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Implementando o Get por Id simples](../m17-videos-repository/f336-m17-a20-implementando-o-get-por-id-simples.md) · [Testando o Get com entidades e values objects do agregado](../m17-videos-repository/f336-m17-a22-testando-o-get-com-entidades-e-values-objects-do.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na última aula a gente fez, então, o nosso teste com o GET básico, né? Vamos voltar aqui nos nossos testes. Eu acho que foi isso aqui, né? O GET. O GET básico ali, né? A gente só criou e retornou e verificou. Ok? E agora, então, a gente vai fazer um teste com o GET mais elaborado. O GET ali com os nossos relacionamentos, com as nossas sub-identidades e assim por diante, né? Então vamos primeiro aqui fazer esse GET com um pouco mais... Na verdade, antes da gente partir para esse GET elaborado, também tem o GET que a gente acabou implementando já, né? Eu acabei ali implementando um pouquinho a mais do que o nosso teste estava testando lá no nosso vídeo repository, aqui, né?

**[00:48]** Porque a gente não testou ainda essa linha, né? Esse cara, né? Então, not no exception, true if null. A gente não testou, acabou que eu não precisava ter criado ela ainda. Mas, de qualquer forma, ok. Vamos criar, então, um teste para esse cara. Então eu vou vir aqui. Eu vou copiar o mesmo cara aqui, né? E falar que o GET... Se encontrar, é para jogar um exception. Então, belezinha. Deixa eu colocar aqui 150, né? Que eu acho que está um pouquinho pequeno para vocês. Não sei se mudou muito. Mas, ok. GET true if not find.

**[01:33]** Ok, belezinha. Example video. Feature GET example video. Bom, como agora a gente vai fazer de jogar um exception, a gente não precisa cadastrar nada antes, né? Eu já posso direto pegar o repositório aqui. Também não preciso fazer o GET. Na verdade, eu preciso fazer o GET, né? Eu não preciso, na verdade, jogar aqui, porque eu quero só testar se ele vai jogar um exception. Eu venho aqui e faço a minha action. Action equal. E aí, crio aqui a action. E aí, como eu não preciso colocar o await aqui. Porque, na verdade, eu posso dar o await... Na verdade, na hora que eu der o shoot true waiting, ele já vai fazer o await automático. Então, beleza. A gente manda um GET, né? E aqui a gente manda um video qualquer. Give me a video.

**[02:18]** Ok. Cancelation token ali, belezinha. É, aqui dá para entender até aqui. E aí, o que a gente quer? A gente quer que esse cara jogue um exception, né? Então, eu vou... Vou ir aqui. E aí, action. Shoot. Ponto. True waiting. Na verdade, não. É um argumento no exception. É. Not found. Not found exception lá da nossa application. With message. E aí, a mensagem que eu espero aqui é a seguinte. Na verdade, a gente vai ter que verificar. E aí, aqui sim, né? Esse cara quer dizer coisas de maneira assíncrona. Então, eu dou um await. E aí, eu vou lá no nosso video repository. Aqui nesse true is null.

**[03:04]** Na verdade, a mensagem vai ser essa, né? Video tal, tal, tal. Not found. Ah, tá. É. Vou acabar precisando do IDC, né? Achei que não precisaria. Mas eu vou precisar sim, porque aqui eu vou jogar ele. Então, o que eu faço? var id igual. E aí, eu gero aquele ID. E aí, eu testo aqui. Aqui, na verdade, eu vou lá e mando o ID. Wait, wait, wait. O nosso ID. E aqui, né? Eu espero que chegue aqui essa mensagem, né? Video ID tal, not found. Vamos ver. Salvar. E vamos rodar esse cara. Run. Opa!

**[03:49]** Na verdade, acabei rodando ele diferente. É esse cara aqui. Vou rodar todos já, né? Pra gente ver. Ok, tá rodando. Tirar um pouco aqui. E bom, o que ele deu aqui? Vamos ver. Expected not found to be true. But no exception was true. Então, ele acabou não dando exception nenhuma. Opa! Aqui não é true não. Mas mesmo assim, era pra ele ter dado exception, né? Para que eu dê o get. Vamos ver lá novamente. Para que eu dê o get, not found exception. True if no video. First or default.

**[04:35]** Vamos ver o que esse carinha tá fazendo aqui, então. Vamos voltar ali. E ok, a gente vai dar um debug dessa vez. Debug. Ok, vai tentar pegar o vídeo. O vídeo que veio aqui. Foi. Ah, na verdade... Ah, tá. Na verdade aqui se acabou. Deveria ter dado o await, né? Porque na verdade o que ele tá testando aqui, se não é null, é a própria...

**[05:24]** A nossa task que tá rolando, né? Foi isso aqui. Foi isso que aconteceu. Nossa, acabou que a coisinha feia que ficou ali. Perdão. Mas agora ficou belezinha. Então vamos lá. Agora a gente vai buscar. Engraçado, né? O teste já ia passar porque a gente tava retornando ok. Mas aí ele retornou, então, uma... É, porque a gente deu o await de lá, né? Ele retornou a task, mas no await ele resolveu a task e deu certo. Bom, agora é perfeito. A gente viu aqui, né? Até ali no nosso... Delete. Na verdade, no get true if not find. Ele realmente mandou ali o exception que a gente tava esperando mesmo. Certinho. Bom, então a gente vai agora fazer, né?

**[06:11]** O nosso... Ali de fato. O... O get com os relacionamentos, né? Mas, bom, já dando sete minutinhos aí de aula. A gente encerra essa e iniciar a próxima focada nisso. Belezinha? Obrigado por estar comigo mais uma aula. Até a próxima. Valeu.

---

← [Implementando o Get por Id simples](../m17-videos-repository/f336-m17-a20-implementando-o-get-por-id-simples.md) · [Testando o Get com entidades e values objects do agregado](../m17-videos-repository/f336-m17-a22-testando-o-get-com-entidades-e-values-objects-do.md) →
