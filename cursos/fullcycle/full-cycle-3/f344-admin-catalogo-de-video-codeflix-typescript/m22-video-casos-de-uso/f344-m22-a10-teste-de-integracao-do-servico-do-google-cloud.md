---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Casos de Uso"
aula: 10
titulo: "Teste de integração do serviço do Google Cloud Storage"
duracao: "04:33"
status: transcrita
conteudo_id: 12149
video_id: "84f5f7e5-ffb7-46eb-b177-d0e854788e72"
temas: []
---

# Teste de integração do serviço do Google Cloud Storage

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Casos de Uso](f344-m22-video-casos-de-uso.md)

← [Teste de unidade do serviço do Google Cloud Storage](../m22-video-casos-de-uso/f344-m22-a09-teste-de-unidade-do-servico-do-google-cloud.md) · [Criando caso de uso do uploads dos arquivos audiovisuais](../m22-video-casos-de-uso/f344-m22-a11-criando-caso-de-uso-do-uploads-dos-arquivos.md) →

## Transcrição

**[00:00]** Salve, nerds. Beleza? Continuando a nossa saga aqui no nosso Code Fix, assistindo o catálogo, uma vez que a gente já fez o teste de unidade, mas com a fontinha de integração que, no começo, nós fizemos ali o payload lá para o Google Cloud, agora vamos fazer o teste de integração de fato para poder garantir que o comportamento está ok, se a gente está conseguindo fazer o payload para valer realmente lá no Google Cloud Storage. Então, bora para a implementação do teste? O nosso teste é muito simples. Uma vez que nós já criamos o serviço e temos o teste de unidade, nós criamos a instância aqui do Storage, que, inclusive, eu vou até fazer uma mudança para poder colocar aqui com eles, para ficar mais legível.

**[00:46]** Vamos colocar aqui esse cara como o SDK. Então, a gente cria o SDK, passa para o nosso serviço com o bucket vindo lá do config. O SDK foi criado também com o Google Credentials do config. Eu tenho o teste aqui para poder fazer um store, nem separei para o get, porque eu estou usando o get para poder capturar o arquivo. Então, eu gero qualquer tipo de dado com buffer, não me interessa, vai ser sempre buffer, passo para ele, gero ali o mesmo arquivo e passo o MIME pipe. Também isso aqui vai ser muito levinho de ser armazenado lá, depois eu faço a captura. Então, eu verifico...

**[01:31]** Como a gente está passando aqui esse dado, ele fica dentro do arquivo. Esse data vai ficar original como conteúdo do arquivo. Então, para eu poder fazer a avaliação agora mesmo, se eu estou recuperando e ele foi armazenado corretamente, nós pegamos o file aqui que vai ter o buffer e o MIME pipe. Então, do buffer, se eu converter ele para string, eu quero ver se tem o data. Então, se eu passar xpto, eu verifico o xpto aqui e acabei verificando o MIME pipe. E aqui tem uma filada. A primeira filada que a gente tem aqui, toda a malha de testes que já foram executadas nesse curso, é exatamente o tempo de execução do teste. O get, por padrão, tem um timeout de 5 segundos.

**[02:18]** Isso significa que se o teste demorar mais, ele até tem a tolerância, se o teste demorar mais de 5 segundos, ele vai considerar que o teste executou com falha. E isso aqui é um problema, porque não tem como a gente garantir o quanto tempo isso vai ser executado, depende da sua internet, e mais um monte de outros fatores. Quando isso aqui estiver rodando também num CI, pode demorar. A gente não sabe. Rede é totalmente incerto. Então, aqui eu dobrei o tempo, fixei, a gente passa como segundo parâmetro, aqui ele tem um tempo de lambuja. Aqui, na hora que eu estou executando, com a minha internet, está demorando em torno de 2 segundos, que é o tempinho ali de armazenar, e também eu estou fazendo duas chamadas HTTP.

**[03:10]** Mas só para a gente poder consolidar esse armazenamento aqui, vamos atualizar, está lá o meu arquivo. Então, eu tenho aqui o meu 1.txt, que eu posso fazer o download para a minha máquina. Será que eu consigo acessar assim? Está lá o Deira. Só para poder dar uma espontânea, está o Deira, grandão, provando com o que eu armazenei. Aqui eu não preciso me preocupar com o tipo de armazenamento. Como eu já falei, é sempre buffer, não interessa se é imagem, Excel da vida. Aí a gente pode fazer essas preocupações, vão nos testes em relação aos casos de uso.

**[03:56]** Estou passando a imagem ali, quero ver se aquele conteúdo está ok ou não. E mesmo assim, eu posso gerar uma imagem fake para poder fazer esse teste. Eu poderia pegar uma imagem para valer, por exemplo, num teste end-to-end, em que vai ter que levantar todo o ambiente, deixa uma imagem no arquivo fake para poder testar esse payload e ver se é o mesmo conteúdo, enfim. Show de bola. Então agora nós vamos partir para o caso de uso do payload dos vídeos. Então é isso aí e até a próxima.

---

← [Teste de unidade do serviço do Google Cloud Storage](../m22-video-casos-de-uso/f344-m22-a09-teste-de-unidade-do-servico-do-google-cloud.md) · [Criando caso de uso do uploads dos arquivos audiovisuais](../m22-video-casos-de-uso/f344-m22-a11-criando-caso-de-uso-do-uploads-dos-arquivos.md) →
