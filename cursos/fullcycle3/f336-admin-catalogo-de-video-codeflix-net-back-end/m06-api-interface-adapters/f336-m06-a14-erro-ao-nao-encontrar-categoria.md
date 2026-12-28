---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 14
titulo: "Erro ao não encontrar categoria"
duracao: "10:42"
status: transcrita
conteudo_id: 8078
video_id: "a4be15dc-d67c-4044-b0ab-8b72e856541b"
temas: []
---

# Erro ao não encontrar categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Implementação buscar categoria pelo id](../m06-api-interface-adapters/f336-m06-a13-implementacao-buscar-categoria-pelo-id.md) · [Teste endpoint delete category](../m06-api-interface-adapters/f336-m06-a15-teste-endpoint-delete-category.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. Bom, na última aula a gente fez aqui o GetCategory, o test, né, também a implementação do GetCategory. E eu vou até rodar aqui pra gente ver, né. E aí tá funcionando, tá cadastrando, a gente fez o CreateCategory ali, o endpoint de criação de categoria. Agora a gente fez o endpoint de consulta da categoria, né. Deixa eu só pegar aqui. Bom, na verdade tem que aparecer, apareceu. Beleza. Tá aqui, né, o post. Vamos criar uma categoria aí de exemplo, por enquanto o banco está em memória, né. A categoria vai ser Adventures, aventuras, né.

**[00:47]** A descrição vai ser GetCheckTest e vai estar ativo. Vamos desmantelar esse carinha. E belezinha, cadastramos aqui. Aqui é o que retornou, 201 created, né, retornou aqui um ID bonitão. Vamos pegar esse ID. E agora a gente faz uma consulta ali no endpoint que a gente definiu ali embaixo. Deixa eu só pegar aqui. No Get, né, aí a gente faz a consulta por esse ID. Faz aqui o ID, bate lá. Belezinha, tá trazendo. É o que a gente fez, segundo você dizer, é o que a gente fez o teste, depois fez ali. E certinho, beleza, tá aí tudo bem. E se eu pego, né, um cara que nem existe aqui? Ele vai dar o exception, que é o que a gente esperava, né. Mas aí ele realmente, ele passou ali pela nossa catástrofe de erro que a gente fez lá no create.

**[01:36]** Perfeito. Me retornou aqui um JSON, um problem details, bem bonitinho, né. Veio aqui o stack trace até. Belezinha, é o que eu precisava mesmo, então, show. Só que, né, na verdade isso aqui veio errado, né. Se a gente pensar, ele não encontrou o recurso. Então, unprocessable entity não tá fazendo muito sentido aqui. Unexpected error a gente poderia, né. Esse erro aqui a gente pode dar uma segmentada melhor nele aí. A gente sabe que vai acontecer na not found, às vezes. Então a gente pode acabar colocando um tipo aí desse detalhe, né, como not found. Ok? Aqui o detail já veio bonitão. Também o stack trace também já veio, beleza. Então a gente não precisa mexer, né. Mas bom, se a gente for ver aqui, né. O type, o title e o status e também esse código aqui, né.

**[02:24]** 422, a gente vai ter que mexer, beleza. Então é isso aí que a gente vai fazer. E a gente vai fazer seguindo o que eu estou dizendo, né. Então eu vou criar um novo carinha aqui, né. Que vai ser o get quando o nome existe. Vamos lá. Esse aqui é o get category. Belezinha, get category. Agora a gente precisa do get category, né. true when not exists, né. Bom, vai lançar exception, né. Quando não existe. When not found, né. Fica melhor. When not found. Quando não é encontrado, lança exception. Beleza. É o que a gente falou com esse cara. E ok. Então aqui é o novo cadastro. Na verdade eu não vou cadastrar, né. Na verdade eu vou ter que cadastrar as 20 categorias aqui.

**[03:09]** Só que ao invés de eu pegar uma aqui. Eu vou acabar gerando um guide aqui. Random guide, né. Guide, ok. E aqui eu vou gerar um guide andrômico. Guide. Opa. Estragarei ele aqui. Using system. Eita. Using system. Beleza. Agora foi. New guide. Ok. Vai gerar um novo guide aí. Andrômico. Ok. Vai gerar aqui. E aqui esse cara eu vou passar aqui. Então. Que ou seja, né. Vai existir uma categoria que não existe. Não cadastrei uma categoria pra esse vídeo, então. É pra não existir. Aqui ao invés de categoria model output. Vai me retornar um problem details.

**[03:55]** Problem details. Que já é do próprio Aspiration MVC aí. Ok. Então beleza. Tá aqui. Aqui eu pego o response output mesmo. Então é o response. Realmente. Espero que ela venha válida, né. Não esteja nula. A response status code. Ele deve ser not found. Então. Status 400. 400. E 4 not found. É o que eu espero, né. Não é o contrário. Recurso. Recurso não é o contrário. Ok. Bom. O output id aqui. Não tem id mais. Aqui na verdade agora. Vai ser então. As propriedades que a gente espera, né. Do nosso output. Vamos até. Apagar essa galera aqui que está abaixo.

