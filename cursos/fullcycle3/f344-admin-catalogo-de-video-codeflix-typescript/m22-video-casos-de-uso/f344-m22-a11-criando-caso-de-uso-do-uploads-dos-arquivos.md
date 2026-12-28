---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Casos de Uso"
aula: 11
titulo: "Criando caso de uso do uploads dos arquivos audiovisuais"
duracao: "08:58"
status: transcrita
conteudo_id: 12150
video_id: "8ce9cdd2-88a2-478e-8bfd-3739afba58c1"
temas: []
---

# Criando caso de uso do uploads dos arquivos audiovisuais

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Casos de Uso](f344-m22-video-casos-de-uso.md)

← [Teste de integração do serviço do Google Cloud Storage](../m22-video-casos-de-uso/f344-m22-a10-teste-de-integracao-do-servico-do-google-cloud.md) · [Criando caso de uso para terminar processamento dos videos](../m22-video-casos-de-uso/f344-m22-a12-criando-caso-de-uso-para-terminar-processamento.md) →

## Transcrição

**[00:00]** Salve, nerds! Beleza? Continuando a nossa saga aqui no nosso CodeFix, assistindo o catálogo. Agora que a gente já tem o nosso Google Cloud Storage aí pronto, viu ali como é fácil implementar, né? Uma vez tendo a nossa interface, a nossa necessidade também é apenas armazenar e fazer o download. Agora nós vamos implementar o caso de uso, que vai fazer o upload dos arquivos audiovisuais, ou seja, do vídeo-mídia, e do trailer. Inclusive o caso de uso, ele é muito parecido com o da imagem, né? Então não tem nem porque a gente fazer a criação dele do zero. Eu já coloquei ele aqui pra gente poder discutir e ver nessa aula.

**[00:48]** Então eu chamei de upload audio-vídeo-mídias use case. Ele tá junto aqui com o das imagens. Eu preciso do Unit of Work, pra fazer o save lá com o repositório eu preciso garantir que tudo OK. O vídeo repository e a nossa interface de armazenamento. Então recebo o input, verifico se o vídeo não existe. Not found error. Caso contrário, a gente tem um mapa com todos os vídeos. É o mesmo código. O mesmo código. Olha só, é o mesmo código.

**[01:34]** E aqui vem discussões, pode vir dúvidas. Ah, peraí, eu deveria criar um use case pra cada tipo de arquivo? Seria uma pergunta muito válida. Talvez eu poderia colocar... Quando a gente olha pros dois casos de uso de imagem e de vídeo, é até igual. Então eu poderia colocar tudo num só? Porque tem código que a gente considera duplicado? Ah, e mais uma vez eu lembro o que o Uncle Bob fala no Clean Architecture. Ele demonstra dois tipos de duplicação. Eu já falei disso aqui no curso. Nós temos a duplicação... Intencional. Que é essa justamente que a gente tá querendo fazer.

**[02:22]** E a... Vamos colocar... É coincidência, né? Ela é... Eu esqueci o nome agora. Intencional e Acidental. Pegando... Esse caso de uso de usuário. Nós dividimos esses uploads em duas categorias. Mesmo que... O código esteja idêntico. A tendência é que ao longo do tempo esses casos de uso vão ficando diferentes. Porque as necessidades são diferentes. A gente tá lidando, numa parte, com os uploads das imagens. No outro, são arquivos audiovisuais.

**[03:07]** Então, como o Uncle Bob fala, eles têm uma coincidência, eles têm uma duplicação temporal. Como são dois casos de uso com intenções diferentes, à medida que eles sigam caminhos diferentes. A ideia é essa. Então, a não ser que a gente esteja fazendo aqui uma duplicação de coisas que poderiam estar abstraídas numa outra classe, num outro serviço, a gente só tá usando coisas de outros lugares para poder coordenar a regra de negócio. Então, essa separação aqui, ela já atende no momento. Se a gente tivesse esses uploads com regras muito distintas, aí sim eu poderia criar um caso de uso aqui para cada um, para justamente fazer essa segregação e melhorar a legibilidade e também a refatoração do código.

