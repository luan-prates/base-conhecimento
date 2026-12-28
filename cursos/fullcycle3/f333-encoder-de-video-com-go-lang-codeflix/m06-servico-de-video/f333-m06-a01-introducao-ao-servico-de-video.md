---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Serviço de vídeo"
aula: 1
titulo: "Introdução ao serviço de vídeo"
duracao: "03:51"
status: transcrita
conteudo_id: 6211
video_id: "39a127ac-f177-4236-88a0-b0d36677a7aa"
temas: []
---

# Introdução ao serviço de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Serviço de vídeo](f333-m06-servico-de-video.md)

← [Criando e testando jobepository](../m05-banco-de-dados-e-repositories/f333-m05-a06-criando-e-testando-jobepository.md) · [Criando service account](../m06-servico-de-video/f333-m06-a02-criando-service-account.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai iniciar uma nova etapa aqui no nosso projeto. E essa etapa é uma das principais que a gente vai ter que trabalhar, que é o processo em si de transformação de um vídeo, tá? Somente pra você se ligar, o que acontece é o seguinte, todas as vezes que a gente gera um vídeo, a gente tem um vídeo ali, sei lá, em MP4, e a gente quer colocar esse vídeo na web para ser tocada, raramente você vai ver ali, num player, você colocando um vídeo MP4. Por quê? Porque você vai ter que baixar o browser, vai ter que baixar o arquivo inteiro, vai ser muito difícil desse processo funcionar. Então existem diversos formatos para que você consiga se adequar melhor ao processo de tocar vídeos na web.

**[00:47]** Alguns formatos são, por exemplo, o HLS, que foi feito pela Apple, e o MPEG-DASH, que é um dos mais utilizados aí também. Hoje a gente vai aprender basicamente a fazer esse processo com o MPEg-dash, legal? Então é muito importante você entender o que a gente vai precisar e qual é o fluxo que a gente vai conseguir trabalhar para fazer todos esses passos. Somente para você entender, a ideia do nosso microserviço é que, a partir de um bucket, a partir de um arquivo mp4 que está num bucket, legal? O nosso sistema vai baixar esse arquivo, fazer o processo de conversão e subir esse arquivo bem picadinho no processo de upload. Então esse é o nosso principal desafio.

**[01:35]** E por isso que na nossa imagem Docker, a gente já vai ter todas as nossas ferramentas básicas necessárias para fazer esse tipo de conversão, como, por exemplo, a ferramenta Bento 4, que ele faz esse processo. Somente para você entender, pessoal, esse processo que a gente está encodando, a gente está transpilando esse vídeo, normalmente ele é chamado de packaging. Ou seja, você tem um vídeo, você transforma esse vídeo pronto, empacotado, para que ele possa ser reproduzido. Muitas vezes, por exemplo, se você quiser adicionar alguma proteção, trabalhando com DRM nesses vídeos, por exemplo, você também vai fazer um processo muito parecido com o que a gente está fazendo, mas apenas adicionando ali as chaves de DRM e etc.

**[02:23]** Então, esse processo, ele é chamado de Packaging. Então, o nosso primeiro desafio aqui vai ser baixar, vai ser converter e depois subir. Legal? Pra parte de subida, a gente tem alguns pontos um pouco mais complexos, porque uma vez que a gente converte o vídeo, esse vídeo, ele é picadinho. A gente tem um monte de pedacinho dele. Então, a gente não vai querer subir um arquivo um por um. A gente tem muitos desafios para a gente conseguir ajustar esses detalhes, mas relaxa, vamos aproveitar essa vibe e vamos trabalhar. Um dos pontos principais que a gente vai precisar de cara para conseguir fazer esse processo e para fazer o download desse arquivo, para conseguir fazer esse processo e para fazer o download desse arquivo, obviamente esse arquivo vai estar num bucket lá privado do GCP, do Google Cloud Platform, a gente vai precisar de credenciais. A gente vai precisar pegar e criar uma service account, uma conta de serviço no GCP com permissão de acesso ao Cloud Storage para que a gente consiga fazer todo esse processo.

**[03:23]** Beleza? Então, no próximo vídeo, eu vou criar essa service account, eu vou salvar ali no meu projeto pra que a gente consiga trabalhar e pra que a gente possa ter as credenciais que definitivamente, sem elas a gente não consegue acessar. Maravilha? Então vamos lá pro nosso vídeo pra gente criar a nossa Service Account.

---

← [Criando e testando jobepository](../m05-banco-de-dados-e-repositories/f333-m05-a06-criando-e-testando-jobepository.md) · [Criando service account](../m06-servico-de-video/f333-m06-a02-criando-service-account.md) →
