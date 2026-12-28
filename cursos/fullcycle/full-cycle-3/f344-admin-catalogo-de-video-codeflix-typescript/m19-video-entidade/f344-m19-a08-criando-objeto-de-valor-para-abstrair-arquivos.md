---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Entidade"
aula: 8
titulo: "Criando objeto de valor para abstrair arquivos audio visuais"
duracao: "07:07"
status: transcrita
conteudo_id: 11969
video_id: "dc9abc4d-3cad-4404-8933-7c6d197e6950"
temas: []
---

# Criando objeto de valor para abstrair arquivos audio visuais

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Entidade](f344-m19-video-entidade.md)

← [Terminando outros objetos de valores para as imagens do vídeo](../m19-video-entidade/f344-m19-a07-terminando-outros-objetos-de-valores-para-as.md) · [Implementando objetos de valores para trailer e video](../m19-video-entidade/f344-m19-a09-implementando-objetos-de-valores-para-trailer-e.md) →

## Transcrição

**[00:00]** Salve das belezas! Continuamos a falar aqui do nosso CodeFlix, nosso gemido do catálogo. Agora depois da gente consolidar objetos de valores ali para as imagens, fica mais fácil para poder trabalhar com o vídeo. Então, bora aqui para o VS Code, que nós vamos usar a mesma base do ImageMedia. E eu quero criar um tipo abstrato que vai contemplar o vídeo, mas também, às vezes, a gente pode ter um podcast, somente áudio, na plataforma. Então, eu quero contemplar, escrevendo certo, claro, como é que a gente poderia chamar de áudio, vídeo, mídia, que contempla os dois. Então, aqui, áudio, vídeo, mídia, que é um áudio visual, que a gente quer contemplar. Nós vamos precisar do nome e da localização, porém, a localização, como nós já conversamos aqui, tem registrado no README. Cadê o README?

**[01:10]** Nós vamos ter a localização que está ali, o arquivo original e o encoded. Então, aqui eu vou chamar de raw location e eu quero acrescentar mais um, que é o encoded location, que é o codificado. Então, aqui a gente vai ter o mp4, pegando o caso dos vídeos, e aqui vai ser o mpeg-. O mpeg-, acho que a gente já falou em algumas partes aqui do curso, a gente vai ter o .mpd, mas, na verdade, ele não vai apontar para um arquivo específico. A gente vai ter dentro desse, junto com esse mpd, um monte de fragmentos. O mp4 é fragmentado nesse formato aqui. E aí, eu posso ter centenas de mpds, a gente chama de segs, os segmentos, e aí, quando o vídeo vai sendo carregado, os segmentos vão sendo baixados, os players que já tem suporte ao mpeg-, já fazem todo esse trabalho. A gente aponta ali o mpd, vai ter uma pasta onde vai estar essa centena de segs, ele vai baixando e tudo mais, e aí nós podemos implementar uma DRM da vida, que é esse sistema anti-perotaria, que é usado por Netflix, por Amazon, Disney+, enfim, Spotify. Então, tá aqui. Mas, uma outra

**[02:50]** coisa que a gente vai criar aqui também, vai ser o status, porque, como eu vou codificar, eu quero saber o que que tá acontecendo, em que estágio que ele tá. Então, aqui em cima, eu vou exportar um audio, vídeo, mídia e status, e a gente vai trabalhar com alguns status. Então, eu quero colocar, pendente, que vai ser o string pendente. Ele pode estar processando completed, que eu acho que vai ficar melhor, e o failed. Então, quando eu acabei de criar esse objeto de valor que, pela primeira vez, ele tá pendente, ele pode mudar para o status de processado, depois ele vai estar completed ou failed. Então, esse status aqui vai ser do tipo do nosso enum. E esse status, principalmente, que vai servir como regra. Agora vai ficando mais claro pra gente, servindo como regra pra falar se o nosso conteúdo está publicado ou não. A gente vai saber a partir disso aqui. Então, nós vamos olhar os status, tanto do trailer, quanto do vídeo principal. Beleza. Então, agora a que muda no construtor, que eu tenho a location, o encoded location e o status. Aí eu tenho essas duas

**[04:31]** informações aqui também. Aqui eu já coloco o tipo do enum. O encoded location, eu não posso esquecer disso, porque quando eu estou criando esse objeto de valor, não tem o encoded location, então ele pode ser nu. Ele não vai ser obrigatório. Então, vamos hidratar as nossas propriedades aqui. Caso eu não tenha aqui o encoded location, posso usar o NuCode. E tem o status. E o construtor vai servir para que a gente possa pegar lá do banco de dados e hidratar. Nós vamos ter outros métodos para poder facilitar o manuseio aqui das informações. Aqui o que ele tem?

**[05:20]** A URL, na verdade, vai ser o raw location, vai ser uma informação que ela vai estar aqui para poder registrar no nosso microserviço, mas vai ser uma informação que nos microserviços 2 que ela vai acabar sendo utilizada. Então, o endereço, na verdade, que eu quero pegar aqui é o arquivo original. Eu poderia, talvez, até colocar a URL. Beleza. Agora, vamos colocar aqui o 2JSON, que vai facilitar lá para o nosso agregado. Então, isso aqui já dá o esqueleto, vai ficar bem simples para poder fazer lá o trailer. E o vídeo, então, é a estrutura do ImageMedia, mais esse controle do status aqui com o encoded location. Objeto de valor bem simples, na verdade, mas ele não vai ter o controle de como fazer essa transição para o status, mas ele já vai deixar aqui prontinho para poder forçar com que todo objeto de valor já tenha o seu status e ele decide ali como ele vai fazer a transição entre esses dois estágios aqui. Então, pessoal, vamos seguir na nossa saga. Na próxima aula nós vamos criar os dois

**[07:03]** objetos de valores. É isso aí e até a próxima.

---

← [Terminando outros objetos de valores para as imagens do vídeo](../m19-video-entidade/f344-m19-a07-terminando-outros-objetos-de-valores-para-as.md) · [Implementando objetos de valores para trailer e video](../m19-video-entidade/f344-m19-a09-implementando-objetos-de-valores-para-trailer-e.md) →
