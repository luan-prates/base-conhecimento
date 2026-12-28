---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Casos de Uso"
aula: 12
titulo: "Criando caso de uso para terminar processamento dos videos"
duracao: "12:34"
status: transcrita
conteudo_id: 12151
video_id: "bb4f8b99-c4c7-4af5-8857-92049a510e75"
temas: []
---

# Criando caso de uso para terminar processamento dos videos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Casos de Uso](f344-m22-video-casos-de-uso.md)

← [Criando caso de uso do uploads dos arquivos audiovisuais](../m22-video-casos-de-uso/f344-m22-a11-criando-caso-de-uso-do-uploads-dos-arquivos.md) · [Adicionando agregados no unit of work](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a01-adicionando-agregados-no-unit-of-work.md) →

## Transcrição

**[00:00]** Salve-das-belezas, continuamos a acessar aqui o nosso CodeFlix, assistindo o catálogo, para a gente poder fechar os nossos casos de uso. No finalzinho da aula eu falei que tinha um caso de uso especial e é justamente o caso de uso de retorno lá da aplicação do microserviço de encoder, porque tudo se inicia aqui nessa aplicação administrativa. O administrador ou funcionário vai subir o arquivo audiovisual. Nós vamos publicar esse evento desse arquivo que foi subido lá para o Google Cloud no RAPT MQ. O outro microserviço vai capturar essa informação, vai fazer o download lá do Google Cloud Storage. A gente vai ver isso depois.

**[00:45]** Mas quando esse encoder terminar de fazer o procedimento dele, ele publica de volta no RAPT MQ e nós vamos ter o nosso consumidor para poder capturar essa informação e mudar lá o status do arquivo de vídeo, o trailer e o vídeo, para completado, para mudar aquele publish para true. A gente já viu como funciona isso. Então, nós temos que ter um caso de uso para terminar esse processamento ou para finalizar ali o processamento desse arquivo. E a gente vai ver aqui como que não é necessário se preocupar ah, o RAPT MQ é uma parte clássica, não interessa. A gente tem a nossa regra de negócio que a gente pode pensar nela independente de como que ela vai ser acessada.

**[01:33]** Essa é a ideia de a gente criar os casos de uso. Então, bora aqui para a nossa aplicação. A gente vai fazer isso juntos para ficar bem claro. Então, aqui em Application, nós vamos ter o caso de uso que vai ser, na verdade, a pasta. Criar a pasta no arquivo. Vou chamar ele de processaudiovideomidias. Então, nós vamos ter aqui o processaudiovideomidias.usecase.ts Então, vamos fazer aqui o export e class com o mesmo nome.

**[02:25]** audiovideomidiasusecase e implementa a usecase. A gente vai entrar aqui com input e com output, né? Beleza. Então, tem o execute aqui. Vamos pensar na lógica aqui que a gente vai acabar tendo. Então, tem o input. Depois a gente vai delimitar o tipo. A primeira coisa que eu preciso fazer, a mesma coisa que foi feito lá no caso de uso de upload da imagem, no update, no upload dos arquivos audiovisuais, é o primeiro trecho aqui, que é ver se o vídeo existe lá no banco de dados.

**[03:17]** Então, a gente vai necessitar aqui do construtor, private video repo, que eu tenho que pegar o repositório para poder fazer esse processo. Então, vamos portar aqui o repositório. Beleza. E aqui vai ter que ser async, importasse, not found error e o agregado do vídeo. A usecase aqui está... A interface tem que passar ali os dados. Então, eu posso receber aqui tanto o trailer quanto o vídeo. A gente já sabe verificar isso, né? Poderia ter um campo...

**[04:02]** Holyfield... Ah, espera aí. Isso é trailer. Então, a gente vai fazer alguma coisa aqui. Ah, se não é vídeo... Estou fazendo até com if, poderia fazer também. O que a gente vai acabar fazendo aqui poderia ser até fazer com aquele mesmo sistema que a gente fez nos dois casos de uso aqui com o mapinha. Mas estou fazendo com if. Voltando lá para o agregado, aqui nós vamos ter o replace. Nós não temos uma outra operação que é o replace, porque se eu estou querendo mudar o status dos meus arquivos áudios e visuais, que eu tenho aqui, três tipos de status.

**[04:53]** Três tipos. Pendente, processando, completed e failed. E failed, né? Eu posso receber, não é que eu estou fazendo aqui o processamento final, são esses dois status, né? Então, eu posso fazer assim, ó. Vídeo. Trailer. Melhor. Input. Status. For igual. Áudio, vídeo, mídia. Ponto.

