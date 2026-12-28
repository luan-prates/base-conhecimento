---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 6
titulo: "Escrevendo o teste do endpoint de Delete"
duracao: "07:38"
status: transcrita
conteudo_id: 9161
video_id: "98eec814-4ae3-4971-bd25-cb443fa1e29b"
temas: []
---

# Escrevendo o teste do endpoint de Delete

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Testando o NotFound do Get CastMembers](../m14-castmembers-api-interface-adapters/f336-m14-a05-testando-o-notfound-do-get-castmembers.md) · [Implementando o endpoint de Delete](../m14-castmembers-api-interface-adapters/f336-m14-a07-implementando-o-endpoint-de-delete.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E na sala que a gente vai partir, a gente fez aqui o nosso GET, né? Já testamos ele bonitinho. Agora a gente vai partir para o nosso DELETE, ok? Vamos lá, criar aqui um novo carinha. ADD. Meu folder, né? E aí vai ser o DELETE CAST MEMBER. DELETE CAST MEMBER. Ok? Nesse DELETE CAST MEMBER aqui, a gente vai ter alguns carinhas. Vamos lá. ADD. CLASS. So DELETE CAST MEMBER API TEST. Ok? Vamos lá. DELETE. Opa! DELETE. CAST MEMBER. API.

**[00:45]** TEST. Ok? Bom, beleza. Então, a gente vai criar ele aqui. A gente coloca ele como PUBLIC, né? Porque vai ser o nosso TEST. PUBLIC. Vamos ver todos esses carinhas aqui. E aqui, então, eu vou colocar que ele vai receber a COLLECTION, né? Nossa COLLECTION BASE. COLLECTION. E aqui NAME OF. NAME OF. E a nossa COLLECTION BASE, qual o mesmo nome dela? Vamos só pegar aqui. Ok. Colar aqui. Beleza.

**[01:32]** Então, ok. A gente vai receber a nossa CAST MEMBER API BASE FIXTURE. E a gente já sabe que ela vai vir pra cá. PRIVATE. RENAME. Vai ser a nossa FIXTURE. RENAME. Só ver aqui o que deu de erro. Ah, na verdade são dois carinhas aqui, né? Beleza, então. E aqui a gente sabe que precisa de um CONSTRUCTOR, né? Pra injetar ela. Perfeito, aqui. Colocamos o CONSTRUCTOR, então. Tudo certo. Belezinha. A gente vai e cria aí o nosso primeiro TEST. Eu vou até puxar aqui o exemplo que a gente fez, opa, na verdade no outro TEST, né?

**[02:18]** No nosso GET CAST MEMBER. Ok, bom. Praticamente igual o que a gente fez aqui no início, né? Eu vou precisar de inserir um item, que é o item que eu vou solicitar pra deletar, né? Então vem aqui. TEST, realmente. Ok. Ah, bom. Vou criar uma listagem e vou inserir esses caras. E aí eu vou pegar um item aqui, um exemplo, o 2, né? Vou inserir todo mundo e agora eu vou solicitar a direção do 2. Então aqui, na verdade, eu vou mandar um DELETE. DELETE. E aí CAST MEMBERS, realmente, eu vou pegar o ID dele. Vamos ver o que ele tá reclamando aqui. Então o nosso CONTAINER DEFINITION for DECONSTRUCT.

**[03:05]** Boolean. Ah, onde será que eu coloquei Boolean aqui? Será que o DELETE não tem um retorno? Deixa eu só ver. DELETE sem OUTPUT. Ok. STRING, só recebe STRING. Beleza, é isso mesmo. Então... É, o nosso DELETE realmente retorna aqui o retorno. Na verdade eu acho que não, né? Eu acho que o DELETE acaba não dando retorno nenhum, mas vamos só confirmar. Nossa, isso aqui tá tão esquisito. Beleza. TASK, beleza. É, realmente eu vou ter que passar o OUTPUT aqui pra ele. E o OUTPUT, quando DELETA, acaba que nem tem OUTPUT, né?

**[03:51]** Mas vamos só confirmar. Como que a gente fez o DELETE ali no GENERAL, por exemplo? DELETE. DELETE TEST API. É, foi OBJECT aqui. E no fim, esse OBJECT a gente nem testou ele realmente. Deixou ele só. Só pra verificar. O RESPONSE retornou. O OUTPUT SHOULD NOT BE NULL. Beleza, tem que ter um OUTPUT. E é, o OUTPUT SHOULD NOT BE NULL, mas eu não coloquei qual o OUTPUT. Porque ele retorna 204, né? 204 é NO CONTENT. Então realmente nem deveria ter OUTPUT aqui. Que deve ser somente um STRING vazia, né? Um objeto vazio. Mas ok. Então aqui a gente realmente faz igual a gente fez ali. Só manda um OBJECT aqui.

**[04:36]** OBJECT. Sério que o OBJECT não vai passar nada. Então, belezinha. Na verdade até... mas deixa assim. Manda um OBJECT aqui que a gente nem vai precisar do retorno dele. CACHEMEMBER. E eu passo o ID. E mando bala, né? E aí o OUTPUT eu espero que realmente a RESPONSE seja uma RESPONSE NOT NULL. Também espero que o STATUS seja um NO CONTENT. Então não precisa nem vir nada de... 204 NO CONTENT. Ok? E aí o que eu faço? Eu verifico se esse ID ainda existe lá no meu banco de dados. Então eu venho aqui no PICTURE.PERSISTENCE.GETBYID Que ele vai me retornar um CACHEMEMBER, né?

**[05:22]** E aí eu coloco então o ID do meu CACHEMEMBER. Que eu quero ver se ainda existe lá. É um BID. Ok. Então eu venho aqui. VAR, né? CACHEMEMBER.EXAMPLE Igual a WHICH aqui pra ele dar seu resultado mesmo. E aí o que eu faço? Esse cara tem que ser NULL. Ele não pode ter encontrado esse cara, né? No banco não pode existir mais. Então SHOULD NOT BE NULL. Ok? Opa, na verdade SHOULD BE NULL, né? Esse cara tem que ser NULL. Ele não pode existir mais. Vamos ver se esse teste aqui vai passar. Se esse teste está ok. Bom, o NOT FOUND que a gente havia feito ali no GET, né?

**[06:09]** Deu erro aqui só porque eu alterei aquele ponto pra ver se dava erro. E realmente deu erro. Mas a gente vai ver agora que está passando bonitinho ali. Beleza? Vamos VAR. Vai rodar. Acho que está BUILDANDO aqui ainda. BUILDOU. Agora sim vai rodar. Começou a rodar. Passou e passou. Ok. Só que o teste que a gente fez agora é o DELETE, né? Então vamos lá. Nossa, acabei pegando, né? Ficou com o nome de GET aqui e tudo. DELETE e DELETE. E aqui também, né? DELETE. Beleza. Bom, agora sim melhorou. Vamos ver.

**[06:54]** Realmente ele vai dar um erro agora, né? Provavelmente o erro que ele vai dar é que ele esperava que viesse um 204. E retornou um 404, né? Do NOT FOUND, porque essa rota ainda realmente não existe. Vamos lá. E isso. Ele esperava, né? No CONTENT, porém, veio um 405, na verdade. Método natural, né? Essa rota existe, mas não aceita esse método. Beleza. Quanto ao teste, é isso aqui. Então, nosso teste está aí, está belezinha. Na próxima aula a gente parte para implementar de fato o controller que vai responder aqui na nossa lista de DELETE. Beleza? Obrigado pela presença e até a próxima aula. Valeu, hein?

---

← [Testando o NotFound do Get CastMembers](../m14-castmembers-api-interface-adapters/f336-m14-a05-testando-o-notfound-do-get-castmembers.md) · [Implementando o endpoint de Delete](../m14-castmembers-api-interface-adapters/f336-m14-a07-implementando-o-endpoint-de-delete.md) →
