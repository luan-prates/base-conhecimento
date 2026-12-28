---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de video"
aula: 4
titulo: "Testes integrados do endpoint de criação de draft de video"
duracao: "07:19"
status: transcrita
conteudo_id: 10246
video_id: "3accbf1b-7195-4f98-b5af-0213d3eb2b36"
temas: []
---

# Testes integrados do endpoint de criação de draft de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de video](f330-m29-api-de-video.md)

← [Implementando o endpoint de criação de video full](../m29-api-de-video/f330-m29-a03-implementando-o-endpoint-de-criacao-de-video-full.md) · [Implementando o endpoint de criação de draft de video](../m29-api-de-video/f330-m29-a05-implementando-o-endpoint-de-criacao-de-draft-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje, galera, a gente vai criar o TDD, um teste unitário, para cobrir o método createPartial, que a gente vai disponibilizar. Estou chamando de createPartial, mas na verdade é cadastrar um vídeo sem os resources, então cadastrar apenas as informações básicas do vídeo. Então bora lá. Nas últimas aulas, a gente andou criando esse createFull, que é uma baita rota que cria com todos os parâmetros, inclusive os arquivos. E como eu falei, é uma rota meio impraticável, esse tipo de coisa não existe muito assim no ambiente corporativo, pelo menos não nos de alta performance, eu criei para vocês verem e porque já estava assim nos outros projetos, mas a gente vai criar o individual agora e os patches individuais, que é a estratégia que de fato é usada no ambiente corporativo. Então, bora lá, public void given a stdcommand, when calls createPartial should return id. Beleza, agora é um teste do Jupyter, então bora lá, given, when, then.

**[01:42]** Vamos fazer o seguinte, vamos copiar um pouco dessa estrutura aqui de cima para facilitar, que a gente vai acabar usando a mesma coisa aqui. Beleza, depois a gente pega isso e vamos trabalhar com isso aqui. A gente já gerou o id ali em cima, então recapitulando, temos o id, title, description, launch year, duration, open, publishing, categories, genres e members. Beleza, então, createVideoRequest, não temos ainda, então, createVideoRequest, a gente vai criar esse pojo na próxima aula de implementação, finalvar a request, new createVideoRequest, a gente vai passar aqui basicamente tudo. Então, expected title, expected description, expected duration, expected launch year, e é claro, o launch year está com o year e o duration está com o time. Então, aqui a gente vai usar só o value do launch year, expected opened, expected published, expected rating, que é só o name e o duration, expected members, expected categories, expected genres. Beleza, isso aqui é tudo que a gente vai passar para lá.

**[03:25]** Vamos usar o mesmo mock que está aqui. Cadê? Aqui não tem muito que ver. Beleza. E agora a gente vem para o when. O when não vai ser isso aqui, vai ser diferente, essa parte aqui, a gente até pode copiar porque essa parte aqui vai ser muito parecida mesmo, vou deixá-la aqui embaixo, e a request, vamos mudar isso aqui para a command, e a request a gente vai criar aqui agora, final var, e request, mock, mvc, request builders, ponto, post, barra, vídeos, vamos fazer o import static aqui dele, então, alt, enter, import static, ponto, accept, media type, content, json, var, json, beleza, content type, mesma coisa, e content, que é basicamente write value as string ou as byte, tanto faz.

**[04:59]** Então vamos colocar aqui as string, que é o nosso querido command. Beleza, claro, ele vai estar quebrando, porque o command ainda não existe nessa classe, quando a gente criar ela na próxima aula vai funcionar, aqui é o tdd, perform, ele lança um exception, beleza, então a gente espera que retorne aqui o location, o content type e o identificador, show de bola, e agora perform, beleza, e agora a gente adiciona as nossas queridas validações, então vamos pegar aqui de cima, argument capture, vamos fazer da mesma forma, vou colar aqui embaixo, argument capture, create video command, para o create video use case, tá bom, e agora aqui expected video, original file name e command, tá, aqui a gente vai mudar, estou segurando alt para baixo, agora ctrl shift para excluir esses caras, a gente vai mudar esse cara para isEmpty, e aqui assert true, todos esses aqui serão assert true, show de bola, então esses caras aqui vão estar vazios porque a gente não passou para eles, perfeito, beleza, é isso, então vamos rodar aqui o nosso testezinho,

**[06:48]** ele vai quebrar porque a gente ainda não tem a implementação, e em sequência na próxima aula a gente faz a implementação do create partial, aí eu já vou até ensinar uma coisa nova para vocês, que é como diferenciar chamadas para cair em métodos da controller diferentes, com base numa mesma rota, a gente só vai mudar o content type, então é isso aí, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Implementando o endpoint de criação de video full](../m29-api-de-video/f330-m29-a03-implementando-o-endpoint-de-criacao-de-video-full.md) · [Implementando o endpoint de criação de draft de video](../m29-api-de-video/f330-m29-a05-implementando-o-endpoint-de-criacao-de-draft-de.md) →
