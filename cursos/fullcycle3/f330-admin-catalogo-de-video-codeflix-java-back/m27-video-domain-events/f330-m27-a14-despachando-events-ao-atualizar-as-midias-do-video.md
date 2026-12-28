---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Video domain events"
aula: 14
titulo: "Despachando events ao atualizar as midias do video"
duracao: "12:02"
status: transcrita
conteudo_id: 10206
video_id: "c5df4183-0ca6-431d-a902-21f5e9bae627"
temas: []
---

# Despachando events ao atualizar as midias do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Video domain events](f330-m27-video-domain-events.md)

← [Testes integrados para o rabbiteventservice](../m27-video-domain-events/f330-m27-a13-testes-integrados-para-o-rabbiteventservice.md) · [Introdução ao módulo](../m28-listener-do-encoder-de-video/f330-m28-a01-introducao-ao-modulo.md) →

## Transcrição revisada pela plataforma

code/fullcycle/fc3/microsservico-catalogo-de-videos-com-java-new/

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E agora, para finalizar aqui o nosso módulo, basicamente de Domain Events de vídeo, a gente precisa fazer a última perninha que é registrar os eventos depois de alguma alteração no nosso domaim. Então, bora lá. Vamos abrir aqui a parte de vídeo.java e a gente vai, na verdade vamos fazer o seguinte. CREATE VIDEO USECASE Vamos desde o básico para ver se a ordem está certa. Quando vier o use case de criar, a gente faz algumas coisinhas aqui, adiciona algumas validações aí a gente instancia o vídeo e valida.

**[00:48]** Aí depois chama o CREATE. No CREATE, a gente armazena o áudio, armazena aqui o vídeo e armazena o trailer e aí depois a gente cai nos métodos de setVideo e setTrailer. Esses setVideo e setTrailer, eles são importantes porque é através desses caras que a gente vai registrar os eventos. Depois de setar, a gente registra esses eventos. O que a gente precisaria fazer aqui? vídeo, diferente de nulo e vídeo. Vamos colocar aqui isso.

**[01:36]** PENDING ENCODE A gente vai fazer alguma coisa que é basicamente VIDEO MEDIA CREATED GET IG.GET VALUE VIDEO.RAW LOCATION Esse cara não existe, a gente vai criar aqui agora no áudio de vídeo-mídia e é basicamente MEDIA STATUS.PENDING igual a DIS.STATUS Beleza? E a mesma coisa aqui pra cima basicamente, só que aqui a gente vai usar o trailer. Como é uma loja que se repete, a gente pode extrair pra um método o que a gente está extraindo pra método aqui?

**[02:46]** Então vamos fazer na mão aqui o método. Vou tentar fazer extrair isso aqui pro método. Ele está com algum problema aqui, vamos ver se a gente consegue. REFACTOR EXTRACT METHOD AUDIO VIDEO MEDIA UPDATED REPLACE. Ou seja, ele já identificou que é a mesma lógica no SET VIDEO e no SET TRAILER e ele já sugeriu aqui pra gente usar nesses dois caras. Então vamos só mudar os nomes aqui, vamos usar MEDIA e aqui MEDIA PERFEITO. Fazendo uma análise aqui agora o SET pode ficar um pouco confuso confundir com um simples SETTER mesmo. Então vamos mudar o nome aqui desse cara, SHIFT F6 para UPDATE VIDEO MEDIA mudar aqui para UPDATE TRAILER MEDIA. E aí vamos fazer para os demais também para não ficar diferente. Então UPDATE THUMBNAIL HALF MEDIA

**[04:26]** UPDATE THUMBNAIL MEDIA E UPDATE BANNER MEDIA PERFEITO. Agora todos eles ficam com nomes de UPDATES mesmo e não simples SET para não confundir com os SETTERS padrão mesmo. Ok, ok, ok. E a gente pode colocar esse cara aqui que é um método privado lá em baixo. Beleza, então agora sim quando ele vem aqui ele vai cair nos UPDATES da vida, então UPDATE VIDEO vai cair aqui nesse cara e aí ele simplesmente vai registrar esse novo evento. Se a gente for lá no DEFAULT UPDATE VIDEO VIDEO USE CASE ele também cai no UPDATE aqui e vai modificar os RESTORES se for diferente de NULL e vai cair aqui nesses caras que também vai cair aqui bonito e bem feito.

