---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração casos de uso vídeos"
aula: 5
titulo: "Testar use case com arquivos"
duracao: "06:26"
status: transcrita
conteudo_id: 8998
video_id: "d453afaf-be9e-49fa-9cf1-ad264b6d3e8e"
temas: []
---

# Testar use case com arquivos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração casos de uso vídeos](f338-m31-testes-de-integracao-casos-de-uso-videos.md)

← [Testar a quantidade de ids no testes](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a04-testar-a-quantidade-de-ids-no-testes.md) · [Usar provider para variar as possibilidades dos testes](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a06-usar-provider-para-variar-as-possibilidades-dos.md) →

## Transcrição

**[00:00]** Agora a gente traz um novo cenário aqui, que é o seguinte, por enquanto a gente simplesmente criou o nosso DTO de entrada e passou o básico, ou seja, as informações que eu realmente preciso passar. Deixa eu abrir aqui o nosso DTO de entrada, que é o nosso Pressed Input Video DTO, nós temos aqui o nosso DTO e passamos apenas as informações que eu realmente preciso passar, as informações obrigatórias. Mas nós temos as informações opcionais, que no caso é a mídia do vídeo, que a gente temos o trailer, a thumbfile, a thumbhalf, e beleza, então como que a gente vai passar esses valores aqui? É importante também entender, lá no último módulo eu falei sobre isso, a questão de vídeos, é importante entender a dinâmica aqui no nosso Use Case, para trabalhar justamente com arquitetura limpa. Eu não posso receber um tipo específico do Laravel, então logo, o que eu vou receber aqui é um array com as informações do vídeo, ou seja, o array mais purista possível, com as informações do vídeo, o nome, o caminho temporário, o tamanho, se tiver algum erro e coisas do tipo.

**[00:56]** Então, a gente tem que trabalhar com essa arquitetura bem limpa, é exatamente esse o ponto que o Uncle Bob prega bem forte no seu livro. Então, o que a gente vai fazer? Vamos começar por esse cara aqui, nosso Video File, então como que a gente vai simular ele? Então eu vou criar um arquivo, aqui com o Laravel, vou criar um arquivo fake, vou transformar esse arquivo para o tipo purista, ou seja, simplesmente eu arrivo as informações deste arquivo, simulando aqui o que vem do controller, porque o controller me dá isso aqui, então eu tenho que passar aqui os dados que vem do controller. Então aqui eu vou criar um File, um Fake File, um Fake File, então aqui eu pego a nossa classe Upload File, bastante atenção para pegar a imagem do namespace correto, vou criar aqui um Fake, vou passar um Create, vou criar um VideoMP4, o segundo parâmetro que eu posso passar aqui é o tamanho, vou criar aqui um tamanho de 1, para ser o menor possível, e o Mimetype, vou chamar aqui de VideoMP4, perfeito, e a gente acabou de criar um VideoFake para a gente.

**[02:01]** Agora o que eu vou fazer? Eu vou converter isso para o tipo mais purista possível, que seria por exemplo isso aqui, eu estou pegando por exemplo o vídeo, estou convertendo para isso, basicamente é isso que eu estou fazendo. Vou criar aqui um File, vai receber, não esqueceria por exemplo que o Largo recebeu, agora estou convertendo, vou ver se ele completa aqui para mim, ó, VideoFile, não completou bem do jeito que eu queria, a gente já tem essa implementação no outro teste, que é o nosso teste que a gente fez lá de verificas, que está fazendo o upload certinho, então aqui eu vou pegar o, é que pegou errado, não vai dar, está tudo errado aqui, VideoFile, eu vou passar o Name, certo, vou passar o Size, vou passar o tipo, e eu vou passar o PF, perfeito.

**[03:13]** Eu sempre confundo esse PF aqui, deixa eu só pegar o nosso outro teste que a gente fez, para garantir que eu estou pegando as informações certinhas. Aqui nós temos o AppService, FileStorage, vou pegar o PF aqui para não ter erro. Sempre confundo isso. Estou pegando o nome, o primeiro temporário, o nome, o tipo e o erro, caso eventualmente tenha. É isso que eu preciso. Nosso File, o projeto é um arquivo, que é um arquivo purista, com as informações do arquivo que é para fazer o upload. Lembrando que, como a gente não está utilizando esse tamanho ainda, ele vai fazer o upload. Por enquanto não tem problema, eu poderia até colocar no final do nosso teste aqui para deletar esses arquivos que ele cria, porque se não toda vez ele fica criando arquivos, criando arquivos, criando arquivos, vai lotar a nossa aplicação até o ponto que estoura a capacidade de disco aqui, ou da memória, enfim.

**[04:10]** Então, por enquanto eu vou deixar assim, mas depois a gente vai criar um stub que vai resolver tudo isso para a gente. Agora eu venho aqui no nosso InputTool e passo o nosso File. Como eu passei o File? Eu vou passar o File, veja que eu passei no caso o VideoFile, mas eu não passei o Trailer. Então o Trailer tem que ser NULL, mas o Vídeo tem que retornar alguma coisa, no caso é um string com o path do vídeo. É o que o nosso UseCase retorna, ele retorna o path onde está armazenado esse vídeo. Aqui, fiz um teste embaixo, então faço um disso. Assert. Posso fazer um Assert NULL? Vamos fazer aqui um Assert Not NULL. NULL. O que não pode ser NULL? O nosso ResponseVideo. Mas, o nosso Trailer, por exemplo, onde eu pego o nosso Response, Trailer, ele tem que ser NULL.

**[05:05]** O que mais tem que ser NULL? Me ajuda com o bilhete aqui, me ajuda, não tem problema. O Banner tem que ser NULL, porque eu não passei na informação de Banner. O BannerFile, o que mais? A ThumbFile e a ThumbHalf. Com todas as outras informações, tem que ser NULL. Mas, se você quiser ver também o que está retornando aqui, você pode dar um Dump nessa variável Response. Vamos para o OutF, vamos usar o espaço de primeira, e passou de primeira. Vamos conferir também aqui dentro do Storage. E como, por enquanto, está fazendo o upload real, provavelmente ele fez o upload de um arquivo aqui. Vamos conferir. Cadê, cadê? Storage. App. Vídeos. No caso, nem foi vídeos, que é aquilo que ele cria com o ID. Então, veja, ele criou aqui com o ID da nossa entidade, o ID do nosso vídeo.

**[05:54]** Está perfeito. Então, veja que a dinâmica funcionou. Eu poderia, inclusive, fazer um outro teste, que embora não é responsável desse cara, que a gente já tem um teste que faz isso, para verificar se esse arquivo realmente existe. E realmente existe. Então, funcionou perfeito. O nosso teste agora, onde eu passo um arquivo de vídeo, ele funcionou perfeito. E a gente poderia até conferir e verificar se retornou string, se é um valor string, mas é. Está tranquilo. Então, deu certinho. É exatamente o que a gente precisa. E bora fazer mais testes. Ou seja, bora testar mais possibilidades.

---

← [Testar a quantidade de ids no testes](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a04-testar-a-quantidade-de-ids-no-testes.md) · [Usar provider para variar as possibilidades dos testes](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a06-usar-provider-para-variar-as-possibilidades-dos.md) →
