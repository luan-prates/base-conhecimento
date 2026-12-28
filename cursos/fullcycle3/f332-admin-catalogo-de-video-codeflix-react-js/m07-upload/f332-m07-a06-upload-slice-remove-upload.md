---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Upload"
aula: 6
titulo: "Upload Slice Remove Upload"
duracao: "07:08"
status: transcrita
conteudo_id: 10414
video_id: "3abdf3d3-d91d-47c9-9acd-f9a411d4e12d"
temas: []
---

# Upload Slice Remove Upload

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Upload](f332-m07-upload.md)

← [Upload Slice Add Upload](../m07-upload/f332-m07-a05-upload-slice-add-upload.md) · [Upload Slice Update Progress](../m07-upload/f332-m07-a07-upload-slice-update-progress.md) →

## Transcrição

**[00:00]** Fala galera, como é que vocês estão? Espero que vocês estejam muito bem, eu estou muito bem, seja muito bem-vindo, seja muito bem-vinda a mais uma das nossas aulas. Galera, a gente vai dar continuidade aqui na parte de upload, porque a gente vai aqui cobrir todas as funcionalidades, né? Por enquanto a gente só colocou o adicionar, a gente vai fazer o remover, a gente vai fazer ali o progress e muitas outras coisas, mas é importante que a gente entenda aqui o nosso passo a passo. E pra isso, nessa aula, o que a gente vai fazer é a gente vai dar continuidade ali no nosso slice, porque agora as coisas vão ficar um pouco mais interessantes, a gente vai começar a adicionar mais funcionalidades, entender como é que elas se linkam dentro do nosso projeto e daí a gente consegue evoluir mais e mais, beleza? Então, vem aqui comigo, deixa eu mudar aqui minha tela pra gente dar continuidade. Olha só, a gente parou aqui na última aula, adicionei dispatch, a gente já fez aqui algumas coisas e tal, tá legal?

**[00:50]** Mas vamos voltar aqui pro meu slice. Olha só, meu slice tá simples, tá bonitinho. Por enquanto eu só fiz a adição desses elementos e agora eu quero fazer também a remoção. Então, o remove aqui é muito simples, então a gente pode vir aqui e chamar o removePilot. A gente vai ter uma action aqui, no nosso caso, o que eu preciso fazer é só ver pelo id, né? Então a gente poderia fazer dessa forma aqui. O compile sugere que a gente utiliza o findIndex e funcionaria até rápido, né? A gente dá um splice ali, a gente quebra aquele elemento. Outra ideia também poderia ser simplesmente pegar o id pelo payload, né?

**[01:37]** Então a gente poderia fazer algo dessa forma e retornar um novo estado, onde o único elemento que não estaria ali seria esse da... ...do card de nosso encontro. Eu vou deixar aqui por enquanto, depois a gente pode voltar e refatorar, tá certo? Sem problema nenhum, vai funcionar os dois no nosso caso. E aqui a gente já pode inclusive testar, né? Caso a gente queira adicionar ou remover um desses elementos aqui, a gente poderia disparar as ações. Lembra que também, se eu voltar aqui, né? Eu vou ter o meu removeUpload agora, a gente tem que exportar ele. E aqui no meu videoCreate, deixa eu voltar aqui um pouquinho. A gente tinha disparado essa função de adicionar e agora eu vou aqui dar um dispatch.

**[02:25]** removeUpload Eu vou salvar aqui const mockId meuId, beleza. Eu vou salvar esse carinha aqui. E pra ser mais sincero, eu vou trazer esse dispatch pra dentro do handleSubmit, tá bom? Só pra gente ter um controle maior, pra não depender muito do render, tá? E aqui agora a gente vai dar um remove. Beleza, perfeito, maravilhoso.

**[03:10]** Olha só, a gente vai remover depois de 300 milissegundos. Então, eu vou fazer isso aqui agora. Olha só que legal. Então, aqui eu posso simplesmente chamar, né? Não interessa se o meu vídeo tá aqui ou não. A gente vai ter o nosso addUpload, tá bom? Então, a nossa função aqui, se eu vier na action, tá vendo? Dá upload barra addUpload e ele passa aqui o nosso arquivo, o nosso videoId, o nosso field. E depois de algum tempo, olha só, ele removeu passando exatamente o mesmo id que a gente tinha criado. Então, o nosso state, ele foi de ter um arquivo aqui com o addUpload pra remover aqui o nosso arquivo com esse id.

**[03:56]** Então, dessa forma aqui, a nossa action consegue logar o meu estado. Então, se eu vier aqui no meu slides, olha só. Vamos ver o que ele vai trazer aqui pra gente. Vou dar um console.log no index. Aliás, ele vai dar um erro porque eu esqueci do oddLog. Prontinho. E aí eu vou adicionar esse carinha aqui, olha só. Então, o index aqui, ele tá dando como menos um. Então, tem alguma coisa errada aqui. Vamos corrigir. Vamos tentar uma outra abordagem.

**[04:42]** Então, a função inicial tá funcionando. O problema é que a gente tá passando um payload diferente, né? Então, vou adicionar ele aqui, vou chamar ele na mão. Outra coisa bem bacana do Redux Toolkit, na verdade, dessa extensão, é que a gente tem acesso aqui às ações. Então, no add, olha só. Vou pegar aqui o id. E aqui agora, a gente tem o nosso remove. Tá vendo que ele tá chamando com id diferente? Então, olha só. Eu vou fazer. Simplesmente eu vou pegar aqui esse id. E aí, a gente vai, dentro do nosso slice agora, chamar essa função direto. Então, eu vou vir aqui no role, da action, né?

**[05:27]** Que a action tá passando um valor diferente. Vou copiar. Esse aqui. A gente tem, na verdade, acesso até o objeto. Vou vir aqui no meu dispatch. Vou colar. E eu vou aqui no meu add. Vou pegar exatamente o id correto. Prontinho. E aí, ao disparar, essa ação, tá vendo? Ele chamou aqui de novo. O remove, upload. E aí, agora sim, o nosso state, né? Aqui, se a gente vier, tá limpo. Então, o problema em si é mais porque, como eu tô querendo demonstrar pra vocês, a gente tá passando um id aqui. Então, eu tô chamando o mock id, né? E eu tô passando o id errado. Então, se a gente vier pra cá, e simplesmente chamar dessa forma, o nosso estado vai responder de acordo.

**[06:13]** Eu vou comitar aqui as ações. A gente vai vir aqui. E olha só. Adicionei o upload. Então, aqui a gente tem um item. Remove o upload. Agora, o nosso valor aqui tá zerado. Perfeito. Maravilhoso. Então, as nossas duas funções, elas estão funcionando corretamente. Eu vou deletar esse exemplo de código aqui por enquanto. E a gente vai voltar aqui pro nosso slice. Porque a próxima função que a gente vai fazer é justamente de aumentar a questão do progresso, do progresso do arquivo em si. Beleza? Então, galera, eu espero que vocês tenham curtido essa aula. Se ficou alguma dúvida, manda aí nos comentários, tá bom? Se a dúvida é muito importante pra você, muito importante pra mim, nos ajuda a criar o curso, tá?

**[06:58]** Me adicione em todas as redes sociais. Vitor, MLK, todas elas, tá bom? Eu vou ficando por aqui. Eu vejo você no nosso próximo. Beleza? Até mais.

---

← [Upload Slice Add Upload](../m07-upload/f332-m07-a05-upload-slice-add-upload.md) · [Upload Slice Update Progress](../m07-upload/f332-m07-a07-upload-slice-update-progress.md) →
