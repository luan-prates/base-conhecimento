---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Upload"
aula: 10
titulo: "Upload Slice Axios Service"
duracao: "09:37"
status: transcrita
conteudo_id: 10418
video_id: "1d465a55-67c0-4a35-b2b4-ed1f507a6b4d"
temas: []
---

# Upload Slice Axios Service

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Upload](f332-m07-upload.md)

← [Upload Slice AsyncThunk](../m07-upload/f332-m07-a09-upload-slice-asyncthunk.md) · [Upload Slice Extra Reduces](../m07-upload/f332-m07-a11-upload-slice-extra-reduces.md) →

## Transcrição

**[00:00]** Fala galera, como é que vocês estão? Espero que vocês estejam muito bem. Eu estou muito bem, seja muito bem-vindo, seja muito bem-vinda a mais uma das nossas aulas. Vamos daqui da continuidade, né? A gente criou ali o nosso tanque, né? Lembrando que o tanque, ele é o mecanismo do Redux pra transformar aquelas ações que são síncronas, né? Que são as ações que a gente dispara pra Store em ações que são mais ou menos assíncronas. O que acontece é que a gente dispara uma ação, a gente espera aquela função retornar com resultado e aí a gente dispara uma nova ação atualizando o estado da nossa Store. Então, com isso, vamos criar aqui a nossa camada de conexão com a API e essa camada é que vai ser a camada responsável por de fato chamar ali o nosso back-end e passar os dados pra ele, tá bom?

**[00:48]** Então, vamos lá que tem muita coisa pra gente ver aqui, tá certo? E pra isso, deixa eu voltar aqui minha tela pra gente começar. Olha só, eu criei um arquivo chamado upload.api, vai ser o arquivo, né? Você pode chamar ele do que você quiser, na verdade. Aqui eu estou seguindo só mais ou menos a mesma recomendação padrão do Redux to Git e aqui a gente vai lidar com o nosso back-end. Pra você que não sabe, a gente tem um back-end rodando aqui no Docker, um back-end de Laravel, que é essa API que a gente está utilizando aqui e eu quero fazer agora a conexão com esse back-end. Então, vamos lá. A primeira coisa que eu vou fazer, eu vou utilizar o Axios, tá? E é muito importante, a gente já tem instalado aqui, mas você pode instalar também, então a gente poderia vir aqui e simular, tá? Poderia dar só um Axios, um yarn A de Axios aqui, né? Mas ele está aqui no nosso pack de JSON, tá? É uma lib muito legal, muito boa também e ele permite que a gente tenha controle ali sobre essas ações, né?

**[01:55]** Os verbos ali, HTTP, pra gente enviar e receber as nossas requests. Por que eu estou utilizando o Axios? O Axios é interessante pra gente aqui pelo fato de ele prover dentro dele uma forma que eu consiga tratar os nossos uploads, tá? Então, vem aqui no código agora, perfeito. Olha só, a gente consegue ter um controle um pouco melhor, mais simples do progresso do upload. Então, eu vou importar o Axios e eu vou importar um tipo do Axios aqui, que é o progress event, que a gente vai usar daqui a pouquinho. Outra coisa que a gente vai precisar é pegar o URL base do projeto. Então, eu vou dar aqui um import. A gente tem o nosso base URL vindo ali do nosso API slide, tá? E aqui eu vou criar o nosso endpoint.

**[03:01]** E a primeira coisa que eu vou fazer aqui é uma funçãozinha simples, nosso getEndpoint. E o nosso getEndpoint vai retornar uma função. E a gente vai ter o nosso id, que é um string, e ele vai me retornar o nosso endpoint barra o id. Simplesmente um helper pra facilitar a nossa vida, nada demais, muito simples aqui. Outra coisa que eu gosto de fazer, eu gosto de separar ali a construção do formulário em si do nosso serviço. Então, a gente vai trabalhar com isso. Eu vou já criar a chamada aqui dele. Então, a gente vai ter o nosso const uploadService. E esse uploadService, o que ele vai fazer, ele vai receber os parâmetros. E aqui a gente vai ter a nossa chamada.

**[04:03]** Aqui dentro eu vou, de fato, fazer essa desestruturação aqui dos meus parâmetros. Então, eu vou ter field e tudo mais. E aqui eu vou criar um tipo. Aliás, eu vou inferir logo o tipo desses meus parâmetros. E eu já tenho eles prontos, então eu vou explicar aqui pra vocês. Então, aqui nós teremos o field, o string, o file do tipo file, o videoId. Esse unuploadProgress é a função que eu estou passando aqui pra esse meu serviço. Ela é opcional, tá bom? Então, ela existe aqui também. E aí, logo em seguida, a gente vai ter o nosso endpoint, que vai ser o nosso getEndpoint passando o nosso videoId. Então, ele aqui vai me retornar o nosso baseUrl, barra vídeos, barra id. E aí a gente vai ter aqui o nosso data, const data, vai ser igual a formData, passando aqui o nosso field e o nosso file.