**[05:42]** Legal, agora vamos lá no VIDEO TEST vamos ver se a gente tem um aqui. SET TRAILER GIVEN SIZE VIDEO INCL. SET TRAILER SHOULD RETURN UPDATED então aqui é importante, UPDATE TRAILER MEDIA e a gente tem que verificar aqui assert true melhor nem precisa de um assert true a gente pode colocar direto aqui o assert equals GET DOMAIN EVENT .size e aí a gente pode colocar aqui GET EXPECTED DOMAIN EVENT 1 e a gente, na verdade, vamos colocar aqui VIDEO MEDIA CREATED que ele recebe o ID a gente precisa fazer aqui colocar aqui no ultimo canto que é basicamente a video.getid.getvalue .rawlocation EXPECTED DOMAIN EVENT e aí a gente basicamente EXPECTED equals 1.size e aí a gente vai pegar esse carinha aqui

**[07:26]** EXPECTED EVENT.size igual a 1 só pra deixar de preguiça né basicamente é isso aqui, eles deveriam ser iguais e aí a gente vai fazer a mesma coisa ali pro de cima que provavelmente é o do set video então aqui vamos trazer pra cá e perfeito e aqui é UPDATE VIDEO MEDIA UPDATE TRAILER MEDIA UPDATE BANNER MEDIA UPDATE THUMBNAIL MEDIA UPDATE THUMBNAIL OF MEDIA perfeito vamos rodar todos os testes aqui a gente vê que tá tudo funcionando e é dessa forma que a gente ao alterar o nosso domem, opa dois quebraram aqui vamos ver aqui que ele tá ah tá, é porque o OCCURREDION que quebrou, mas a gente pode basicamente fazer o seguinte ó vamos colocar esse cara aqui para uma variável

**[09:06]** actual event e a gente faz um cast forçado aqui, VIDEO MEDIA CREATED FINAL VAR e a gente usa esse cara pra comparar então a gente vai usar ele actual event ponto RESEARCH ID que é EXTRAL AVIDEO.GET ID.GET VALUE A VIDEO MEDIA.RAW LOCATION e aí dessa forma a gente nem precisa mais desse carinha aqui e aí esse cara até pode ir lá pra cima agora perfeito, melhor ainda mais bonito vídeo mídia esse cara sai fora vai dar umas vulgaras não sei o que acontece, mas beleza vamos olhar de novo os testes e agora a gente tá fazendo a comparação correta opa, não tá correta não, peraí que eu esqueci de uma daqui FILE PATH, e vamos até adicionar mais uma, que faltou

**[10:46]** ASSERT NOT NULL ACTUAL VIDEO OCCURREDION vamos até trazer aqui pra baixo e aqui é o FILE PATH, agora sim executar todos os testes e pronto passamos a despachar os eventos ao alterar ou criar uma mídia, agora sim agora sim galera, e já fazendo os asserts aqui desse nosso carinha, e tem até o UPDATE MÍDIA USE CASE, vamos ver aqui ele cai no UPDATE VIDEO ele cai no UPDATE AQUI END PROCESSING COMPLETED, esses caras também caem lá, só que aí vai estar com outro status então é isso, espero que vocês tenham gostado finalizamos aqui essa parte, agora sim finalizamos essa parte dos eventos de vídeo, espero que vocês tenham gostado vejo vocês na próxima aula

---

← [Testes integrados para o rabbiteventservice](../m27-video-domain-events/f330-m27-a13-testes-integrados-para-o-rabbiteventservice.md) · [Introdução ao módulo](../m28-listener-do-encoder-de-video/f330-m28-a01-introducao-ao-modulo.md) →