**[04:40]** A gente não precisa mais dela. Ok. Então o que eu preciso aí testar no output, né. O status, né. Eu quero que o status. Seja. É. Inclusive. Eu estarei o compiler também, né. Então. Estou brincando com ele um pouquinho. Ele até melhorou a inteligência. Ficou bem mais espertinho, né. Então ok. Eu quero que o status, né. Seja realmente o not found. Também. Vamos ver. O title. Eu espero que o title esteja not found também. Beleza. Vamos ver se o compiler vai. O detail. Ok. Aqui ele não acertou, né. Mas a category. Eu vou passar o id da category. Not found. E aqui eu pus um ponto, né. O jeito que a gente seguiu quando a gente fez isso aí. Vamos lá. Aqui vai vir o qual?

**[05:25]** O que ele não achou, né. Para o id. Então vai ser esse cara. Ok. A gente já tem o title, na verdade. Details. Vai ter mais uns carinhas aqui. Vamos ver qual mesmo. Vamos ver se o compiler já vai chutar alguém. Não. Ainda não. Vamos lá. Output. O type. É. O type, né. A gente ficou como sendo not found. Not found. A gente poderia até. Deixa eu só confirmar como que a gente fez lá no. No nosso create. Cenário de erro. A gente espera que o type esteja em protocolor antes. Ok, então. Aqui a gente põe not found mesmo.

**[06:10]** O type not found. Então o title está belezinha. Details. Status também. Vamos ver o que mais a gente precisa aqui. No output mesmo. Status. Ok. Details. Title e type. É. Acho que tudo a gente colocou, então. Nosso detail está falando certinho a categoria. O nosso title é not found. Nosso type aqui também é um not found. Not found. Title not found. E o nosso detail ali. Então. Perfeito. Então é isso que a gente quer receber quando não encontrar. E claro. Eu preenchi aqui com 20 categorias. Inseri lá. Mas essas 20 categorias aí. Elas não. Não foram as que eu busquei. Então ele vai dar o erro. Pelo menos era o esperado.

**[06:56]** Vamos lá. Enche o end test. Vamos lá. Enche o end test. Aqui no nosso endpoint do... Do get categoria. Então. E vamos rolar esses dois caras e ver. É pro primeiro passar. Ou o segundo vai dar erro aí? Seguindo. Ok. Que erro que ele deu, né? Ah. Esperava receber um 404. Recebeu um 422. Ok. Então. O resultado que já está lá dentro. Já está no nosso exception, né? Do not found. O que a gente precisa mesmo. É vir aqui no nosso... Application, né? Lá no nosso filtro de erro. Filtro global de erro. Ok. Aqui no nosso filtro global de erro. A gente já tem alguns carinhas, né?

**[07:41]** Tem esse exception aqui. Que é... Quando ele for o end-stabilization. A gente pode adicionar um carinha novo aqui. Else. If. Bom. Se for... Um... Not found, né? Not found exception. Algumas coisas vão mudar aqui, né? A exception aqui vai ser o not found. Na verdade eu acho que eu nem preciso da exception not found, né? Aqui eu... Até acredito que eu também não precisava transformar ela. Vamos ver se eu não transformar. Ok. Eu posso pegar a própria exception aqui, né?

**[08:32]** Porque a message... Eu já tenho a message mesmo. Então, não vai ter erro nenhum. Eu não preciso de nenhum item específico dela. Então, beleza. Eu não preciso transformar. Aqui eu também vou acabar não transformando. E aqui eu mando a exception mesmo. Ok. Bom, mas o not found, o title, né? O title aqui vai ser not found. Enquanto que o nosso status vai ser o 404. 404. Not found. Beleza. Aqui também a gente colocou um not found.types, né? Caso o front queira se guiar pelo type em vez de se guiar pelas strings, né? Ah, pra fazer um translate funcionar do lado do lado dele. Ele pode mandar bala com o not found. E o details, né?

**[09:17]** Exception.message. Perfeito. Vamos ver se agora vai passar. Opa, não passou, né? Ele esperava que o detail fosse, né? Category, tal, tal, tal, not found. Mas o que ele recebeu foi isso aqui. Eu acho que ele esperava um ponto que não veio, será? Detail, né? Vamos lá no teste. Ah, nossa, eu coloquei um ponto e vírgula aqui. Que loucura.

**[10:02]** Vamos ver agora. Vamos jogar tudo já pra ver se dá tudo certinho. Show, passou. Dessa vez passou ele, então. O nosso not found, né? Quando não encontrar, lança exception. Lançou, de fato. Foi o que eu peguei aqui por fora do teste. E bom, e é isso. Essa aula aí era isso pra gente fazer o caso do quando não encontra. Então são esses dois casos que a gente tem no GAT. Próxima aula a gente já parte pro próximo endpoint. Beleza? Bom, espero que você tenha gostado. Muito obrigado por estar comigo mais nessa aula. E até a próxima aula, hein? Abração.

---

← [Implementação buscar categoria pelo id](../m06-api-interface-adapters/f336-m06-a13-implementacao-buscar-categoria-pelo-id.md) · [Teste endpoint delete category](../m06-api-interface-adapters/f336-m06-a15-teste-endpoint-delete-category.md) →
