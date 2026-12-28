---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Entidade"
aula: 7
titulo: "Terminando outros objetos de valores para as imagens do vídeo"
duracao: "07:04"
status: transcrita
conteudo_id: 11968
video_id: "10307b0d-1d1e-4f79-bb5f-5a3364e5556a"
temas: []
---

# Terminando outros objetos de valores para as imagens do vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Entidade](f344-m19-video-entidade.md)

← [Criando objeto de valor para banner do video](../m19-video-entidade/f344-m19-a06-criando-objeto-de-valor-para-banner-do-video.md) · [Criando objeto de valor para abstrair arquivos audio visuais](../m19-video-entidade/f344-m19-a08-criando-objeto-de-valor-para-abstrair-arquivos.md) →

## Transcrição

**[00:00]** Salve, data, beleza? Continua a nossa saga aqui no nosso Codestrips, nosso admin do catálogo. Agora, vamos terminar a implementação de todas as outras duas imagens fora ali o banner. Tem os dois thumbnails. E aí, a gente fecha essa parte boar aqui para o VSCode. No banner, eu fiz uma mudança em relação ao último, eu tinha me esquecido que, na verdade, o Video ID aqui é melhor que a gente trabalhe com o objeto de valor sempre. Sempre. Então, eu mudei aqui de string para o Video ID. E aqui, apesar de acho que a gente fez um... Se eu fizer um toString, a gente acaba convertendo. Também, ele vai funcionar, porque eu, inclusive, já implementei um teste, mas se a gente quiser também fazer um .id, ok.

**[00:54]** Aí, eu vou ter, então, o thumbnail. Inclusive, esse data aqui não tem. Aí, o Video ID está aqui. E aqui está o .id também, a gente tinha colocado nesse cara. Então, é a mesma implementação, mas a diferença vai ter o max-size e o minetypes. E claro que as imagens podem ter as suas devidas diferenças. Vamos só verificar aqui também esse carinha. Aí, eu esqueci de importar o MediaFile e os dois erros aqui também. Esse data não tem. Beleza. Tem que alinhar aqui. Eu fiz um teste do banner, que para os outros seria a mesma coisa.

**[01:42]** Na hora da gente trabalhar com o arquivo, eu posso usar o buffer, tá? Depois, a gente vai trabalhar com o upload de memória. O buffer já é o tipo que o Node usa para poder lidar com arquivos. Então, na hora de pegar o tamanho de um arquivo, fazendo uma simulação melhor, posso usar o buffer Alloc1024, que aí eu pego o length aqui, que na verdade esse buffer é um int8array. Eu vou ter os bytes ali dentro desse buffer. Então, eu passo aqui o length, o nome original, qual é a imagem.

**[02:30]** Aqui, a gente quer ver se ele vai validar tudo certinho. Então, aqui eu recebo um header. Eu tenho o banner, que eu vejo se é uma instância do próprio banner. Se tem ali um nome que termina com png, porque a gente vai ter um nome aleatório, o importante é a extensão, o toolmat. A gente utiliza um regex ali, uma expressão regular. E a localização vai ser video.id do vídeo. No caso aqui, caso que a gente consiga converter para string. Então, eu posso passar dessa forma, como eu falei alguns minutos atrás, tanto faz. Se eu passar assim também, ele vai continuar ali como verdinho. Então, esse aqui é um teste primordial. Aí vem os testes dos erros. Ah, eu quero ver se ele vai lançar um erro quando o arquivo é maior do que o esperado.

**[03:23]** Então, eu tenho o banner.size e max.size mais um, crio um arquivo que vai ter o tamanho mais um de bytes, passo o length ali. E aí, claro, o banner vai ser nu e o erro vai ser o que a gente já tem ali. E no Mimetype é a mesma história. Passo o Mimetype que não está contemplado ali, que não é uma imagem, ele vai ter que lançar o erro e o banner vai ser nu. Enfim, a gente poderia até criar outros testes mais apurados. Também eu fiz um teste que é importante que a gente veja que o MediaFileValidator está ok. Então, estou criando aqui em cima uma instância para servir para os outros testes. É bem simples também, com o tamanho máximo de um mega e os Mimetypes permitidos.

**[04:13]** Aí eu quero ver se o arquivo tem um tamanho maior do que o esperado. Aqui é o Chuchow que ele vai lançar a exceção por causa do Mimetype é a mesma história. Passo ali um Mimetype que não está dentro da faixa de valores e vejo se ele está gerando um nome válido, um nome aleatório. Quando eu passar os dados válidos aqui, nós vamos ter um png, por causa da extensão do arquivo, mais um x256 que acaba gerando 64 caracteres. Então, 64 caracteres mais o ponto que é a extensão vai dar 68.

**[05:00]** O Copilot já entendeu aqui a ideia. Por isso que eu coloquei para poder ver se o tamanho do nome é 68, mas o nome em si, sem a extensão, é 64. Dentro do agregado, nós temos aqui agora as outras duas imagens que não são obrigatórias no construtor. Como eu já expliquei, a gente pode criar um vídeo sem os arquivos, não tem problema. No Create Command também elas não são obrigatórias. Então, aqui a gente vai colocar o Thumbnail e o ThumbnailRef. Se eles não forem passados, vai ser NULL. E aí, lá no 2JSON que eu tinha esquecido de mexer, como todos os objetos de valores têm o 2JSON, então estou usando eles aqui para poder fazer essa conversão para o formato puro.

**[05:54]** Mas a gente pode não ter qualquer uma das três, então vai ser NULL utilizando aqui uma operação alternária. Pronto, então a gente fechou os dados necessários para imagens. A gente viu aqui como fica legal agora essa implementação, que os nossos objetos de valores ficam bem simples. Inclusive, tem esse deira que eu tinha feito um teste aqui. Deixa eu tirar ele. Ver se não tem deira mais aqui, que são só esses quatro cantos. Então, os nossos objetos de valores ficaram simples e reaproveitáveis e se a gente quiser ainda melhorar essa lógica, como eu já falei lá na última aula, a gente poderia refinar ainda mais e nada é definitivo.

**[06:42]** A gente pode ir melhorando conforme o atendimento do nosso domínio ficar melhor, para ficarmos mais experts e também para que o nosso código fique cada vez melhor para ser refatorado. No momento aqui está excelente, pessoal. Agora vamos para os vídeos. É isso aí e até a próxima.

---

← [Criando objeto de valor para banner do video](../m19-video-entidade/f344-m19-a06-criando-objeto-de-valor-para-banner-do-video.md) · [Criando objeto de valor para abstrair arquivos audio visuais](../m19-video-entidade/f344-m19-a08-criando-objeto-de-valor-para-abstrair-arquivos.md) →
