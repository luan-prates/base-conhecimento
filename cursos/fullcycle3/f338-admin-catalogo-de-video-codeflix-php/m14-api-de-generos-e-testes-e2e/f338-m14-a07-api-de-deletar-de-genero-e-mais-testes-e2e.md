---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API de gêneros e testes e2e"
aula: 7
titulo: "Api de deletar de gênero e mais testes e2e"
duracao: "05:11"
status: transcrita
conteudo_id: 8046
video_id: "c06f3a58-ecf0-4f12-aa17-65e45586b216"
temas: []
---

# Api de deletar de gênero e mais testes e2e

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API de gêneros e testes e2e](f338-m14-api-de-generos-e-testes-e2e.md)

← [Api de atualizar de gênero e testes e2e](../m14-api-de-generos-e-testes-e2e/f338-m14-a06-api-de-atualizar-de-genero-e-testes-e2e.md) · [Testar manualmente a api de gêneros com o postman](../m14-api-de-generos-e-testes-e2e/f338-m14-a08-testar-manualmente-a-api-de-generos-com-o-postman.md) →

## Transcrição

**[00:00]** Nesse teste de API Dedicated, o que me faltou? Faltou a gente testar as validações, que no caso eu passei dados válidos. Se eu, por exemplo, não passo Names ou não passo Categorias, a gente já sabe que está validando, mas é importante a gente garantir isso através dos testes. Embora a gente tenha esse teste também lá no nosso UseCase, embora se não passar essa entrada, ou seja, aquela entrada por algum motivo eu não validei, a gente tem essas validações lá no nosso UseCase, só que lá estoura um erro 500 porque passou alguma coisa entrada para lá. Ou seja, a nossa própria entidade, ela se valida. Enquanto eu vou duplicar isso daqui, agora eu vou testar as validações. Vou pegar esse primeiro aqui. Vou passar um valor válido.

**[00:46]** Nem preciso passar um valor válido porque nem vai chegar na validação, ou seja, nem vai chegar nesse cara aqui, nem aqui também. Eu só vou passar um array. Primeiramente eu vou testar esse cara aqui, então eu vou passar um fakeValue. Lembrando que nem vai chegar nessa validação que vai ver se esse registro existe ou não, porque vai parar antes de chegar no nosso próprio controle, no nosso próprio request valideiro. E vai validar que andam com as categorias. O nosso assertStatus aqui não é este, ele é um processableEntity, que é um 4, 2, 2. Beleza?

**[01:32]** Vou abrir esse cara. Passou. E agora eu vou testar a estrutura. Dependendo de onde eu passar a estrutura aqui, qual que é a estrutura? Na mensagem aqui, na mensagem. No primeiro parâmetro, e no segundo ele vai me dar um erro, com erros de categorias IDs. Vamos ver. A estrutura está certinha. Eu vou dar todos os testes de arquivo. Apaguei todos os testes para no geral, mas está valendo também. Bem rápido é que os testes, assim bem que sei. O que mais a gente pode fazer agora? Já vamos, ainda dá tempo.

**[02:18]** Eu vou fazer aqui o nosso vDestroy. Deixa eu começar aqui pelo notFound. Vamos abrir lá o nosso teste. Vou tentar deletar o teste. Delete notFound. Vou notFound.delete. Não precisa passar na categoria. Vou ativar um delete JSON. E eu não passo nada no payload. Pode fazer isso aqui e ele vai me dar um notFound. E se eu passo o valor correto? Eu nem vou verificar se realmente removeu do banco, porque a gente já tem testes que faz isso, tanto na nossa camada de infra, também tanto no nosso use case.

**[03:11]** Então, eu estou tranquilo na relação a isso. Vamos lá passar no gênero básico. Então agora eu passo o valor errado e aqui ele me retorna um noContent. Exatamente um 204. Perfeito. Um teste feliz. Se eu rodar, obviamente não vai passar. Se eu rodar todos os testes do arquivo, vai falhar dois. Veja, dois falhos. E aqui então a gente implementa. Vou injetar aqui o nosso use case de delete.

**[03:56]** Delete o join use case. Use case. Execute. A gente passa o input também onde quer. Execute. A gente passa o input também onde quer. Aqui é o input de que quer. Onde a gente passa o id. Vou deixar tudo assim. Sem passar o parâmetro almeada, só para nervosidade nesse caso aqui, quando tem poucos parâmetros. Eu posso verificar se retorna o que eu faço, mas nem preciso, sinceramente.

**[04:45]** Se retorna falsa, é porque deu um exception. Se não tiver um exception, o próprio Laravel que vai instalar um exception para mim, tem que instalar mesmo. Agora eu vou simplesmente fazer um return. Response. No content, veja, me retorna um 204 por default. É isso que eu preciso. Vou rodar aqui os testes de novo, todos os testes do arquivo. E está passando certinho. É exatamente o que a gente precisa. Nossa API está prontinha.

---

← [Api de atualizar de gênero e testes e2e](../m14-api-de-generos-e-testes-e2e/f338-m14-a06-api-de-atualizar-de-genero-e-testes-e2e.md) · [Testar manualmente a api de gêneros com o postman](../m14-api-de-generos-e-testes-e2e/f338-m14-a08-testar-manualmente-a-api-de-generos-com-o-postman.md) →
