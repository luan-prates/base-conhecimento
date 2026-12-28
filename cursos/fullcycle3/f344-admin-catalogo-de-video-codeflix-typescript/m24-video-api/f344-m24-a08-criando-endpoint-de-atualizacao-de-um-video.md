---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - API"
aula: 8
titulo: "Criando endpoint de atualização de um video"
duracao: "10:59"
status: transcrita
conteudo_id: 12166
video_id: "a84128c4-88ca-4ac8-adfd-ec5ba9e61a35"
temas: []
---

# Criando endpoint de atualização de um video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - API](f344-m24-video-api.md)

← [Acessando endpoint de capturar um video](../m24-video-api/f344-m24-a07-acessando-endpoint-de-capturar-um-video.md) · [Criando endpoint para o upload dos arquivos parte 1](../m24-video-api/f344-m24-a09-criando-endpoint-para-o-upload-dos-arquivos-parte.md) →

## Transcrição

**[00:00]** Salve, DAS, beleza? Continuamos a acessar aqui o nosso code-free, que está surgindo do catálogo. Agora, nós vamos brincar com o endpoint de fazer o update ali do vídeo. E esse endpoint, ele vai ter um desafio para que a gente possa fazer. Então, bora aqui para o VS Code, para que, vendo o VS Code, fique claro o que vai ser necessário ser feito. Normalmente, com o DTO do Nest, nós acabamos colocando aqui o tipo da classe para que ele saiba hidratá-la e, com os decorators do class validator, possa-se validar os dados da requisição que está chegando. Mas por que eu coloquei um N aqui? Exatamente porque esse patch que está declarado aqui, ele vai servir tanto para o update comum dos dados do vídeo quanto para o upload dos arquivos, o co-pilot entendeu a ideia.

**[01:07]** Então, isso aqui vai mudar um pouco a lógica de como as coisas vão acontecer, porque daqui a pouco, para que a gente lide com o upload dos arquivos, o Nest acaba manuseando esses arquivos de forma separada. Então, a gente vai declarar uma variável file aqui, vai colocar os decorators, ele vai conseguir validar esses arquivos também, se a gente quiser e tudo mais. Então, a gente vai ter a seguinte situação aqui. Se o update por comum, o Bory vai vir com os dados do vídeo, eu quero fazer o upload, somente vai chegar aqui nesse file que eu não tenho ainda.

**[01:59]** Então, nós vamos não colocar o DTO aqui, porque a gente não sabe se vai vir dados, porque às vezes eu posso estar fazendo só os uploads. Se eu colocar a classe aqui, ele vai tentar validar e vai invalidar, e o meu upload não vai acontecer. Então, a gente vai jogar, a gente vai postergar essa validação para que ela aconteça na lógica da ação. Então, olha que interessante, é um desafio até mesmo aqui de pensamento, de lógica de programação e tudo mais. Então, vamos fazer o seguinte aqui. Uma primeira verificação que eu quero ver, se tem dados ali nesse update vídeo DTO. Então, a gente pode usar o próprio Object Keys passando o vídeo update DTO.

**[02:49]** Eu posso colocar aqui um... se é maior que zero. E aí vai significar que eu tenho dados. Depois nós vamos verificar se é arquivo. Eu posso enviar arquivo e dados ao mesmo tempo? Sim, não tem problema nenhum. Mas a gente vai ter uma restrição aqui. Se eu enviar dados e arquivos ao mesmo tempo, nós vamos retornar uma mensagem de erro que eu não vou lidar com essas duas coisas ao mesmo tempo. Eu tenho um caso de uso para poder lidar com o upload e outro caso de uso para poder lidar com a atualização. Então, nós vamos retornar um erro que ou você envia dados ou você envia os arquivos. E vai ser assim que o front-end vai ter que se comportar. Então, aqui nós vamos ter um if.

**[03:36]** Se eu tiver dados, aí nós vamos fazer primeiramente a validação. Eu tenho que fazer a validação das informações que estão chegando. Eu já tenho um DTO. Eu já tenho aqui uma classe de DTO do Update. Então, como que eu vou tentar forçar o que o Nest já faz automaticamente? Para que eu não quebre esse comportamento. Isso é muito importante. Ao desvirtuar isso aqui, a gente tem que continuar mantendo lá o comportamento do ValidationPipe que está no main.ts.

**[04:22]** Ou melhor, no main.ts não. Está no global.config que nós colocamos as configurações aqui para poder melhorar o ambiente de testes. Então, nós vamos chamar esse ValidationPipe aqui de forma manual, dentro. Até interessante que você pode usar esses pipes de forma manual. Vou colocar que a validação vai causar um 422. Isso aqui só inicia o pipe. Para poder forçar a validação, eu chamo o método transform em que eu vou passar o meu DTO que vai ser no momento aqui um objeto simples. Ele não vai ser a classe lá do DTO que a gente tem aqui.

