---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Medias do vídeo"
aula: 8
titulo: "Validar que realmente está atualizando a media do video"
duracao: "05:13"
status: transcrita
conteudo_id: 8914
video_id: "ac6d1771-f0c6-4f5a-888f-3d92197fc2d6"
temas: []
---

# Validar que realmente está atualizando a media do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Medias do vídeo](f338-m29-medias-do-video.md)

← [Atualizar a Media do Video quando existir](../m29-medias-do-video/f338-m29-a07-atualizar-a-media-do-video-quando-existir.md) · [Validar o retorno do repositório de video](../m29-medias-do-video/f338-m29-a09-validar-o-retorno-do-repositorio-de-video.md) →

## Transcrição

**[00:00]** E o que a gente vai fazer agora? Nós vamos agora fazer um teste de update, mas dessa vez aqui, quando eu chamar o nosso update mídia, eu vou realmente alterar a mídia do vídeo, para verificar se realmente está fazendo o update correto. Então, é exatamente isso que eu vou fazer. Então, eu vou remover esse cara daqui, agora eu vou fazer um teste mais real. Esse teste aqui está ok, exatamente como tem que ser, testando inclusive a quantidade, etc. Embora eu poderia testar essa quantidade depois, no final, quando eu chamar o update outra vez. Beleza, então o que a gente vai fazer agora? Eu vou pegar a nossa entidade, vou criar um novo objeto de valor para ela. Então, como a gente faz isso? Eu chamo um método lá chamado set, no caso, a gente trabalha com trailer. Então, trailer, aqui eu vou passar um novo objeto de valor, o nosso velho object aqui.

**[00:48]** Faço o file path, vou passar aqui um test2mp4, agora eu vou passar um mídia status diferente, passo ele para, por exemplo, completado. Complete. Isso mesmo, deixa eu ver quais são os mídia status. Complete, perfeito. E eu vou passar também um encoded path. Nesse caso aqui eu vou passar um encoded path chamado, por exemplo, test2xpto, que já é o vídeo depois de encodado, pelo microencoder. Então, beleza, eu já estou simulando aqui um procedimento real, que realmente vai acontecer depois. A quantidade continua a ser 1, mesmo chamando o update de novo, isso que a gente já sabe já está ok, mas é legal, testa a garantia de novo.

**[01:34]** Beleza. E agora eu vou fazer essa mesma verificação aqui, para verificar se realmente mudou os dados no banco. Agora o que eu vou fazer? Verificar se existem mídias vídeos, um mídia cujo ID é do vídeo ali, estou filtrando pelo vídeo ID, perfeito. O file path agora tem que ser test2, porque a gente alterou. Isso lá no banco. O status agora tem que ser processado. E o encoded path, tem que ser esse cara também. Vou filtrar por todas as colunas, então encoded path. Tem que ser test2xpto, perfeito. Vamos fazer esse teste de novo. Olha, não passou, vamos ver por que. Importante a gente ler por que. Test2, vamos ver.

**[02:24]** Veja que os dados estão diferentes, então teoricamente não fez o update. Mídia status 0, encoded path. Veja que o vídeo está ok, o file path aqui não mudou. Test2, o encoded path está vazio. Na realidade eu estou invertendo a ordem de comparação. O encoded path mudou, o mídia status não mudou. O mídia status não mudou, deixa eu ver por que. Vou ver que vai pôr o histórico. Deixa eu tirar esse nosso mídia status aqui só para ver.

**[03:13]** Eu não vou alterar o mídia status, deixei ele exatamente. Deixa eu ver onde eu errei. Eu errei no teste, o teste está ok. Deixa eu ver se eu realmente estou fazendo um update para o nosso mídia status. Porque se não me engano aqui, o que está diferente mesmo, o encoded path ele colocou, está ok. O mídia status não. Deixa eu ver o vídeo ID. O vídeo ID provavelmente está errado. Esse cara aqui está errado. Aqui para ficar mais fácil para a gente achar esse erro, o que eu vou fazer? Eu vou deixar apenas isso para ver se passa.

**[03:59]** Provavelmente vai passar, espero que sim. Colocar C. Modo teste novo. Passou. Agora vamos um por um. Deixa o file path para ver se mudou. De novo. Já deu problema. Deixa eu aumentar isso aqui. Deixa eu ver o mídia. Também já deu problema. E vamos ver o encoded path. Também já deu problema. Então em todos os casos aqui ele deu problema. Deixa eu ver então. Ah, óbvio. Faltou chamar o nosso update. Eu não atualizei a mídia.

**[04:44]** Aí não tem como ele atualizar a mídia sem eu mandar atualizar a mídia. Então eu seto a nova mídia no vídeo. O novo objeto de valor. Eu atualizo através do repositório. Que é o evento que a gente está validando aqui agora. Verifico se existe a quantidade OK. Embora a gente fez a valorização mais importante. Manter ela aqui. E agora eu verifico se realmente alterou. Deixa eu comentar aqui que eu acho que agora passa. Porque o nosso código estava OK. E está perfeito. Foi simplesmente um vacilo.

---

← [Atualizar a Media do Video quando existir](../m29-medias-do-video/f338-m29-a07-atualizar-a-media-do-video-quando-existir.md) · [Validar o retorno do repositório de video](../m29-medias-do-video/f338-m29-a09-validar-o-retorno-do-repositorio-de-video.md) →
