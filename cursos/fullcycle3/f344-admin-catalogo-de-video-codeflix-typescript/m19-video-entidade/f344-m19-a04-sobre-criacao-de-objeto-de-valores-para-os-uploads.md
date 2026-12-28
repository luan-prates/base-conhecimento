---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Entidade"
aula: 4
titulo: "Sobre criação de objeto de valores para os uploads"
duracao: "12:06"
status: transcrita
conteudo_id: 11965
video_id: "cd2619c0-29ee-47d7-91c0-9d59e9dc18f7"
temas: []
---

# Sobre criação de objeto de valores para os uploads

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Entidade](f344-m19-video-entidade.md)

← [Criando objeto de valor para Rating do video](../m19-video-entidade/f344-m19-a03-criando-objeto-de-valor-para-rating-do-video.md) · [Criando objeto de valor para abstrair upload das imagens](../m19-video-entidade/f344-m19-a05-criando-objeto-de-valor-para-abstrair-upload-das.md) →

## Transcrição

**[00:00]** Salve, nerds. Beleza? Continuamos essa saga aqui do nosso Code Freaks, nosso time do catálogo. Agora, nós vamos pensar nos arquivos de upload que estão relacionados com o vídeo. Nós vamos ter cinco arquivos de upload e o que eu quero levantar aqui a discussão, a reflexão nessa aula é como que a gente vai modelar isso no DDD, porque dependendo da forma que a gente escolher essa modelagem, pode dificultar, tornar burocrático o manuseio disso na aplicação e a relação disso com o vídeo também. Então, eu quero levantar aqui a discussão de como que a gente vai modelar esses arquivos, se vai ser como entidade, se vai ser como objeto de valor e também como fazer essa investigação, como descobrir qual dos dois que a gente vai utilizar.

**[00:52]** Então, vamos colocar aqui que nós vamos ter três imagens relativas ao vídeo. Vai ter lá o banner, a thumbnail, thumbnail e uma thumbnail que a gente está chamando de half, que vai ser usada no mobile, que é a thumbnail menor. E dois arquivos de vídeo mesmo. Um é o trailer. Poderia até não ser obrigatório, né? Apesar, eu acho que hoje em dia tudo tem trailer. E o vídeo principal, que é o conteúdo dali. Se é o filme, se é documentário, enfim. Aí nós teríamos no DDD duas alternativas.

**[01:37]** Eu posso criar entidades ou objetos de valor. A gente já está careca de saber que existem essas duas possibilidades aqui para o banner e para o trailer. E a gente vai acabar criando um dos dois porque nós vamos manter ali qual é o nome, qual é o local que está armazenado. Então, vale a pena ter um objeto de valor para não ficar tudo solto dentro aqui do próprio vídeo, né? Senão, a nossa entidade ainda não está grande, mas acaba que vai ficar muita responsabilidade aqui.

**[02:23]** Então, entidade ou objeto de valor. Mas a questão é como a gente descobre isso. Vamos começar por entidade. Nós aprendemos já muito aqui no Full Cycle que entidade requer uma identidade porque nós vamos querer diferenciar aquilo de outros. E se eu faço uma comparação de uma coisa com a outra, a gente apenas tem que fazer a comparação com a identidade. Então, aquilo se difere dos outros pela sua identidade. Vamos pensar no caso de um vídeo ou um banner ou qualquer um desses uploads. Eu fiz o armazenamento dele ali. Na hora que eu fizer um novo upload, porque eu vou poder fazer isso, eu vou poder trocar o banner ou trocar o vídeo, surgir uma nova versão de qualquer um desses carinhas aqui, a gente tem que manter uma identidade para o vídeo ou para o banner e só atualizar ali o arquivo em si?

**[03:25]** A gente pode até pensar isso, mas o que eu tenho que manter é o vídeo propriamente dito, as informações do conteúdo. Agora, o arquivo, quando ele é substituído, ele vai ser substituído inteiro. Eu faço upload, ele é um novo upload. Apesar que quando você chega lá no sistema operacional e você faz uma substituição de um arquivo, na verdade, aquele arquivo anterior está sendo apagado e aquele arquivo novo está sendo jogado por cima. Então, é um novo arquivo. E também não tem por que a gente manter uma identidade para poder rastrear outras informações que vão se modificar ao longo do tempo. A gente vai substituir ali o upload e substitui inteiro.

**[04:13]** Então, isso já nos diz que é um objeto de valor. Essa é a primeira análise que a gente pode fazer para qualquer substantivo, que normalmente são substantivos que vão acabar virando um desses dois aqui. Essa é a análise que precisa ser feita a princípio. Outras informações vão precisar ser rastreadas ao longo do tempo pela entidade? Não, a gente vai sempre renovar, vai ser um novo objeto, um novo armazenamento. E o antigo, a gente pode até querer manter ele lá, mas se eu fizer uma comparação de um vídeo ou de um banner com outro vídeo ou com outro banner para poder ver se é igual.

**[05:00]** Vamos pensar que vídeo ou banner vão ter ali nome e local de armazenamento. Talvez não seria uma boa comparação lidar com esses dois campos, mas eu poderia lidar com o checksum, que é muito comum, inclusive para a gente poder ter segurança de saber que a gente está baixando um arquivo ou um programa confiável. Você chega em uma página qualquer, você está baixando um programa, normalmente isso é muito comum no Linux. Você vai ter o checksum lá, você consegue chegar no seu Linux e ver se o que você baixou é aquele checksum, que é um hash referente àquele arquivo. Não necessariamente que a gente precise trabalhar com isso aqui nessa aplicação, mas se eu precisasse fazer uma comparação, o checksum poderia estar dentro do meu objeto de valor.

