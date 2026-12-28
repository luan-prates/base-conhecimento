---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Sistema em Execução"
aula: 2
titulo: "Verificando dead letter exchange"
duracao: "10:03"
status: transcrita
conteudo_id: 6282
video_id: "582d78a7-85db-44c4-9ffd-42d1b48469ad"
temas: []
---

# Verificando dead letter exchange

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Sistema em Execução](f333-m09-sistema-em-execucao.md)

← [Sistema em funcionamento](../m09-sistema-em-execucao/f333-m09-a01-sistema-em-funcionamento.md) · [Resolvendo race conditions](../m09-sistema-em-execucao/f333-m09-a03-resolvendo-race-conditions.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai fazer alguns ajustezinhos aqui pra parada voltar a funcionar, tá? No vídeo anterior a gente colocou tudo pra funcionar, mas a nossa Dead Letter Exchange e a nossa Dead Letter Queue acabou não rolando muito bem. Então nesse caso a gente vai fazer um ajuste pra gente ver isso funcionar, mas antes disso eu quero fazer um outro pequeno ajuste aqui pra mim, tá? Vai ser o seguinte, tá? Quando a gente tava aqui no nosso Job Manager, eu coloquei uns printfs aqui pra eu lembrar que a gente ia passar mensagem aí de Result etc mas agora o que eu vou querer fazer de fato é colocar a mensagem em si que eu quero que isso aqui apareça legal então a mensagem aí de job aí de o vídeo eo erro de se tentar guardar para eu não esquecer então eu vou fazer o seguinte aqui, eu vou colocar assim ó, message id, dois pontos, esse camarada, error during the job mesmo, colocar aqui. With the video.

**[01:26]** With video. Video. Aqui. E eu vou colocar o erro que é. Que é esse erro aqui. E agora. Bora colocar as variáveis, né? Job result. Message. Delivery tag. Que é a tag da mensagem mesmo lá do RabbitMQ, jobresult.job.id, jobresult.job.video.id e jobresult.error .error, legal? Então com isso aqui, eu já consigo dar um erro, caso o id do job tenha sido em branco, ou seja, o erro deu problema antes mesmo do job ter sido criado. E aqui é message id e o erro, vamos fazer o seguinte então, vamos lá, message id e o erro vamos fazer o seguinte então vamos lá mensagem id e o erro então vou colocar mensagem id isso aqui é somente log tá pessoal para a gente não perder o parsing message aqui é quando a mensagem que a gente recebeu da fila não faz sentido, a gente não conseguiu nem dar parte na mensagem, então vou colocar job result.message.deliveryTag e job result.error aqui pra gente show de bola, então agora a gente já conseguiu ajustar esse pontozinho aqui what else o que a gente já conseguiu ajustar esse pontozinho aqui.

**[03:07]** O what else que a gente pode colocar é quando a gente dá um reject na mensagem. Então, tá ok. Eu acho que tá bom, galera. Eu acho que a gente pode trabalhar aqui. O que que eu vou mostrar aqui pra você, pessoal, que eu tava fazendo um erro, até botei num stack overflow aqui e eu vou mostrar aqui pra você pessoal que eu estava fazendo um erro até botem um stack overflow aqui eu tinha esquecido a nossa a nossa fila a nossa exchange aqui desse camarada a nossa dlx ela tem que ser do tipo fan out então quando a gente cria clica seleciona aqui fan out e daí a gente vai ter o resultado que a gente quer esperamos! então vamos lá pessoal eu vou chegar aqui na minha fila ah, antes disso deixa eu matar meu programa e subir ele de novo matar meu programa vou subir de novo para garantir que eu não fiz nenhum tive nenhum problema naquela hora está rodando aqui e agora o que eu vou fazer?

**[04:04]** eu vou publicar uma mensagem OK, que tem que dar ser sucesso. Então eu vou dar um publish. E aqui ele vai começar, já completou, é rápido mesmo. Então aqui a gente tem que ter um outro camarada aqui pra gente, né? Vamos lá. Então tem um outro cara aqui que a gente acabou de subir. Agora, o que que acontece? Eu vou colocar um arquivo inválido aqui pra gente. Obviamente ele não vai conseguir. Então eu vou dar um publish. Aqui a gente tem que ter um erro. Então ele colocou aqui, ó, message ID. Esse ID aqui é o ID do RabbitMQ. Error parsing message.

**[04:51]** Storage object doesn't exist. Então a gente conseguiu pegar esse erro aqui. E vai ser exatamente esse erro que a gente vai ter quando nós formos consumir a nossa fila. Nossa, a minha Siri está muito louca. Vamos lá. Então, eu vou chegar agora aqui na minha fila e eu vou aqui na minha fila vídeos result. Legal? Nessa minha fila vídeos result, eu vou ter provavelmente duas mensagens. Uma mensagem falando que deu tudo certo e a outra mensagem que a gente acabou de falhar. Legal? Então, eu vou pegar aqui duas mensagens. Uma mensagem falando que deu tudo certo e a outra mensagem que a gente acabou de falhar. Legal? Então eu vou pegar aqui duas mensagens, tá? Eu vou colocar o requiel falso aqui pra gente. Então tá aqui. Uma mensagem falando que foi sucesso, que foi completado, que deu tudo certo. A outra mensagem aqui com o nosso erro falando que o arquivo não existe.

**[05:43]** Legal? Porém, isso aqui é ok, são os resultados. Mas, como que eu sei depois disso, no final das contas, é... como que eu posso guardar as mensagens originais que falharam pra eu poder verificar ou mesmo reprocessar depois essas imagens, essas imagens não, essas mensagens. Então nesse caso, se você perceber, no nosso vídeos fail, eu tenho uma mensagem aqui. E essa mensagem é aquela mensagem enviada para a nossa Dead Letter Exchange. Ou seja, o que aconteceu? A gente mandou uma mensagem para o Vídeos, o nosso sistema consumiu essa mensagem, falhou, a gente deu um reject na mensagem.

**[06:31]** Quando essa mensagem foi rejeitada, ela foi enviada para uma Dead Letter Exchange, que é essa Dead Letter Exchange aqui. E essa Dead Letter Exchange está com um combined nessa fila vídeos failed. Então, quando eu chegar nessa fila vídeos failed, eu vou receber todas as mensagens que falharam aqui para mim. E depois eu posso tentar reprocessar, o outro sistema pode utilizar para qualquer outra coisa. Então, estão aqui todas as nossas mensagens que falharam. E essa falha pode ter sido por mil motivos. O arquivo não existir, de upload comunicação qualquer coisa desse tipo então se eu for aqui mensagens falharam recebi uma mensagem e eu vou dar aqui um get message e aqui eu vou pegar a mensagem original resource id e o file path ou seja essa é a mensagem original que não pôde ser processada.

**[07:27]** Então, por isso que ela está nessa minha aqui, vídeos failed. Ou seja, só mensagens onde os vídeos falharam. Legal? Então, eu tenho esse vídeos failed, eu tenho os vídeos results que recebem tanto sucesso e todas as mensagens também que deram problema com os detalhes dos que deram problema. As mensagens originais que deram problema estão aqui nesse vídeo feito. E com isso, galera, a gente terminou uma grande etapa desse nosso projeto. Só que não. As coisas não são tão simples. Aparentemente tá tudo funcionando. Mas, nesse nosso caso, se você for olhar aqui na nossa aplicação, for no nosso .env, você vai ver que a gente está trabalhando aqui com um worker.

**[08:16]** A gente está trabalhando com 50 workers para fazer o upload, mas a gente está trabalhando com um único worker para fazer esse processamento das imagens. O que isso significa? Significa que se eu chegar aqui e começar a dar um monte de publish, estou dando um monte, ele vai fazer um por um. Agora aqui para mim, vai dar um monte de job, não existe, porque a mensagem está errada, mas se eu colocar certo aqui e começar a dar um monte de publicar, ele vai começar a realizar um monte de caras aqui pra mim ao mesmo tempo. Legal? E aí que tá o grande problema, tá? Ele vai começar a converter, esses aqui ele tá pegando do job doesn't exist naquela hora, né? Então, o que que vai acontecer?

**[09:02]** A gente vai ter todos esses problemas. O grande ponto é que quando a gente tem apenas um worker Ele faz um de cada vez Quando a gente tem diversos workers Muitas vezes na hora de gravar no banco de dados Na hora de gerar o ID Esses caras, um pode tentar sobrescrever o outro E a gente vai entrar num processo chamado de race condition E é isso que eu quero evitar. E por conta disso, o Go tem diversos recursos para nos ajudar em relação a isso. E um desses recursos aqui, vamos dizer assim, é um detector de Race Conditions que ele vai ter. Então no nosso próximo vídeo a gente vai aumentar a nossa quantidade de workers, a gente vai verificar se a gente tem race conditions mesmo, e daí a gente vai trabalhar pra resolver essa parada. E depois, acredito que a gente acabou. Um grande abraço e a gente se vê no próximo vídeo.

---

← [Sistema em funcionamento](../m09-sistema-em-execucao/f333-m09-a01-sistema-em-funcionamento.md) · [Resolvendo race conditions](../m09-sistema-em-execucao/f333-m09-a03-resolvendo-race-conditions.md) →
