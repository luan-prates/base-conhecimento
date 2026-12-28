---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Casos de Uso"
aula: 8
titulo: "Criando serviço para administrar upload no Google Cloud Storage"
duracao: "11:37"
status: transcrita
conteudo_id: 12147
video_id: "334b2c16-548b-4127-88db-f7732ab7a9b3"
temas: []
---

# Criando serviço para administrar upload no Google Cloud Storage

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Casos de Uso](f344-m22-video-casos-de-uso.md)

← [Criando conta de serviço no Google Cloud Storage](../m22-video-casos-de-uso/f344-m22-a07-criando-conta-de-servico-no-google-cloud-storage.md) · [Teste de unidade do serviço do Google Cloud Storage](../m22-video-casos-de-uso/f344-m22-a09-teste-de-unidade-do-servico-do-google-cloud.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continua a nossa saga aqui no nosso Codefix. Seja bem-vindo ao catálogo. Agora que a gente já criou o bucket lá no Google Cloud Storage, nós vamos, nessa aula, criar o serviço que vai permitir que implemente aquele contrato do iStorage para que a gente possa tanto armazenar os objetos, armazenar as imagens e arquivos lá no Google Cloud e também fazer a captura deles. Então, já bora aqui para o nosso código? Eu já fiz uma configuração aqui antes da aula para vocês não ficarem vendo eu fazer o inline, como eu falei na última aula, daquele JSON lá das credenciais, do service account. Então, principalmente aqui no teste, no env test, que pega ali a parte de integração, eu acabei criando uma variável Google Cloud Credentials e eu passei tudo inline.

**[00:52]** Cuidado, coloque tudo inline bonitinho e a variável de ambiente vai facilitar aqui porque no teste example ela vai ficar vazia, nos outros env examples também. Eu não vou colocar as minhas credenciais aqui. É bom que a gente tenha o nome do bucket, porque o nome do bucket não fica nas credenciais. Isso aqui é necessário para saber onde que a gente vai armazenar os nossos objetos. Então, essas são as variáveis que a gente coloca ao longo dos envs, beleza. Agora, o próximo passo é que a gente instale aqui a lib. Tem uma lib node que a gente consegue fazer essa integração do próprio Google Cloud. Então, vou instalar arroba googlecloud-storage.

**[01:43]** Tem uma infinidade de coisas que eu posso utilizar. Até um detalhe que eu não comentei na última aula, nós já vamos falando aqui. Tanto essas imagens... Até as imagens, na verdade, não tem um pré-processamento, mas os vídeos vão ter. As imagens nós poderíamos deixar como públicas, e os mp4s não, porque vai ser público, vai ser o outro formato lá, que vai ser o mpeg-dash, que é explicado no microserviço de encoder gravado com o Golang aqui no curso. Então, está criado aqui. Vamos... Em shared, nós já temos a pasta storage, então, nós vamos ter aqui o googlecloud.storage.ts.

**[02:39]** Fica fácil agora fazer a implementação, porque nós já temos o contrato. Então, eu sei que isso tem que implementar o istorage, e vai ser exigido que nós tenhamos o store e o get. Mas antes disso aqui, eu preciso de alguma coisa da lib que a gente acabou de instalar. Para trabalhar com a injeção de dependência, não vou fazer configuração nenhuma aqui, nós vamos receber aqui o storage-sdk, que vai ser o objeto do tipo googlecloud.storage.sdk. Acho que ele não vai conseguir me dar isso aqui, é porque, na verdade, chama storage.

**[03:35]** Vou importar ele, e vou chamar ele de googlecloud.storage.sdk, para ficar um nome melhor que storage, porque o nome é muito neutro, confuso. Colocar esses nomes é muito importante. Então, aqui eu já recebo esse objeto, não interessa para mim como ele é criado, e eu quero o bucket que vai ser armazenado, e a gente sabe que vai ter uma variável de ambiente associada a ele. Bucket, na verdade, aqui. Bucket name. Beleza. Então, na hora que eu vou fazer o storage, é mais simples do que parece. Na hora que eu vou fazer o store, é mais simples do que parece. Olha só, eu vou fazer um store.sdk, eu coloco o bucket, passo qual é o nome do bucket, então, ele me dá uma instância do bucket aqui.

**[04:28]** Aí, eu vou criar o arquivo que vai ser armazenado, então, eu chamo bucket.file, passando o object ID, que vai ser exatamente onde o arquivo vai ser armazenado. Então, armazenei. Agora, eu uso o file.save, passando quais são os dados que eu quero que sejam armazenados, e no segundo parâmetro, eu consigo passar, por exemplo, metadados. Um deles é aquele MIME type. Aqui no content type, eu passo o MIME type do arquivo. Coloquei ponto e vírgula aqui. E está faltando... O que eu errei? Aqui, eu tenho que fechar, na verdade.

**[05:14]** Ponto e vírgula. Agora, sim, está certo. E aqui, eu posso retornar... Na verdade, ele retorna o quê aqui? Retorna um promise void, então, está dentro do que a gente espera que é excelente. Nós podemos passar várias opções aqui, eu consigo falar se ele é privado, se ele é público. Então, até poderia colocar outras opções no meu... Storage, conforme eu preciso. Mas isso aqui já é bom para a gente poder entender o funcionamento. No caso das imagens, eu poderia acrescentar aqui um... Um public true ou false, e aí ele iria armazenar, e essa informação ficaria...

**[06:03]** No use case, eu tenho o payload das mídias aqui. Então, eu poderia passar... Ah, as imagens são públicas, né? Então, eu poderia passar um public aqui. Mas isso aí seria um detalhe a mais. Na hora que eu quero pegar, capturar um objeto também, é simples, olha só. Eu uso um this storage.bucket. Passando o bucket, tudo começa pelo bucket. Que é onde eu vou pegar o arquivo, né? E eu posso passar aqui file, passando o ID. Eu não estou querendo pegar o ID específico, então eu pego aqui o meu arquivo. Beleza. Isso aqui não vai pegar ainda o arquivo em si, né?

**[06:49]** Ele só vai pegar a instância de um arquivo. Então, a gente vai conseguir pegar o arquivo fazendo um download. Aí o download vai ser uma promessa em que eu consigo pegar aqui várias informações desse arquivo. Eu consigo pegar os dados. Na verdade, o download só pega o buffer, né? Está vendo? Volta o buffer que a gente precisa. Mas aqui eu preciso retornar uma imtype também, né? Que é outra informação importante. A gente sabe que é no metadata, né? Então, eu tenho o acesso ao metadata fazendo um getMetadata. Que vai acabar sendo também uma promessa. E eu posso executar os dois em paralelo.

**[07:35]** Então, eu vou fazer assim, ó. const. Eu quero pegar o metadata e o conteúdo. Então, eu faço um const all. Passando o file. getMetadata, que é o primeiro que eu coloquei. E o file download. Que vai nos dar acesso aos dados, né? Por isso que eu coloquei aqui content. Poderia colocar data também. Então, retorno aqui, olha só. Retorno os dados. Aí eu pego o content zero. Vocês viram que o download vai acabar retornando um buffer em um array.

**[08:24]** Então, tem que pegar a posição zero para poder pegar essa informação. Aí tem uma imtype. Imtype vai ser o mera também na posição zero, uma imtype. E o name, a gente não precisa porque o name é o próprio id ali. O que ele está cheando comigo? Que eu esqueci de colocar um async aqui. Aqui ele já está trabalhando com a promessa. O id, que é só fazer uma formatação. Não tem mais nenhum errinho. Está tudo legal. E aqui no content type, como eu falei que o imtype não é obrigatório.

**[09:09]** Ele vem stringando a finite. Então, está bonitinho ajustado o serviço. Muito mais fácil do que parece. Porque a gente já tem uma lib que abstrai todo o trabalho. Eu conseguiria fazer essas chamadas utilizando o HTTP. É o HTTP que está acontecendo a comunicação aqui por trás. Mas ficar montando um client HTTP, conectando ali com um service, account, seria muito ruim. Com isso aqui já configurado, vamos terminar de fazer uma parte. Eu acho que se a gente fizer acessar aquele config. Porque é bom que a gente já pega a variável de ambiente aqui do Google Cloud.

**[09:56]** Vamos colocar aqui que eu tenho DB. Eu quero pegar Google Cloud. Eu poderia colocar separado. Eu vou pegar separado. Eu vou pegar o bucket name. Então, a gente faz um config read env. Retorna que o valor da variável está errado. Porque a gente está colocando dessa forma aqui. Agora, eu tenho o Google Credentials. Aí eu faço o read env.

**[10:43]** Eu tenho que tomar o devido cuidado aqui porque o valor que eu vou retornar vai ser um JSONParse. Passando a minha variável que eu vou até colar o nome dela. Está vendo que está errado? Porque as credenciais é de forma geral. A gente poderia usar para outras coisas. Então, estou pegando essa variável que vai ser lida aqui em line. E ela vai gerar um objeto que vai ser usada para poder montar esse carinha aqui, que o nosso serviço já recebe. Então, não se preocupe em como que vai ser montado. Ele não conhece o config, mas o config vai nos ajudar aqui com os nossos testes. Tá, show de bola. Então, vamos na próxima aula executar aqui os testes nisso. E aí, tendo esse serviço pronto, nós já conseguimos fazer os nossos uploads, pessoal.

**[11:33]** Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Criando conta de serviço no Google Cloud Storage](../m22-video-casos-de-uso/f344-m22-a07-criando-conta-de-servico-no-google-cloud-storage.md) · [Teste de unidade do serviço do Google Cloud Storage](../m22-video-casos-de-uso/f344-m22-a09-teste-de-unidade-do-servico-do-google-cloud.md) →
