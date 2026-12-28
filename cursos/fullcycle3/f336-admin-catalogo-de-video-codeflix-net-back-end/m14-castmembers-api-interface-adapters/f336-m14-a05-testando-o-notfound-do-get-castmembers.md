---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 5
titulo: "Testando o NotFound do Get CastMembers"
duracao: "06:49"
status: transcrita
conteudo_id: 9160
video_id: "c0ca2c08-dd74-4412-8e2e-1e34e4efe881"
temas: []
---

# Testando o NotFound do Get CastMembers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Implementando o endpoint de detalhes-do-CastMember](../m14-castmembers-api-interface-adapters/f336-m14-a04-implementando-o-endpoint-de-detalhes-do-castmember.md) · [Escrevendo o teste do endpoint de Delete](../m14-castmembers-api-interface-adapters/f336-m14-a06-escrevendo-o-teste-do-endpoint-de-delete.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vindo a mais uma aula. E bom, nesta aula aqui a gente vai continuar o nosso teste. A gente fez ali o GET, quando ele realmente retorna um item. E a gente vai fazer apenas o teste aí do nosso erro 404. Na verdade não é um erro, né? A resposta é de que não encontrou aquele cache member específico. Então vamos lá. Eu apenas dupliquei aqui, né? Vou só vir aqui. E vou criar um teste aqui para o not found. Not found, ok. Ok, not found. Not found. E bom, eu neste caso aqui, eu já não vou inserir nada. Ou na verdade eu posso até inserir, só que eu não vou buscar nenhum item específico, né? Na verdade eu vou apenas fazer aqui um random guide.

**[00:47]** Random guide. Que vai ser igual ao guide.newguide. Newguide, ok. Vou só pegar esse cara aqui. Importar ele, né? Beleza. Opa, aqui ficou um g sobrando. Então, random guide igual a guide.newguide, né? Beleza. A persistência, eu vou inserir esses carinhas aqui. Eu nem preciso fazer assim, na verdade eu posso já ir direto. Como eu não vou precisar usar eles mais, eu já posso vir aqui. Insert e passar aqui pra dentro, né? Ok. Vou só dar uma aumentadinha aqui na fonte. Pra ficar melhor aí pra vocês verem.

**[01:34]** Beleza. Bom, ok. Virei um guide random aqui, né? Aí, aqui. A response e output. Beleza, ainda vou ter esses caras. Que eles arrecandam por causa desse cara, né? Então, aqui eu passo meu random guide. Random guide, beleza. String, ok. Cache my members, ele vai pegar ele. Ok, e vai me retornar aqui, né? Eu preciso indicar se realmente o response, né? Should not be null, né? E também o response status code should be o status 404 not found. 404 not found. Ok? E bom, o restante aqui eu posso até verificar se veio, né?

**[02:20]** Na verdade, o day aqui que ele vai me retornar vai ser uma error response. Error... Não error response, é error details. Do próprio .NET do .NET Core. Vou só ver aqui. Error detail. Problem detail, né? Problem, opa. Vai ser um problem opa. Problem details. Agora sim. Aí ele vai perguntar aqui se eu quero adicionar o nosso .NET Core MVC até onde está o problem details.

**[03:06]** Se a gente vier aqui vai estar no MVC, problem details, ok. Agora então a gente vai retornar ele. E aí o day daqui ele vai ter na verdade um message. Na verdade eu vou procurar duas coisas, né? Primeiramente eu vou verificar o detail na verdade o title. O title deve ser not found. Só não tenho certeza se esse cara, se ele vai ter o data mesmo. Acho que não, né? Eu acho que ele vai vir direto daqui. Vamos só... Ah, na hora que ela voltar a gente vai confirmar. Mas eu acho que ele já vai vir direto aqui. O output já vai ter um title. E esse title tem que ser not found. Choose be not found not found e a nossa message, ele também vai ter um message aqui.

**[04:02]** Agora a gente vai olhar os details, né? Esse detail tem que ser test member ID que é o que a gente passou. Random guide, not found. Not found Ok Bom, vamos ver se isso aqui já vai dar certo. Vem aqui no Test Explorer nossos testes aqui end-to-end. E esse carinha que a gente está testando agora é o nosso get, né? Então deixa eu só aumentar aqui. GetCategory, GetGenre e GetCatchMember Beleza!

**[04:50]** Vamos lá. E no GetCatchMember not found. Vamos verificar como que vai retornar. Se a gente acertou aí. Acho que vai ser mais... Qualquer erro vai ser erro de verdade é string ali, não bater, algo assim. Mas vamos ver. Vamos lá. Vai rolar. E bom, é mais... Esse test end-to-end não é só pra gente bater ali, ver se está tudo tudo rolando bem. Opa! Bateu! Not found. Realmente bateu certinho, acertamos até as strings. Eu vou até tirar esse ponto aqui, só pra ver se realmente ele está atestando certinho. Vamos ver. Vamos lá. Vamos ver.

**[05:56]** Opa! Boa! Deu erro de fato, né? Falou que deveria ser a mensagem sem um ponto, mas ele encontrou a mensagem com um ponto. Então realmente está certinho. A questão aqui é a gente realmente colocou as mensagens corretas, né? Era só fazer certeza, se não era um falso positivo. Então, boa! Perfeito! Então também aí o cenário de erro, de não encontrar, a gente está verificando que ele realmente está retornando O not found está retornando certinho aqui com a mensagem corretinha. Então está tudo certo. O not found também testado aí. Na próxima aula a gente parte para os próximos endpoints e vai testando, beleza? Bom, muito obrigado por estar comigo e até a próxima aula. Valeu, hein!

---

← [Implementando o endpoint de detalhes-do-CastMember](../m14-castmembers-api-interface-adapters/f336-m14-a04-implementando-o-endpoint-de-detalhes-do-castmember.md) · [Escrevendo o teste do endpoint de Delete](../m14-castmembers-api-interface-adapters/f336-m14-a06-escrevendo-o-teste-do-endpoint-de-delete.md) →