**[05:14]** O que é isso, Victor? Então, deixa eu explicar aqui pra vocês como é que a gente vai mandar. A gente vai ter aqui uma função que eu vou passar, uma função de configuração, tá? Vai ser uma formData aqui, vou chamar de formData. Basicamente eu vou criar um new formData, que a gente vai passar ele pro nosso request. E aqui eu estou dando append em cada arquivo. O que é isso? A gente está dizendo que eu vou ter um new formData, que vai ser o nosso campo ali, nosso body da requisição. E aí, pra cada item, pra cada elemento, a gente está passando o nome do elemento. Aqui vai ser, por exemplo, videoFile. E aqui o arquivo em si. Então, a gente já faz esse mapeamento.

**[06:02]** E por que eu crio a nova função só pra passar essa informação? Ou era melhor eu passar aqui? Então, a nossa API está sendo feita no Laravel. Então, o Laravel tem uma limitação quanto ao método que a gente vai utilizar pra fazer o patch dos nossos arquivos. Então, o Laravel não aceita, por exemplo, que a gente passe o verbo patch direto, quando a gente está lidando aqui com um formData que seja content-type, né? Multipart. Então, pra isso a gente tem que passar um patch. Então, vamos fazer isso aqui agora. Primeira coisa que eu vou ver aqui, eu vou dar um datapend passando o método. E aqui a gente vai ter o método patch. Então, mesmo que eu esteja chamando um post, o método que vai ter no meu data vai ser um patch, que é uma atualização parcial.

**[06:55]** O nosso resource, o vídeo que eu criei lá, a gente só continua adicionando mais informações pra ele. O patch seria uma atualização total, onde a gente substituiria o vídeo por outra informação. Então, aqui eu vou ter também o nosso content-type, passando aqui o multipart formData. E aqui a gente consegue agora fazer o seguinte, a gente consegue chamar o nosso, vou dar até o return aqui, return access.post, lembrando, isso aqui é uma limitação dessa API. Caso você esteja fazendo isso em uma API Java, uma API Node, você não precisaria passar por isso aqui. Por isso que eu separei uma função separada aqui, pra que a gente possa configurar, passar como arquivo de configuração depois, tá certo?

**[07:47]** E aqui a gente vai ter o nosso config. Falta o que esse uploadProgress está fazendo? O Axios, o post aqui, recebe um terceiro arquivo, um terceiro parâmetro, que é um objeto de configuração, que ele vai lidar com o progresso do upload. Pra isso, eu vou adicionar aqui um helper também, que eu vou exportar, export, const, uploadProgress. E esse uploadProgress, eu vou até pegar aqui, a gente já tem feito, tá bom? Vai ser o seguinte, a gente vai ter uma função, que ela vai receber esse progressEvent aqui, que a gente já importou do nosso Axios, e eu vou verificar se eu tenho como calcular o progresso do meu upload, se o meu servidor vai me dar essa informação.

**[08:40]** Então, se o meu progressEvent.total existir, a gente faz um cálculo, eu vou arredondar esse valor, então a gente pega o progresso do upload, divide por 100, que é 100%, tá? Aliás, a gente multiplica por 100, divide pelo total, e aqui eu tô dando um arredondado no número, pra que a gente não veja o número quebrado, né? A gente quer só uma porcentagem de 0 a 100. E aí, eu vou retornar, caso esse cara não existe, o retorno é 0. E aí, onde é que eu vou utilizar isso? Vai ser no meu tanque, que agora, que é o nosso service, né? Que ele já está aqui pronto, a gente consegue conectar as duas partes, e na próxima aula a gente vai fazer isso, beleza? Então é isso, galera, eu espero que você tenha curtido essa aula. Me manda aí o seu feedback, a sua dúvida, ela é extremamente importante pra gente.

**[09:28]** Me adicione em todas as redes sociais, vitormlnk. Eu vou ficando por aqui, e eu vejo você na próxima aula. Até mais!

---

← [Upload Slice AsyncThunk](../m07-upload/f332-m07-a09-upload-slice-asyncthunk.md) · [Upload Slice Extra Reduces](../m07-upload/f332-m07-a11-upload-slice-extra-reduces.md) →