**[05:10]** E aí, no segundo parâmetro, eu vou falar assim, olha, o MeraPipe vai ser o UpdateVideoDto. Sabe por que eu não estou conseguindo? Ah, eu coloquei upload? Pensa no upload lá na frente. Passo aqui o DTO. E aqui eu falo que o type é borrow, justamente para ele poder lidar com isso aqui como uma validação convencional de uma coisa que está vindo de uma requisição HTTP. Então, esse transform, olha que ele retorna uma promessa. Então, que a gente coloca um await, esse resultado vai ser a mesma coisa que ele vai estar fazendo aqui, mas nós estamos colocando de forma manual, justamente para poder atender a esse requisito aqui.

**[06:04]** Então, nós vamos ter os dados validados, que é o resultado que ele retorna. Aí, eu posso criar, aqui eu tenho o meu DTO, eu quero criar a instância do meu input que já está validado ali. Então, eu vou fazer um input igual a new update video input, que é o tipo que o meu, por caso de uso, recebe. Aí, eu estou passando aqui o ID, que veio separado, e os dados que foram validados. Então, eu vou ter o output, que na verdade vai ser só o ID, porque a gente está trabalhando com CQS.

**[06:50]** Então, aqui eu tenho o this update use case execute input. E no final das contas, eu vou retornar. Aí está, mais uma vez, o caso de uso de captura do vídeo. Ele deu zica aqui com a tipagem do ID. Como é que eu chamei isso aqui de ID? Estou recebendo o ID aqui, por que ele está cheando? Comigo. Coloquei vírgula. Ah tá, vamos colocar aqui meu ID, porque estou colocando muito ID aqui.

**[07:48]** Senão ele não pega o de cima, porque eu estou declarando com o const embaixo. Então, não era nem de tipagem, o problema aqui. Tem múltiplas declarações com a variável com o mesmo nome. Então, ficou de bola. Então, aqui a gente tem esse if, claro que ele tenha uma faia, porque se eu não tiver dados, aí ele não vai retornar nada aqui, mas é isso. Vamos agora pegar o api.http e dá para a gente poder copiar essas informações aqui. Vou copiar já com as três hashtags, coloco embaixo, três hashtags aqui de cima.

**[08:33]** Então, eu tenho update vídeo, aqui vai ser pet, e aqui vai ter o ID. Está vendo como fica fácil? Maravilha! Ficou de bola. Vamos testar já de uma vez aqui, para ver se funcionou. Vou mudar alguma coisa aqui, aqui também, e está lá. Para a gente poder testar mais relacionamentos aqui, mudar esses relacionamentos, a gente tem que criar outros. Mas, por exemplo, se eu enviar isso aqui vazio, vamos fazer um teste.

**[09:23]** E como a gente está no pet, ele preservou o categoriesId. Se eu enviar um inválido aqui, ele vai chear na validação, ele não vai bater nem lá no nosso use case. Então, está ótimo. A gente já conseguiu fazer o nosso update aqui. E aí, para poder fechar a aula, já queria deixar aqui um aviso sobre essa questão do upload. Mas não poderia fazer o upload de forma separada? Claro que você pode fazer o upload de forma separada. Mas aqui a gente só está acrescentando um desafio, porque é muito comum, às vezes, eu usar o mesmo endpoint, quando estou passando todas as informações do vídeo, eu queria fazer os uploads ali. Então, eu poderia ter um separado, se eu quisesse também, e até seria recomendado, passo ali, barra upload, e envio o arquivo que eu quero fazer o upload, se é a imagem, se é o vídeo, enfim, tá?

**[10:17]** E aqui, no caso, a gente poderia concentrar o upload tanto para as imagens quanto para os vídeos, porque a gente conseguiria saber exatamente o que foi passado, né? Ah, se o campo do file foi... Inclusive, até está esse decorator aqui, que eu vou usá-lo depois. Conseguiria saber, ah, um banner, eu combinei, eu combinei o ref, vai ser o nome do campo, como a gente viu o nome dos campos no JSON, então daria para poder chamar o caso de uso adequado para poder fazer esse upload. Show de bola, pessoal. Então, vamos seguir a nossa saga, é isso aí, e até a próxima.

---

← [Acessando endpoint de capturar um video](../m24-video-api/f344-m24-a07-acessando-endpoint-de-capturar-um-video.md) · [Criando endpoint para o upload dos arquivos parte 1](../m24-video-api/f344-m24-a09-criando-endpoint-para-o-upload-dos-arquivos-parte.md) →
