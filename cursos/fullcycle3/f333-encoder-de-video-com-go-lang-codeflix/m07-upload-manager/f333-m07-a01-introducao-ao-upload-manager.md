---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Upload Manager"
aula: 1
titulo: "Introdução ao upload manager"
duracao: "04:42"
status: transcrita
conteudo_id: 6217
video_id: "2414599e-8880-40af-bbc0-53c2cacf9050"
temas: []
---

# Introdução ao upload manager

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Upload Manager](f333-m07-upload-manager.md)

← [Encodando vídeo](../m06-servico-de-video/f333-m06-a06-encodando-video.md) · [Fazendo upload de 1 objeto](../m07-upload-manager/f333-m07-a02-fazendo-upload-de-1-objeto.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente deu mais um passo aqui na criação desse micro serviço e a gente vai entrar num dos pontos que começam a ser, vamos dizer assim, um pouco mais desafiadores. A gente vai fazer o nosso processo de upload do nosso vídeo, tá? Mas lembre-se, o nosso vídeo foi picado em um monte de pedacinhos. O nosso vídeo foi picado em um monte de pedacinhos. Então, imagina que pra cada vídeo grande a gente pode ter mil, dois, três mil pedacinhos desse vídeo pra gente fazer o upload. E, obviamente, você já deve ter sacado que a gente não vai querer fazer um upload de cada vez. A gente vai querer subir vários arquivos ao mesmo tempo para facilitar o nosso processo. E é por conta disso que a gente vai utilizar algo que o Go faz muito, mas muito bem feito.

**[00:53]** Que é trabalhar com threads. O Go trabalha com threads, vamos dizer assim, em userland. Ele gerencia isso no seu próprio runtime, ao invés de ficar fazendo office calls. Eu acredito que você já deva ter assistido um vídeo onde eu explico tudo isso, mas de qualquer forma, é muito importante você se ligar que a gente vai pegar a lista de todos os arquivos que a gente tem que fazer o upload. E depois, uma vez que a gente tem toda essa lista, a gente vai jogar essa lista para um sistema, para um método ali no Go, falando, olha, é esses caras aqui que eu quero fazer o upload. E esse cara aí, ele vai criar workers, ou seja, ele vai criar carinhas que vão fazer esse upload para ele e baseado em quantos workers você tem a quantidade de uploads de forma concorrente que você consegue fazer então isso aí vai ser o nosso grande desafio primeiro ponto que a gente tem que fazer conseguir fazer o upload de um arquivo então a gente tem que conseguir basicamente fazer o upload legaler o upload de um objeto.

**[02:07]** Legal? Ou seja, a gente vai subir um objeto lá no Google Cloud Platform. Uma vez que a gente consiga subir um, a gente tem que fazer um processo, uma função, que a gente consiga listar todos os arquivos que a gente quer subir. Agora que a gente consegue subir pelo menos um arquivo e ter toda a listagem dos camaradas que a gente quer subir. Agora que a gente consegue subir pelo menos um arquivo e ter toda a listagem dos camaradas que a gente quer subir, a gente vai ter que definir como e quantos caras a gente vai querer subir ao mesmo tempo. E por causa disso a gente pode trabalhar, por exemplo, com variáveis de ambiente. Como assim? Eu posso falar que eu quero ter 20 caras concorrentes. Então, na hora que a gente começar a rodar essa lista para ele fazer o upload, a gente vai fazer um loop e vai fazer a gente ter 20 workers, 20 caras que vão fazer o upload tudo de uma vez.

**[02:56]** E por conta disso, a gente vai utilizar um conceito muito, mas muito interessante que a gente tem no Golang, que são conceitos de channels ou canais. A ideia do canal é que basicamente ele faz com que uma função consiga falar com a outra, tá? Mas essas funções elas estão rodando de forma assíncrona, porque elas são umas GoRoutings, tá? Elas são aquelas funções, aquelas corrotinas que fazem a gente conseguir trabalhar em paralelo. Então, basicamente, eles ficam lá assim, olha, tem arquivo pra subir? Tem. Então pega. E tem uma outra função, tem arquivo pra subir? Então pega. Então esses caras ali ficam que nem uns malucos esperando, né, o canal tá livre pra eles conseguirem pegar arquivos para ele subir. Enquanto alguns arquivos, algumas funções estão fazendo esses caras subirem, o outro worker ali está esperando aparecer um arquivo novo ali para ele, para ele conseguir subir.

**[03:54]** Então isso é bem interessante. Você vai ver, eu vou fazer com bem calma essa parte, porque a gente vai utilizar isso também, esse mesmo conceito, para fazer o processo de conversão dos vídeos, quando a gente receber isso por fila, tá? Então, vamos lá, eu vou fazer bem devagar, tentar ser o mais detalhista possível, mas agora, logo em seguida, a gente vai fazer algumas coisas básicas, de cara. Conseguir fazer o upload de um vídeo, fazer a listagem ali de um diretório, né, com todos os arquivos, aí a gente parte pra essa parada de fazer os múltiplos uploads e eu espero realmente que você goste. Por outro lado, vê se presta bem atenção. Até a próxima.

---

← [Encodando vídeo](../m06-servico-de-video/f333-m06-a06-encodando-video.md) · [Fazendo upload de 1 objeto](../m07-upload-manager/f333-m07-a02-fazendo-upload-de-1-objeto.md) →
