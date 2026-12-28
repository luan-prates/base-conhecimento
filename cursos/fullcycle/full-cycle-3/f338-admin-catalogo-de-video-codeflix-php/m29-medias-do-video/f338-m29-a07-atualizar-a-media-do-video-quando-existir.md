---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Medias do vídeo"
aula: 7
titulo: "Atualizar a Media do Video quando existir"
duracao: "05:25"
status: transcrita
conteudo_id: 8913
video_id: "43a2fb7e-0368-4318-b291-92617fda9831"
temas: []
---

# Atualizar a Media do Video quando existir

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Medias do vídeo](f338-m29-medias-do-video.md)

← [Teste de integração da edição da media do video](../m29-medias-do-video/f338-m29-a06-teste-de-integracao-da-edicao-da-media-do-video.md) · [Validar que realmente está atualizando a media do video](../m29-medias-do-video/f338-m29-a08-validar-que-realmente-esta-atualizando-a-media-do.md) →

## Transcrição

**[00:00]** Agora eu quero trazer um problema que é muito difícil de a gente pegar, mesmo fazendo o teste dessa forma que a gente está fazendo aqui, uma cobertura de teste muito bem feita, às vezes passa batido, porque quando eu atualizo a mídia do vídeo, pode sim, a gente está nocimento de 1 para 1, ele insira mais um registro, então com isso você vai tendo vários registros ali, e quando você se dá conta disso, imagina um sistema grande, tem ali milhares de inserções, então quando você se dá conta disso, o banco já está estourado, está cheio de registros ali que não servem para nada, você nem sabe o que vai fazer com isso, então para simular esse erro, o que eu vou fazer, vou chamar esse cara aqui 3 vezes, então o que eu deveria fazer, eu deveria simplesmente fazer o update, nunca inserir de novo, então logo a quantidade de mídias de vídeo na tabela, ou seja, a quantidade de registros na tabela de mídias de vídeo, tem que ser 1, independente da quantidade de vezes que eu chamei aqui, porque na primeira vez ele cria, e na segunda ela update, na terceira update, e assim por diante, então vamos rodar aqui, e veja que já errou, olha só, encontrou 3 registros, então perceba, que mesmo utilizando aqui o nosso update do larval, que é muito bom, nesse caso aqui ele não serve para a gente, porque eu inseri um novo, por que?

**[01:09]** Porque os dados aqui mudou, então se eu mudo os dados, e passo o update do larval, ele dá erro, então o que a gente vai fazer para resolver esse caso? Existe uma técnica que a gente pode fazer, eu vou verificar se já existe um trailer, então pega aqui, já existe, então faço aqui um first, se existir, esse cara aqui retorna o próprio registro, então ele retorna o próprio registro, se não existir retorna o novo, então já está sacada, então se eu estiver inserindo, o que eu vou fazer? Eu vou passar aqui um create, se eu estiver atualizando, eu vou passar aqui um update, só isso e nada mais, então isso aqui já vai resolver para a gente, então basicamente o que eu preciso trocar aqui é o nome da action, então eu vou criar aqui uma varial chamada action, então se existir a action vai ser create, se existir vai ser update, caso contrário vai ser create, deixa eu ver se ficou certo, exato, então se existe update, se não existe, create, então nós criamos a nossa action, aqui eu troco o nosso update ou create, e passo a action que for dinâmica, roda aqui o teste de novo, e vamos ver por que, olha, deu o mesmo erro, aqui, create ou update, beleza, é porque já existe, se eu só zerar esses dados aqui, e vamos ver, vou criar aqui, 20db mesmo, certo, então

**[02:59]** se existe é update, se não existe, create, então se existe esse relacionamento, o que vai se relacionar é trailer, lá no nosso model, só para dar uma conferida, deixa eu abrir aqui o nosso model vídeo, vídeo, o próprio model vídeo mesmo, deixa eu ver se é trailer, trailer, está retornando, às vezes eu esqueço, retorna aqui, hash form, está flutuando aqui pelo tipo, perfeito, e deixa eu ver por que esse cara aqui, não retornou, deixa eu só dar um vardamp nesse carinha aqui, um vardamp, nisso, vou rodar esse teste de novo, olha só, create, create, create, o primeiro deve ser create, o segundo update, depois update, então, aqui, errado, algo errado não está certo, vou ver aqui por que, pensar aqui, teoricamente está certo, deixa eu só dar um damp nesse cara aqui para a gente ver, deixa eu rodar aqui de novo, e vamos ver, vamos ver, create, no, retornou no, tá, esse cara aqui está retornando no, não pode retornar no, tem que retornar o próprio, aqui, media types, passei vídeo, é por isso, lá no nosso relacionamento,

**[04:41]** eu estou filtrando pelo media types correto, que no caso é trailer, facíl, é isso, rodo de novo, e passou, deixa eu só remover aqueles dampzinhos lá, e aqui está perfeito, então veja que agora eu estou garantindo que está inserindo, ou seja, dependente da quantidade de vezes que eu chamar o update, ele tem apenas um, eu vou deixar duas vezes aqui, só para deixar bem exemplificado, porque cada vez que eu faço a chamada, ele chama de novo, faz update, faz vários processos, é só para garantir que realmente não está inserindo novos registros, do teste novo, e está passando bonitinho, exatamente como eu preciso, é isso aí, e bora para a nossa próxima aula.

---

← [Teste de integração da edição da media do video](../m29-medias-do-video/f338-m29-a06-teste-de-integracao-da-edicao-da-media-do-video.md) · [Validar que realmente está atualizando a media do video](../m29-medias-do-video/f338-m29-a08-validar-que-realmente-esta-atualizando-a-media-do.md) →
