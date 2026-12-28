---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Entidade"
aula: 5
titulo: "Criando objeto de valor para abstrair upload das imagens"
duracao: "05:36"
status: transcrita
conteudo_id: 11966
video_id: "d361b356-78aa-47ab-9dbe-f45df928de69"
temas: []
---

# Criando objeto de valor para abstrair upload das imagens

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Entidade](f344-m19-video-entidade.md)

← [Sobre criação de objeto de valores para os uploads](../m19-video-entidade/f344-m19-a04-sobre-criacao-de-objeto-de-valores-para-os-uploads.md) · [Criando objeto de valor para banner do video](../m19-video-entidade/f344-m19-a06-criando-objeto-de-valor-para-banner-do-video.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos aqui no nosso CodeFlips, nosso time do catálogo. Na última aula, nós discutimos muito sobre como modelar aqueles uploads, se vai ser com entidade, com objeto de valores. Discutimos perguntas que têm que ser feitas para a gente poder chegar a essa conclusão. Nós vimos ali que não há motivo para poder ter uma identidade para o upload. Quando nós vamos alterar aquele upload, ele vai ser um novo upload. Eu não altero o upload existente. Então, nós vamos começar nessa aula criando a abstração para o upload de imagem. Porque a gente poderia criar direto para as três imagens do vídeo, mas nós podemos extrair o comportamento comum. Vai ser bem simples e isso vai poder ser reusado para outras coisas na nossa aplicação.

**[00:50]** A modelagem vai ficar bem interessante. Então, vamos lá. Como vai ser essa modelagem abstrata? Lembrando que eu cheguei a essa modelagem fazendo refinamento, eu fiz uma primeira implementação, fui testando, fui ajustando até chegar num ponto que eu fiquei satisfeito. Não pense que você vai chegar nisso perfeito, porque isso você faz com o conhecimento mais apurado do seu domínio. Então, nós vamos criar aqui dentro de Shared, como vai ser abstrato, um ImageMedia. Vou dar um nome para ele de ImageMedia.vo.ts que vai ficar um bom nome para a gente fazer trabalhar.

**[01:36]** Então, vai ser uma classe abstrata. Não vou instanciar isso diretamente. Todo mundo que quiser trabalhar com o upload de imagem vai se estender desse cara. Ele vai ser um objeto de valor, como a gente já está acostumado, e nós vamos ter aqui um read-only nome, que vai ser uma string, e qual que é o local que nós queremos armazenar, o location. Ah, mas a gente vai armazenar lá no Google Cloud Storage, tem que ter alguma preocupação aqui? Não, não tem. O location vai ser a pasta, independente se vai ser no S3, no Google Cloud Storage, se vai ser armazenamento local, sei lá, vai ser um //medias, //xpto, //xpto2.

**[02:24]** Esse aqui vai ser o location. O name vai ser o próprio nome do arquivo. Então, no construtor, eu quero aceitar aqui o nome e o location como um objeto, para poder ficar fácil de trabalhar. E eu coloco essas duas informações em cada uma das propriedades. Vai ficar bem mais fácil. E aqui eu tenho que tirar esse string, porque aqui a tipagem é nesse segundo objeto. Aí nós precisamos colocar métodos aqui, como um getURL. Dá até para fazer um getURL, um destination URL, que vai ser o location mais o nome.

**[03:12]** Posso colocar um toJSON, isso aqui pode até ajudar em testes. Aí eu retorno aqui o objeto, que retorna as duas informações. Poderia até colocar o URL ali, né? Mas pronto. Então, é isso que a gente precisa para poder armazenar a imagem. E a questão de validação? O problema de validação para esse caso aqui, é como eu vou definir uma informação para que o filho defina lá, por exemplo, o tamanho máximo do arquivo é tal. O MIMETYPE também, que vai ser outra informação que a gente vai trabalhar, é SPTO. Então vamos colocar que seja 1MB de tamanho e o MIMETYPE seja um image.png.

**[04:10]** Como a gente vai trabalhar com o header e fazer a criação do objeto de valor via método estático, não tem como a gente trabalhar aqui com um abstract stacked method, não tem isso ainda no TypeScript, para poder forçar o filho a trabalhar de forma estática. Então, a não ser que eu criasse aqui uma validação estática que o filho pudesse utilizar, até poderia ser, mas se a gente vai acabar criando um serviço externo de validação que vai cuidar disso para a gente, aí nós vamos ter várias possibilidades.

**[04:58]** Então eu não quero colocar validação dentro desse objeto de valor, a princípio não, e nem outras informações. Eu quero deixar ele básico dessa forma que ele está aqui. Então, é claro que eu posso testar isso aqui, mas está bem óbvio como que seriam os testes. Então na próxima aula nós vamos criar os objetos de valores referentes ao vídeo que vão ter as informações do payload das imagens. Então vamos seguir a nossa saga, é isso aí e até a próxima.

---

← [Sobre criação de objeto de valores para os uploads](../m19-video-entidade/f344-m19-a04-sobre-criacao-de-objeto-de-valores-para-os-uploads.md) · [Criando objeto de valor para banner do video](../m19-video-entidade/f344-m19-a06-criando-objeto-de-valor-para-banner-do-video.md) →