**[05:38]** Peraí, como que é o status? Se ele for completed, então, a gente vai pegar o vídeo, trailer, ponto, complete, passando a localização codificada que o microserviço nos enviou. Caso contrário, caso contrário, nós vamos colocar um failed. Melhor, um fail, né? Que seria a operação correta. Aconteceu uma falha, registrou essa falha. Poderia até passar alguma, poderia colocar no input, às vezes, uma mensagem do que aconteceu, mas aqui eu estou registrando a falha.

**[06:25]** Lembrando que isso aqui vai acabar fazendo com que a gente tenha um novo objeto de valor. Estou usando o objeto de valor existente para poder fazer essa operação. Vai gerar um novo objeto de valor e eu faço o armazenamento dele. Ok. Agora, aqui tem um detalhe que a gente poderia fazer, que é esse caso de uso que vai ser acessado pelo consumidor. Se eu tivesse aqui, se eu não tiver vídeo, eu poderia lançar um erro, poderia criar um erro mais específico, mas eu tenho que fazer essa verificação aqui, porque, se não, aqui ele está usando o optional chain para tentar fazer alguma coisa, não tem sentido a gente fazer a operação com um trailer, sendo que eu posso ter a undefined.

**[07:42]** Às vezes eu posso estar querendo chamar esse process aqui, eu não tenho o trailer. Então, vou fazer essa mesma coisa para o vídeo. Veja que seria aqui um código repetido, poderia melhorar isso criando um código só. Poderia abstrair essas duas partes aqui, mas o nosso objetivo é exatamente esse. Aí depois, o que eu faço? This unit of work .do passando o vídeo update aqui.

**[08:29]** Então, olha só, eu nem delimitei o meu input ainda. Então, eu sei que aqui eu tenho que receber o unit of work, o i unit of work. E aqui eu não tenho que ter esse cara. Beleza. Então, está lógico, eu verifico se o vídeo não existe. Aí, o field é trailer. Então, eu verifico se não existe. Aqui tem que ser vídeo, né? Se o vídeo não existe, ele também lança um erro. Aí, ele muda ali o completed, ele vai acabar jogando o encoded location. E aí, ele vai jogar o encoded location.

**[09:15]** E mudando o status. Caso é failed, a gente está criando um novo objeto de valor com o encoded location habitual. E aí, faz o salvamento. Eu preciso retornar alguma coisa aqui? Não, não tem necessidade nenhuma. Então, vamos colocar aqui embaixo que o output desse cara, vou colocar aqui type medias process audio, video, medias, output vai ser igual a void. Então, eu passo esse cara aqui. E agora, sobre o que a gente precisa. Ah, eu preciso me preocupar como o consumidor vai ter que lidar com o que a gente quer.

**[10:03]** Então, eu vou até criar ele aqui, que a gente já criou tantos inputs. Eu vou fazer um process audio, video, medias.input.ts e a gente vai ter exatamente isso aqui. Eu recebo o video ID, o encoded location e se é trailer ou se é video e faltou aqui o status. O status vai ser um audio, video, media, status e aqui eu posso até colocar que ele é um is not empty. Como não tem uma validação do status em si, eu posso colocar que ele vai ter que ser um status completed ou failed.

**[11:01]** Foi o que a gente está fazendo aqui a verificação. Então, faltou aqui em cima criar o status. Aí, eu passo ele pra cá. Então, aqui a gente vai receber o input que é o process audio. Audio, video, medias.input. E eu passo ele aqui para use case. Não deu nenhum erro. E a lógica é simples também por conta de toda a divisão que a gente fez ali da modelagem do Domain Drain Design. E aí, vai ficando muito legal ver todo esse código sendo criado, todo esse código sendo desenvolvido, ficando fácil de manter, essas separações sem a preocupação de ReptiumQ.

**[12:03]** A gente vai ver que depois o consumidor recebe ali os dados. Ele tem que se virar para poder colocar aqui o input, todas as informações. A gente vai conseguir validar tudo isso muito bem. Mas, se eu trocar de ReptiumQ para Pashkafica ou qualquer outra coisa, ele vai conseguir funcionar da mesma forma. Então, a gente fecha aqui os casos de uso de vídeo. Então, agora pessoal, vamos seguindo aqui para as outras etapas que a gente tem que concluir no nosso projeto. É isso aí e até a próxima.

---

← [Criando caso de uso do uploads dos arquivos audiovisuais](../m22-video-casos-de-uso/f344-m22-a11-criando-caso-de-uso-do-uploads-dos-arquivos.md) · [Adicionando agregados no unit of work](../m23-orquestracao-de-eventos-na-camada-de/f344-m23-a01-adicionando-agregados-no-unit-of-work.md) →
