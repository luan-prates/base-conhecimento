---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 18
titulo: "Teste e2e e upload do trailer do video"
duracao: "03:11"
status: transcrita
conteudo_id: 9210
video_id: "8276eb2c-7e96-4442-8906-35ae71da0892"
temas: []
---

# Teste e2e e upload do trailer do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Teste e2e upload de arquivos no laravel](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a17-teste-e2e-upload-de-arquivos-no-laravel.md) · [Teste e2e e upload das imagens do video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a19-teste-e2e-e-upload-das-imagens-do-video.md) →

## Transcrição

**[00:00]** Agora que a gente já fez o nosso upload da mídia do vídeo que é o próprio vídeo do vídeo agora a gente vai fazer o upload do trailer do vídeo o processo é o mesmo o único ponto que eu quero deixar claro aqui que vai ficar bem verboso o nosso código por enquanto mas eu estou fazendo assim simplesmente para efeito didático obviamente depois a gente vai refatorar tudo isso simplesmente relaxa que vai melhorar as coisas aqui então vamos lá vamos fazer aqui o nosso teste primeiramente então eu vou pegar esse mesmo vídeo eu vou fazer um novo vídeo fake só para mandar para o trailer posso aproveitar o mesmo então agora vamos mandar aqui o nosso trailer lembra que eu estou no nosso teste então vídeo API teste então vou pegar aqui o nosso trailer o mesmo cara aqui de trailer file ou simplesmente trailer no que você quiser quiser obstruir esse file aqui pode vou obstruir como eu mudei que o file do vídeo eu venho do nosso vídeo controller e tem que criar aqui deixar apenas vídeo o vídeo do vídeo ai no trailer aqui eu vou chamar ele de mídia e chamar mídia vídeo file manda esse cara aqui e pronto agora eu estou passando o trailer também o que a gente tem que fazer agora eu venho aqui ó vou criar esse novo vídeo que está ficando bem verboso mas relaxa que a gente vai refatorar isso eu vou chamar essa variável de file mesmo não tem problema aqui eu vou pegar o nosso trailer eu vou chamar essa variável aqui de trailer file vou pegar as informações que a gente precisa a gente

**[01:40]** já viu que funciona esse código aqui e aqui agora o nosso título de entrada eu mando o nosso trailer também então pega o nosso trailer file e manda para o trailer file ou o valor de no beleza ok depois a gente pode fazer um teste onde eu mantenho o cadastro mais simples para testar quando tem mídia ou quando não tem mídia embora a gente já viu que funcionou mas é importante ter um teste só para isso ou trabalhar com o provider aqui para a gente simular vários cenários conforme a gente já viu e outros testes que a gente já fez aqui toquei obviamente o nosso resource retorna aqui o trailer a gente chama de trailer path já que o trailer retorna apenas o path então a gente diz trailer file e aqui agora o nosso teste para finalizar eu vou verificar se existe ou se existe um arquivo que é o nosso trailer ou seja o path do trailer retorna realmente existe esse arquivo vou dar um ctrl b aqui para não ficar de olho aqui nessa parte para verificar somente para verificar o upload de arquivos o arquivo do teste anterior e depois a gente vai diretar tudo isso ctrl alt r e voilá fez o upload do arquivo então veja agora aqui ó dentro desse diretório vai ter dois arquivos um para o vídeo e outro para o trailer então funcionou perfeitamente o nosso upload de vídeos funcionou com sucesso

---

← [Teste e2e upload de arquivos no laravel](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a17-teste-e2e-upload-de-arquivos-no-laravel.md) · [Teste e2e e upload das imagens do video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a19-teste-e2e-e-upload-das-imagens-do-video.md) →
