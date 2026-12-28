---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Entidade"
aula: 9
titulo: "Implementando objetos de valores para trailer e video"
duracao: "12:17"
status: transcrita
conteudo_id: 11970
video_id: "5a9f30b4-f272-4b8f-bdb5-9c8839155f3d"
temas: []
---

# Implementando objetos de valores para trailer e video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Entidade](f344-m19-video-entidade.md)

← [Criando objeto de valor para abstrair arquivos audio visuais](../m19-video-entidade/f344-m19-a08-criando-objeto-de-valor-para-abstrair-arquivos.md) · [Implementação do serviço de validação do video](../m19-video-entidade/f344-m19-a10-implementacao-do-servico-de-validacao-do-video.md) →

## Transcrição

**[00:00]** Salve data, beleza? Conte a nossa saga aqui no nosso CodeFix, assistindo o catálogo. Na última aula, nós criamos ali o objeto de valor para poder contemplar essa parte audiovisual da nossa aplicação. É uma abstração que vai servir para qualquer tipo de armazenamento de arquivo audiovisual, tanto o áudio quanto o vídeo. Nós temos o trailer e o vídeo, mas daqui a pouco podem surgir até shorts, stories, sei lá, qualquer coisa assim que a gente pode ter na nossa plataforma de audiovisual. Então, já é um formato que não... Esses feelings que são interessantes. Você já vê ali que já tem dois tipos de arquivos audiovisuais. Então, eu já vou criar aqui uma abstração que já vai servir para os próximos que a gente tenha que criar.

**[00:50]** Veja que no Domain Dream Design não existe uma dica necessariamente para criar um objeto de valor abstrato. Esse conhecimento, essa experiência, ela vem mais com o seu conhecimento da própria orientação a objetos. Então, por isso que é importante conhecer a orientação a objetos, se você está trabalhando com ela, para poder fazer também uma boa bandelagem com o DDD. Então, bora criar os nossos dois tipos aqui de objetos de valores do vídeo. Então, vamos começar pelo trailer. Então, vou ter um trailer.vo.ts. A gente vai exportar o trailer. Extends, áudio, vídeo, mídia. A gente não fez, tanto para o banner, quanto para as imagens ali, o maxsize e o mimetype.

**[01:40]** Então, a gente vai fazer a mesma coisa aqui. Porém, aqui no caso do trailer, dois megas. Dois megas. Vou colocar aqui no trailer. Pode ter 500. Está bom, né? 500 megas. E a gente só vai aceitar aqui o mimetype, que é o vídeo barra MP4. Todos esses formatos, eles já são padronizados. Beleza. Tá. Então, vamos pensar aqui na criação desse trailer, porque no construtor, eu consigo fazer ali a criação de forma básica, passando todas as informações, mas eu tenho que pensar agora no uso desse objeto de valor no dia a dia.

**[02:37]** Como que a gente vai usar esse cara? Acabei de receber o novo upload. Depois a gente vai conversar como que isso foi ser feito ali nos use cases, mas acabei de receber um novo upload. Então, eu vou acabar de criar um trailer que está pendente, né? Vou criar um trailer que já está concluído. Então, vamos criar aqui uma factory method que eu recebo um nome e o hallocation. Eu botei em coded location. Isso vai ser feito depois. Então, eu posso fazer um new trailer dessa forma. E aqui eu passo o áudio, vídeo, mídia, status.pending. Está pendente, né? Não são as três informações que são obrigatórias.

**[03:27]** O encoded location vai acabar sendo nulo. Tá. Aí eu vou ter um próximo estágio que seria o processado. Agora, o processado eu não vou criar com uma factory method, porque eu não geraria esse processado de um estado inicial, mas de um estado que está pendente. Então, ele vai ser um método pertencente ao objeto de valor. E aqui eu tenho que tomar cuidado, porque lembre-se que o objeto de valor é imutável, livre de efeitos colaterais. Então, eu não tenho operações para mudar esse objeto de valor e, sim, criar um novo.

**[04:15]** Então, a gente faz aqui como o próprio compiler está sabendo o domênio do Rio & Design também. Então, eu passo um new trailer. Eu vou gerar um novo trailer. Eu posso reaproveitar as informações existentes sem problema nenhum. Então, aqui eu vou passar o nome, o raw location e passo o status agora que é processando. Então, processar, ele me devolve o novo objeto de valor. E eu tenho o completed. Agora, o complete, na verdade, o completed é o status, a operação é complete. Eu preciso... Então, o compiler te entendeu.

**[05:01]** Eu preciso do encoded location. Então, eu gero um novo objeto de valor, um novo valor, um novo objeto, passando o encoded location. Beleza. E eu posso ter um fail também. Então, tem um fail aqui. A gente retorna as informações passando a falha que aconteceu. Por questão de praxe aqui, se eu quisesse falar encoded location é igual a encoded location, não tem problema. Agora aqui, ele vai falar o quê? Que é...

