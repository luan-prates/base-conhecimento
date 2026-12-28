---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Serviço de vídeo"
aula: 4
titulo: "Fragmentando vídeo"
duracao: "06:23"
status: transcrita
conteudo_id: 6214
video_id: "e130b67f-51b7-4469-b944-f78a7500a9d4"
temas: []
---

# Fragmentando vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Serviço de vídeo](f333-m06-servico-de-video.md)

← [Implementando download de vídeo](../m06-servico-de-video/f333-m06-a03-implementando-download-de-video.md) · [Testando download e fragmentação](../m06-servico-de-video/f333-m06-a05-testando-download-e-fragmentacao.md) →

## Transcrição

**[00:00]** Agora o que a gente vai fazer? A gente vai fazer o seguinte, a gente vai dar um passo adiante e a gente vai começar a fragmentar o nosso vídeo que a gente já conseguiu baixar, utilizando essa parte de download, depois a gente vai aproveitar e testar isso tudo de uma vez. Então, o que eu quero fazer? A gente vai utilizar aquele famoso Bento Fork, que a gente instalou, tá? Na imagem do Docker pra gente trabalhar. Beleza? Então, isso aí é um ponto extremamente importante. Então, eu vou criar aqui uma função chamada aqui Video Service. E eu vou chamar esse cara aqui de Fragment, tá? E ele retorna um error aqui pra mim.

**[00:48]** E esse fragment, basicamente, a gente vai executar um comando no sistema operacional que chama o bento for pra gente conseguir fragmentar esse vídeo. Pra fazer isso, primeiramente, o que eu quero fazer? Eu quero criar uma pasta, basicamente, tá? E quando eu criar essa pasta, eu quero jogar essa versão nova desse vídeo é fragmentado dentro dessa pasta então vou fazer o seguinte olha só que maneiro como é simples trabalhar com gol eu vou falar que erro dois pontos é igual o s. Meio que dia e aqui eu vou pedir para ele pegar aquela variável de ambiente lembra que tem aquele caminho eu vou pedir pra ele pegar aquela variável de ambiente, lembra? que tem aquele caminho, então eu vou colocar aqui local storage de pé mais aquela barrinha mais v.video.id tô pedindo pra ele criar um diretório com o nome do vídeo, basicamente com o id do vídeo, e daí eu vou falar pra eu ter permissão nessa pasta.

**[01:50]** E agora que eu tenho permissão, eu vou fazer aquela verificação que todo mundo adora. If error for diferente de new, return error. Beleza? Então criamos uma pasta, e agora o que eu vou fazer? Eu vou pegar o source, que é da onde está o nosso vídeo, e pra onde eu vou querer jogar o meu vídeo, tá? Da onde pra onde? Então eu vou falar aqui o source é osgetenvy, tá? A local op opa. localstoragepath barra a nossa barrinha mais v.video.id mais .mp4.

**[02:43]** Esse é o vídeo. E aqui eu vou falar o target tá? e o target vai ser vídeo.frag eu vou renomear isso aqui pra dizer que eu tenho o vídeo fragmentado o que que é isso pessoal? antes de a gente sair convertendo o vídeo em um monte de pedacinho pequeno, utilizando o mpeg dash as vezes você tem que adequar esse vídeo num formato, a gente chama isso de fragmentar, tá? Então a gente vai utilizar o Bento4 pra ele rodar isso e gerar um arquivo novo, fragmentado, pra gente rodar o processo de conversão desse vídeo, legal? Então essa que é a ideia principal. E agora, a gente, finalmente, a gente vai utilizar o comando ali do bento for que a gente vai trabalhar então vou colocar comando cmd exec ponto comand e agora eu vou colocar o seguinte mp for a fragment da onde pra onde e esse cara que vai fragmentar o vídeo que a gente tá querendo.

**[03:46]** E aí eu vou falar que o output, output, vírgula, error, dois pontos é igual a cmd.combinedoutput. Então basicamente eu quero pegar o resultado, inclusive, desse cara aqui, tá? Às vezes eu posso passar vários comandos então já estou usando esse combine alto está para pegar diversos comandos a gente vai utilizar isso muito lá pra frente mas esse alto put eu posso querer colocar inclusive por exemplo num blog ou alguma coisa desse tipo e agora vem novamente aquilo que a gente adora, o nosso erro. E agora, olha só que interessante. Eu vou pegar aqui... Vou fazer o seguinte.

**[04:32]** Vamos mudar um pouquinho esse aparato. Eu vou criar uma função aqui, chamada printOutput, onde eu pego o resultado do output, que eu sei que é um slice de byte, e eu faço assim. Se o output for maior que zero, ou seja, esse camarada não for vazio, eu vou dar um log.printf, e aí eu vou fazer o seguinte, output, dois pontos, aí eu vou colocar, e vou transformar isso aqui numa string de output. Beleza, então com isso eu consigo passar o resultado aqui.

**[05:21]** Então quando eu chegar aqui, eu posso fazer o seguinte, seguinte print output e eu passo aqui a minha output e eu retorno um branco porque eu não tive erro então aqui pessoal a gente consegue fazer o processo de fragmentar o nosso vídeo tá como que a gente vê e brinca tudo isso de uma vez só como é que a gente consegue ver isso aí funcionando no próximo vídeo eu vou abrir ali no meu bucket lá no cloud storage deixar um arquivo ali bonitinho e daí a gente vai fazer o processo de download e fragment, somente para você dar uma olhada, para a gente não ficar muito no escuro, é sempre bom ir testando tudo o que a gente for fazendo.

**[06:14]** Fechou? Então, até o próximo vídeo.

---

← [Implementando download de vídeo](../m06-servico-de-video/f333-m06-a03-implementando-download-de-video.md) · [Testando download e fragmentação](../m06-servico-de-video/f333-m06-a05-testando-download-e-fragmentacao.md) →