**[03:58]** Porque se eles têm necessidades distintas e estivessem num caso de uso só, vai acontecer um caso que, por causa de algum arquivo, vou ter que fazer uma refatoração e pode quebrar a do outro. Por isso que a gente está fazendo os casos de uso que têm apenas uma necessidade. Então, aqui a gente faz a criação do objeto de valor do trailer ou do vídeo mídia, passando ali o vídeo, é a mesma coisa da imagem, os dados dos arquivos ali, se tem um erro, ele vai fazer um Ant Validation Error, e depois faz o Storage. A diferença é que o ID, que vai ser ali o URL de armazenamento, vai ser o How URL. A gente fez essa diferença para o Audio, Vídeo e Mídia. Porque tem o How URL, eu poderia ter aqui a URL do Location também.

**[04:50]** Então, para deixar isso bem claro. Ok, então aqui na verdade eu poderia até inverter isso aqui, colocar o Storage depois de executar o Replace Trailer ou Replace Vídeo, se for a instância, se qualquer um deles vai fazer ali o Replace, beleza né. E aí eu faço o Ionity of Work e não retorno nada, porque não tem nenhuma outra informação aqui para poder retornar, se eu precisar fazer alguma captura nova, aquela situação lá de Exhaust AKS, eu uso o caso de uso de Get para poder capturar a informação do vídeo. Beleza, então está aqui o meu caso de uso, vamos dar uma olhada no Input, o Input também é idêntico, com a diferença que aqui em cima, eu até coloquei o estilo literal aqui né, deixa eu passar aqui o Field, aqui o estilo literal, então eu tenho o Vídeo ID, se é Trailer ou se é Vídeo no Field e os dados do File Media Input, então ele serviu tanto para imagem quanto para vídeo, não tem que criar algo genérico, ele tem que atender as duas necessidades.

**[06:02]** A gente vê aqui que eu posso reaproveitar coisas de DTOs também, aí tem a classe aqui que eu posso utilizar o ValidateSync, que é a mesma coisa que a gente já viu sendo passada para cá, beleza. Então é a mesma coisa que a gente viu lá. Vamos dar uma brincada agora, eu vou pegar aqui como exemplo o teste do Upload Image Media, que a gente está criando aqui o Storage de forma em memória, que serviu para a gente poder fazer o nosso teste, mas a gente pode fazer aqui a captura do Google Cloud mesmo. Então, a gente pode fazer aqui a cópia dessa parte, aí no teste, o Storage Service aqui embaixo, a gente está verificando, fazendo Spy Only, então vou até deixar aqui como o iStorage, beleza.

**[07:11]** Então aqui, eu vou colar isso, aí voltando aqui para o... deixa eu pegar o Import, está no mesmo padrão, então aqui eu faço o meu Import, pego do Config as credenciais, vou criar aqui o meu serviço, então na verdade o Storage Service, que vai ser o nome da variável que a gente vai criar, vai até Online, então agora a gente vai fazer aqui a nossa execução, lembrando que os testes passaram, então não mudou nada, é o mesmo contrato que a gente já tinha testado, a questão é que os testes aqui podem demorar um pouquinho mais, então seria interessante colocar aqui 10 segundos, que é em milissegundos, e aqui também colocar 10 segundos.

**[08:06]** O que ele está mostrando aqui? Um erro que eu tenho em memória, eu poderia criar aqui uma versão desse teste totalmente de unidade, passando em memória, e a gente já viu isso aí no curso, mas maravilha, só para poder mostrar aqui como que seria o teste, eu poderia replicar esse teste para o pilote do vídeo, que seria basicamente a mesma coisa, só mudaria aqui os dados que eu tenho que passar, que aí tem que ser do MP4 e tudo mais, poderia até testar aqui os erros mais específicos dos arquivos audiovisuais, então show de bola pessoal, fechamos essa parte aqui do caso de uso, na próxima aula a gente vai ter um caso de uso em especial, que vai causar um comportamento interessante aqui no nosso sistema, mas a gente vê isso na próxima aula, então é isso aí e até a próxima.

---

← [Teste de integração do serviço do Google Cloud Storage](../m22-video-casos-de-uso/f344-m22-a10-teste-de-integracao-do-servico-do-google-cloud.md) · [Criando caso de uso para terminar processamento dos videos](../m22-video-casos-de-uso/f344-m22-a12-criando-caso-de-uso-para-terminar-processamento.md) →