**[05:47]** Eu não tenho string ou no. A gente usa a assertion no. Aqui a gente usa a assertion no só pra ele não chiar. E aqui também. Utilizou a assertion no. Se eu quisesse colocar mais um campo aqui do motivo da falha, também não teria problema nenhum. Mas isso aí estaria nos logs. Mas por que eu estou copiando esse cara? Porque eu posso ter perdido um trailer anterior que estava tudo ok, mas eu fui subir um novo.

**[06:33]** Então, ele acaba armazenando o encoded location anterior. A gente pode criar e armazenar o anterior só pra poder ter o registro disso ali. Então, apenas por isso que eu tomei essa decisão. Beleza. Aí, nós vamos ter aquele... createFromFile como foi criado. Eu vou até pegar o do banner. A gente vai ver que vai ser idêntico. Vou copiar pra cá. Então, vai ser mais um método. Factory.

**[07:21]** Vou colocar ele aqui, em destaque. E a gente vai entender o porquê. Então, aqui eu importo o videoId. MediaFileValidator. Aí, aqui, envolve o trailer. O idê, eu não importei. E aqui, é trailer. Agora, vem aqui o rawLocation. Aqui vai ser o rawLocation. Em que eu quero armazenar aqui... vídeos. Vou colocar um barra vídeos no final. O que está faltando?

**[08:06]** Qual a informação? Que é o status. Veja só. Se eu estou criando de um arquivo, estou criando ele de forma pendente. Então, eu posso usar... o método estático que está abaixo. Então, eu estou usando o CleanCode aqui. Se eu estou usando o método, ele fica logo abaixo. Então, tem o meu novo nome. Show de bola. E eu poderia até... fazer aqui uma mudança no nome. Colocando assim. Eu quero pegar o videoId.id. Traço o nome. Porque vai ter como se fosse um prefixo. Acho que vai ficar interessante.

**[08:52]** Então, eu vou ter aqui o videoId. Traço lá o 64 characters. Na verdade, .png não. .mp4, né? Que é o nome do arquivo aqui, raw. Show de bola. Então, está aqui o nosso objeto de valor. Nós temos aqui 75 linhas. Os métodos pequenos. E já um reaproveitamento de código que a gente vê como fica interessante. Agora, eu posso criar o vídeo. Então, eu vou ter... Como é que eu vou chamar esse cara? Eu vou chamar ele de VideoMedia. Para não confundir com agregado. Tem que tomar esse cuidado.

**[09:38]** Senão vai ficar estranho. Então, aqui onde está Trailer, a gente muda para VideoMedia. Aí, eu poderia colocar aqui que o vídeo mesmo pode ter... Multiplico vezes 1024, que eu tenho gigas. Vezes... 50, vai. Está bom? 50 gigas. E o restante vai ser igual. O mesmo padrão. Show de bola. Aí, ficou fácil agora no agregado de vídeo, porque eu vou ter o Trailer.

**[10:33]** E o VideoMedia. Porém, o VideoMedia, eu coloco ele como vídeo mesmo. Aí é que a implementação... A escolha é mais difícil aqui. Vou colocar ele como vídeo só. Então, ele não é obrigatório. Na verdade, aqui é VideoMedia. Está vendo que eu já ia errar? Por isso que é bom um nome diferente. Então, aqui também é a mesma coisa. E aqui, o mesmo padrão. Eu não preciso ter o Trailer a princípio. Eu não preciso ter o vídeo. O vídeo vai aqui embaixo. E a gente acaba vendo como que é a manutenção de um Domain Dream Designer.

**[11:18]** Você vai ali, vai mexendo nas coisas, as camadas acabam ficando separadas. Então, vamos colocar aqui o Trailer to JSON e o vídeo to JSON. Já tem aí o método para poder fazer a conversão. E pronto, pessoal. Finalizamos aqui, então, todos os campos. Olha só o tamanzinho do agregado, né? O agregado já tem bastante campos, mas apesar que grande parte das linhas acaba sendo aí o JSON e a declaração aqui das tipagens. Ele nem é tão grande assim, mas ele já tem alguns dados. A gente tem uma variedade maior de dados para que a gente possa trabalhar. Maravilha. Então, feito isso aqui, agora resta o Validate e também tem o Test Data Builder, que tem que criar dele, mais os testes do próprio agregado.

**[12:10]** A gente faz isso aí nas próximas aulas para a gente poder fechar o agregado. Então, vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [Criando objeto de valor para abstrair arquivos audio visuais](../m19-video-entidade/f344-m19-a08-criando-objeto-de-valor-para-abstrair-arquivos.md) · [Implementação do serviço de validação do video](../m19-video-entidade/f344-m19-a10-implementacao-do-servico-de-validacao-do-video.md) →
