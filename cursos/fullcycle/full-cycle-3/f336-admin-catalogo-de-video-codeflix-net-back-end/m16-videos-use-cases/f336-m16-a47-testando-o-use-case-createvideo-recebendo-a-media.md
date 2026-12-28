---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 47
titulo: "Testando o use case CreateVideo recebendo a media"
duracao: "08:06"
status: transcrita
conteudo_id: 10077
video_id: "0acf9118-78a9-4f19-ba0c-0c353cb87674"
temas: []
---

# Testando o use case CreateVideo recebendo a media

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testando o caso de exception de not found do video no DeleteVideo](../m16-videos-use-cases/f336-m16-a46-testando-o-caso-de-exception-de-not-found-do.md) · [Implementando o use case CreateVideo recebendo a media](../m16-videos-use-cases/f336-m16-a48-implementando-o-use-case-createvideo-recebendo-a.md) →

## Transcrição

**[00:00]** Opa, fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E na última aula a gente fechou a questão do delete. Ok, vamos voltar aqui. A gente fechou ali o delete. A gente já está com o nosso create, com o nosso delete, com o nosso upload de mídias. Porém, conforme a gente falou no começo, o create, o fluxo padrão que a gente vai usar na nossa aplicação é que o create não suba as mídias. As mídias vão ser, vai acontecer de upload das mídias pelo endpoint de upload de mídias. Porém, caso o usuário queira enviar no próprio create aqui, a gente vai receber também. Então, nessas próximas aulas a gente vai partir para colocar aqui também o recebimento das mídias, caso aconteça. Mas o nosso fluxo, definido até então, conversado com o arquiteto e com o front-end, é que a gente receba no endpoint, na verdade, no caso de uso do create.

**[00:54]** A gente cadastra apenas as informações e, no caso de uso do upload, a gente faz o upload das mídias. As mídias não vão vir aqui e aqui não vai vir a informação. Porém, se aqui vier as mídias também, a gente pode atuar com elas. Então, vamos lá. Bom, vou voltar aqui no nosso create, na verdade no teste. E a gente teste. Está aqui, não é? Vou dar um pequeno zoom a mais. Deixa eu também remover o que a gente já não está usando. Não sei por que ficou alguns carinhas aqui. Vamos remover.

**[01:39]** Beleza? Então, aqui a gente tem alguns testes. A gente tem o create vídeo com todos os animais, create vídeo com banner, create vídeo com castmember, create vídeo com categorias, create vídeo com genres, create vídeo com a thumb, create vídeo com a thumbhawk, create vídeo da rollback, no caso de erro, create vídeo, na verdade show, em vez de castmember id, os shows aqui nas questões de id. E a gente vai ter aqui também o create vídeo with, o próprio, a própria mídia, with mídia, em create vídeo with trailer. Porém, bora criar então o create vídeo with mídia. Vamos lá nos nossos create vídeo with banner, create vídeo with thumb, create vídeo with all images.

**[02:30]** É, ok. Agora vamos então fazer o nosso create vídeo with mídia. Vamos lá. Vou pular esse aqui, crio com todas as mídias, agora com todas as imagens. E agora vamos lá então. A display name vai ser, vamos lá, create vídeo with mídia. Copiei esse cara. Esse cara aqui. Ok, tudo aqui certinho. A história de Mox Carlos a gente vai precisar, vai criar ele com a mídia. A expected banner name, a verdade é que é expected mídia name.

**[03:15]** Expected mídia name, igual, e aí a gente pode pegar a própria, a própria sector ali, na verdade a nossa própria fixture. Pronto. Get valid mídia pack. Ok. Esse é o retorno que vai vir, na verdade. É o retorno. Então o retorno eu vou colocar assim. Vai ser barra, história de barra, e aí a gente entra com a mídia. Ok.

**[04:03]** O que ele está reclamando aqui? Ah tá, estava só aguardando mesmo. Então vai ser expected mídia name, que é o que vai retornar do nosso upload, qualquer coisa que mandar ali, porque só vai ter o mídia name. Então belezinha. Aí o use case, vai ter o create vídeo, né. Vou passar o mock do repositório, beleza, o mock dessa galera toda, e a gente já for com história de mock também. Belezinha. O input, bom, vou criar um input válido, porém, agora, a gente também vai colocar o mídia aqui. E a gente não tem mídia ainda, né. Daqui a pouquinho ele vai dar o erro aqui, mas a gente não tem o mídia, então vamos lá.

**[04:51]** É um file input também, mídia, por depo no. Então aqui, a gente passa a mídia. E aqui também, get valid input with all the images. With all the images a gente não precisa trabalhar então por enquanto. Aqui ele está dando o erro porque não existe, e realmente por enquanto não existe, não precisamos nos preocupar. Vamos voltar. Está aqui para o nosso create video test. Beleza, create valid input, né, mídia. Aí aqui na verdade get valid, get valid mídia path.

**[05:38]** Get valid mídia file input, né. Mídia file input. Ah, mesmo. Na verdade aqui é realmente o get valid mídia path. Na verdade, deixa eu só confirmar. É, get valid mídia file input mesmo. Perdão. Get valid mídia file input, ok. Então eu vou executar o use case, e aí ao final, né, vejo aqui se ele chamou, com todos aqueles dados, né. A belezinha, é para ter chamado, gente a fork. Aí o storage eu verifico se ele chamou aquele cara que eu coloquei, e aqui na verdade eu vou verificar somente o mídia. Deixa eu apagar aqui. Mídia. Ah, aqui na verdade ainda não temos, né, o output aqui ainda não vai retornar o mídia.

**[06:30]** Mas o mídia, poderia ser até o output vídeo, né, mas vai ficar redundante vídeo, né. Pode ser mídia mesmo. O output mídia aqui, ele vai retornar o expected mídia name. Pelo menos é o que a gente espera, né, que ele retorne o expected mídia name. Bom, então esse é o nosso teste, né, não vai estar nada passando ainda. Porque está até quebrando bastante coisinhas ali. Mas bom, a gente vai então na próxima aula partir para implementar esses carinhas que estão quebrando e colocar ali para rodar, né, para ele realmente subir ali a mídia. Beleza? Vamos só pegar o teste aqui. Teste Explorer.

**[07:15]** Vamos ver se já apareceu, né, os nossos testes unitários. Test Application, Generate Video, Delete, Create Video. Aí aqui no Create Video a gente vai ter alguns caras, né, mas Create with Mídia, esse cara aqui. Vamos só dar um run para a gente ver que não está passando. Está passando. E boa, quebrou. Era o que a gente esperava mesmo, né, Create Video Output does not contain. Também tem um input que também não tem, né, o mídia lá. Então, é o que a gente vai fazer na próxima aula. A gente vai partir então para implementar de fato. Fizemos o teste, na próxima aula a gente implementa e depois a gente faz um eventual reset também. Beleza?

**[08:03]** Muito obrigado por estar aqui com a gente na aula e até a próxima. Um abraço para vocês.

---

← [Testando o caso de exception de not found do video no DeleteVideo](../m16-videos-use-cases/f336-m16-a46-testando-o-caso-de-exception-de-not-found-do.md) · [Implementando o use case CreateVideo recebendo a media](../m16-videos-use-cases/f336-m16-a48-implementando-o-use-case-createvideo-recebendo-a.md) →
