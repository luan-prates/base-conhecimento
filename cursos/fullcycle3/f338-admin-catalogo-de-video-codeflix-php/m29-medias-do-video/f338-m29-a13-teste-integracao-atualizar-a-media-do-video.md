---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Medias do vídeo"
aula: 13
titulo: "Teste integração atualizar a media do video"
duracao: "05:24"
status: transcrita
conteudo_id: 8919
video_id: "bdaa4c2c-fd86-4dba-9bd6-a074aa033d9c"
temas: []
---

# Teste integração atualizar a media do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Medias do vídeo](f338-m29-medias-do-video.md)

← [Refatorar o update media e usar sigle responsability principle](../m29-medias-do-video/f338-m29-a12-refatorar-o-update-media-e-usar-sigle.md) · [Atualizar a media do video](../m29-medias-do-video/f338-m29-a14-atualizar-a-media-do-video.md) →

## Transcrição

**[00:00]** Então, agora o que a gente vai fazer? Vou começar pelo teste onde nós vamos testar tanto o processo de atualização da mídia do vídeo, que é o próprio vídeo, que é a mídia do vídeo, enfim, e vamos validar se foi funcionado certinho. Então, como a gente começa pelo teste, eu vou copiar esse teste aqui, que ele é a mesma coisa, muda poucas coisas. Vou deixar aí embaixo que depois a gente pode até pensar em utilizar um provider para testar várias possibilidades. Beleza? Só que esse aqui eu vou chamar de vídeo para mídia, vídeo. Certo? Então, agora eu não vou passar mais o trailer file, eu vou passar aqui o vídeo, vídeo file, passo o objeto de valor, passando o vídeo, beleza, passo processando, insiro, a quantidade tem que ser zero, atualizo, vídeo.id tem que estar ok, o mídia, acho que aqui está tudo certo, agora para frente. Aqui, ao invés de utilizar o trailer, eu vou pegar o nosso vídeo file. Beleza? Acho que é só isso, foi bem simples. Tem que implementar aqui agora, deixa eu criar primeiramente o nosso vídeo trailer. Esse vídeo trailer eu posso copiar daqui, onde nós vamos utilizar agora a mídia, vídeo. Aqui eu simplesmente mudo os itens, que é no caso o vídeo file, aí

**[01:49]** aqui eu pego o relacionamento vídeo, retorno o vídeo do vídeo, deixa eu só conferir no nosso model, vídeo, qual foi o nome? Se eu coloquei vídeo ou se eu coloquei mídia? Mídia, olha só, já ia dar um erro aqui, porque é mídia. Então, certo, se eu somo desse nome dessa variável, para mídia, vídeo, aqui o tipo, muito importante esses tipos para a gente não esquecer, esse tipo vai ser do tipo vídeo. Beleza, então aqui o nosso vídeo trailer está pronto e agora vamos implementar aqui também. Agora eu vou chamar o nosso mídia, vídeo. Perfeito, só isso e nada mais. Vamos rodar o teste para ver o que aconteceu, se eu acertar de primeira vai ser lindo. Não foi de primeira, deixa eu ver aqui, ele está esperando uma, mas encontrou duas, dois registros em questão de quantidade. Então, aqui, está no teste certo, mídia, vídeo, ele está encontrando duas, esse tipo também está ok. Para conseguir fazer o teste, o que eu vou fazer? Eu vou tirar isso daqui, depois a gente volta no Ctrl-HC, vou testar apenas o primeiro processo,

**[03:36]** vou aumentar até aqui, para verificar o que está acontecendo. Vou rodar de novo, já está falhando, definindo a variável entityDB, porque aqui, estou usando essa verificação aqui no final, mas, e não cria essa variável, porque eu só estou criando ela aqui. Vou pegar o nosso response desse primeiro update, vou rodar de novo, retorno NULL, vou remover essa exceção, depois eu verifico ela, depois eu trabalho nesse cara. Ah, porque também faltou a implementação no repositório, então eu retorno disso. Rodo de novo, beleza, então ele está inserindo com sucesso. Vamos verificar se a quantidade é 1, tem que ser 1, depois que atualizo. Continua tudo ok, beleza. Vamos ver esse teste aqui, foi só para testar mesmo. Deixa eu atualizar a nossa entidade, colocando um novo trailer, eu tenho que fazer um setVideoFile, agora sim. Test2MP4, status completo, WinCodedPath, Test2XPTO, agora está um erro ali na implementação em si. Esse aqui vai dar erro, porque a gente não implementou essa questão. Rodo aqui de novo e passou. Então, na próxima aula, a gente faz aqui

**[05:22]** para retornar também o vídeo.

---

← [Refatorar o update media e usar sigle responsability principle](../m29-medias-do-video/f338-m29-a12-refatorar-o-update-media-e-usar-sigle.md) · [Atualizar a media do video](../m29-medias-do-video/f338-m29-a14-atualizar-a-media-do-video.md) →
