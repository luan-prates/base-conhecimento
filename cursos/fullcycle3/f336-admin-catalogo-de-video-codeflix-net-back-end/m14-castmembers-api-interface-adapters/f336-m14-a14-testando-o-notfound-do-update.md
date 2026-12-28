---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 14
titulo: "Testando o NotFound do Update"
duracao: "05:20"
status: transcrita
conteudo_id: 9169
video_id: "ae155661-e774-413c-88a7-24b71933e9b4"
temas: []
---

# Testando o NotFound do Update

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Implementando o endpoint de Update](../m14-castmembers-api-interface-adapters/f336-m14-a13-implementando-o-endpoint-de-update.md) · [Testando o retorno de validação no endpoint de Update](../m14-castmembers-api-interface-adapters/f336-m14-a15-testando-o-retorno-de-validacao-no-endpoint-de.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vindo a mais uma aula. E bom, vamos lá então, ainda que não update, a gente fez o update. Ah tá, update. Update, né? Vamos ver aqui, é mais que eu errei aqui. Ah, Cache Members, ele tá reclamando aqui. Typo in String Cache Members. Por quê? Representa Text as a Sequences. Não tá com Typo não. Beleza. Bom, ok, então, aí pensando nos Corner Caches, né? Eu vou copiar esse cara aqui, e aí a gente vai fazer um dos Corner Caches, é quando eu não encontro aquele cara que eu quero atualizar. Por exemplo, eu até vou vir aqui, vou deixar como está, mas em vez de eu bater aqui no exemplo 2, eu vou bater em um Random Guide novamente, e aqui vai ser um Guide.NewGuide, ok?

**[00:59]** Guide.NewGuide, ok. Bom, então agora tem esse Random Guide aqui, que eu vou colocar ele aqui, né? Vamos sacar esse cara daqui, opa, opa, opa. Colocar o Random Guide, beleza. Aqui também, eu já vou arrancar toda essa galera aqui. E o que eu espero receber aqui, já não vai ser mais um API Response com Cache Member Output. O que eu espero receber aqui é um Problem Details, ok. Cara, um Detail aqui, ok. E bom, então eu espero que o Output, should not be nul, né? Should not be nul, beleza.

**[01:45]** Espero que ele não seja nul aí meu Output. Por exemplo, eu espero também que o Output, vamos ver aí se o Copilot consegue, acho que ele ainda não consegue não. Mas ok, eu espero que o Output Title, should be not found, should be. Nossa, tá difícil aqui meu teclado tá, teclado novo, tô teclando toda hora no lugar errado aqui. Ok, o Title tem que ser not found, beleza. Aqui eu posso dar uma exclamação, porque, bom, já sei que tem esse cara, né, logo em cima do TC, should not be nul. E eu também vou falar que o Output.Detail, Output.Detail, tem que ser should be, e aqui eu coloco, tem que ser o que?

**[02:43]** Tem que ser meu CacheMember, tal, not found. Acho que tem um ponto aqui, né? E aqui eu coloco o nosso cifrão aí, pra conseguir interpolar o string aqui, e aqui eu coloco o nosso random is, random did. Que eu acho até que eu não preciso colocar o toString, acho que ele vai chamar o toString aqui automaticamente. Ok? Bom, belezinha, aqui na verdade, né, na verdade aqui seria return, returns, 404, not found, if not found.

**[03:30]** Beleza. Return, proffer, if not found. Beleza. Isso aí, acho que o not found está ok. Vamos fazer o teste, ver se realmente está ok. Venho aqui, na verdade eu vou até executar os dois então. Vamos lá. Foi, boa. Ok, o return 404 if not found não deu certo porque ele esperava, ah é, acabei vacilando aqui, na verdade, poxa, tem que ser 404 esse cara.

**[04:25]** 404, not found. Aí eu acabei verificando se ele retornava o 200, aí também não. Vamos lá. Boa, vai rodar. E bom, belezinha, passando também. Beleza. Bom, acho então aí que está tudo certinho, os dois passando. Agora, acho que na próxima aula aí a gente pode partir para o Corner Case, e o Devalidation também, verificar se a validação também está retornando um erro, beleza.

**[05:15]** E bom, muito obrigado por estar comigo mais uma aula e até a próxima. Abração, valeu.

---

← [Implementando o endpoint de Update](../m14-castmembers-api-interface-adapters/f336-m14-a13-implementando-o-endpoint-de-update.md) · [Testando o retorno de validação no endpoint de Update](../m14-castmembers-api-interface-adapters/f336-m14-a15-testando-o-retorno-de-validacao-no-endpoint-de.md) →