**[05:55]** Então, basicamente, o que a gente vai precisar para imagens? Vamos pegar aqui imagens. Vou precisar do nome da imagem e do local de armazenamento. Vou colocar aqui tudo em inglês. É isso, não preciso de mais nada. A imagem não tem nenhum pré-processamento ou algo do tipo. Inclusive o location aqui eu coloquei errado. Para o caso dos arquivos de vídeo, que são o trailer e o próprio vídeo, aí a ideia já é um pouquinho diferente, porque vamos pensar que a gente precisa das mesmas coisas daqui de cima, nome, local de armazenamento, mas o vídeo vai ter um processamento num outro microserviço.

**[06:45]** Então, a princípio, ele vai ter o local de armazenamento que armazenamos, ele foi recebido ali via upload e nós armazenamos lá no Google Cloud Storage. Então, a gente pode chamar assim de raw location. Mas ele vai ser enviado lá para o microserviço de encoder, que vai codificar esse MP4, vai transformar ele, põe o mpeg e dash. Então, nós poderíamos chamar de encoded location. Eu preciso saber o arquivo original, onde que ele está, e o encoded location, onde que ele está disponível, tá? Mas eu preciso também fazer aqui um controle do status desse processamento, porque vamos imaginar aqui que eu até já tenha um vídeo no momento, um trailer ou um vídeo principal, aí eu fiz um novo upload.

**[07:53]** Então, isso aqui vai ser atualizado, isso aqui vai ter um novo valor, e o status vai para, poderia, pendente ainda não, mas estaria processando, por exemplo. E aí, quando nós recebêssemos a resposta do outro microserviço, isso aqui seria um completed, um done ou qualquer coisa desse tipo. Então, aqui a gente já tem a noção dos dados que precisam ser armazenados. A princípio, eu não tenho nenhuma necessidade de ter uma identidade para ele. Aqui, tanto num quanto no outro, quanto numa imagem quanto no vídeo, eu poderia ter esse checksum, se eu quisesse fazer, de fato, uma verificação se o arquivo é igual.

**[08:48]** Mas a gente lembra do princípio do objeto de valor, que para poder validar se um objeto de valor é igual ao outro, eu comparo todas as propriedades. E por que eu vou querer fazer isso? Porque às vezes a gente está lidando com alguma regra de negócio dentro da camada de aplicação, ou às vezes lidando com eventos que a gente vai ver daqui a pouco, e aí essa comparação vai ser importante por vários motivos. Então, aqui a gente tem esse cenário. Dessas informações armazenadas, elas não vão precisar dessa identidade. E agora, como que a gente vai criar esse objeto de valor? O que eu já quero deixar claro aqui para a gente poder finalizar a aula é que o que eu já vou apresentar aqui vai ser uma modelagem que eu refinei, mas eu não tive a resposta correta logo de cara.

**[09:47]** Eu quero deixar isso bem claro. Nem se a gente entregasse isso para o Evans, para o Vernon, eles também não teriam as respostas completas. No livro do próprio Evans, ele diz que uma modelagem boa é resultado de uma maturidade de conhecimento do domínio. Então, muitas vezes, o que a gente tem que fazer é mais entrevistas com domênio expert, mais POCs, mais provas de conceito, porque eu tenho aqui esse primeiro cenário, o que eu poderia fazer a princípio? Vamos criar esses objetos de valores, vamos criar alguns testes, fazendo aqui a relação deles com o próprio agregado de vídeo, e vamos fazer algumas coisas na camada de aplicação.

**[10:39]** E aí, a partir disso, você já vai ter o feeling, você vai ter ali o termômetro, se isso está legal, se isso está atendendo, e depois você volta e vai conversando lá com o domínio expert e vai refinando esse domínio. Aqui a gente não tem o domínio expert, porque nós já temos os requisitos da nossa aplicação e é um curso. Mas o que eu já quero deixar claro é que eu fiz as minhas primeiras modelagens, fiz a integração com o vídeo, inclusive já tinha feito até essa integração com outro microserviço lá de codificação, e aí eu vi vários detalhes e eu fiz esse refinamento. Então, eu já falei isso aqui no curso, o Wesley também já falou isso lá no Domain Dream Design, não existe esse cenário perfeito, e essas modelagens vão tender a ficar boas quando você for fazendo várias.

**[11:36]** Você vai ganhando experiência com isso. Mesmo que você pegue um domínio que você não tem experiência, com a experiência de coisas que você já modelou, você já sabe meio caminhos para poder trilhar e ver se essa modelagem está ficando bacana. Então, pessoal, show de bola, a gente já entendeu aqui essa ideia e a gente vai modelar juntos aqui essas imagens e esses vídeos. Então, vamos continuar essa saga. É isso aí e até a próxima.

---

← [Criando objeto de valor para Rating do video](../m19-video-entidade/f344-m19-a03-criando-objeto-de-valor-para-rating-do-video.md) · [Criando objeto de valor para abstrair upload das imagens](../m19-video-entidade/f344-m19-a05-criando-objeto-de-valor-para-abstrair-upload-das.md) →
