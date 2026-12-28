---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Entidade"
aula: 12
titulo: "Criando test data builder"
duracao: "09:30"
status: transcrita
conteudo_id: 11973
video_id: "a10426dd-d3ed-4fcf-9161-caffde1cd9dc"
temas: []
---

# Criando test data builder

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Entidade](f344-m19-video-entidade.md)

← [Criando regra de negócio para os campos de upload](../m19-video-entidade/f344-m19-a11-criando-regra-de-negocio-para-os-campos-de-upload.md) · [Introdução aos Domain Events](../m20-domain-events/f344-m20-a01-introducao-aos-domain-events.md) →

## Transcrição

**[00:00]** Salve, nerds. Beleza? Continuando a nossa saga aqui no nosso Codefix, nosso admin do catálogo. Agora, vamos montar o Test Data Builder do vídeo, e ele é um agregado mais complexo, então, requer um certo refinamento, porque esse Test Data Builder vai nos ajudar muito ao longo dos testes que vão ser feitos daqui para frente. Então, bora lá. Eu já implementei o Test Data Builder, não tem nenhuma diferença, nenhuma coisa nova em relação ao que a gente já aprendeu com os outros Test Data Builders. Então, peguei todas as outras propriedades e acrescentei o próprio Oral Factory. Então, a gente tem lá o Video ID, o título. O ano de lançamento, eu já usei o Change Year, que ele vai pegar ali um ano aleatório.

**[00:46]** O Change ajuda bastante. A duração, que vai ser um número inteiro. Podemos usar o Integer ali com o mínimo e com o máximo. Estou utilizando sempre. O conteúdo vai ter pelo menos de um minuto para cima. Tem o Rating, que por padrão estou colocando com classificação livre, só para poder ter um valor default. É o bom de ter aqueles metodos que já criam um Rating, que o uso fica fácil. O conteúdo vai ser aberto, e aqui vem a questão dos Uploads. Dificilmente a gente vai ter alguma situação que a gente tem que colocar um nome específico. Inclusive, esses nomes aqui, eu posso até melhorar.

**[01:37]** Vamos colocar sempre com um PNG da vida. Acho que vai ficar melhor. Então... Porque sempre a gente vai ter uma extensão. Pode ter algum teste depois que pique ruim. Então, aqui no caso do Location, apesar que a gente está criando de forma fake, vai ser exatamente o ID do vídeo aqui, mas eu vou deixar dessa forma. Aqui só o caminho. Eu vou colocar...

**[02:29]** com uma extensão. Então, faltou esse aqui. .mp4. Lá na hora de criar, a gente pode pegar todos esses campos aqui e colocar o Location. Nós temos... A atribuição, na verdade, ela está sendo feita dentro de cada objeto de valor. Ela está sendo feita aqui. Mas vamos descendo. Então, não tem nada de novo aqui nos objetos de valores, tem os relacionamentos, e aí vem aqueles métodos, que são as Factories, para que a gente possa criar.

**[03:15]** Então, é aqui que a gente deve criar quantos métodos forem necessários para tornar a criação do vídeo fácil. Então, eu posso, às vezes, criar um vídeo sem as mídias. Aí, eu tenho aqui métodos que vão colocar um Yield Out em todos. Então, aqui embaixo, eu tenho o Yield Out, que vai ser basicamente colocar NULL nos campos. Às vezes, a gente pode... Ah, eu quero criar um vídeo do zero para depois colocar os Uploads. Também, eu posso criar um vídeo com todas as mídias. E, no caso aqui, a gente acaba criando, porque sempre vai ter o objeto de valor sendo criado por padrão.

**[04:04]** Eu posso criar também sem as mídias, mas criando um volume, um conjunto de vídeos. Faço a quantidade de objetos que eu quero e pronto. Ou com todos. Então, a gente pode ir fazendo outras variações. Essas aqui seriam as mínimas. A gente quer criar vídeos sem mídia e com mídia. Aí, daí para baixo, seria criar os métodos With Yield Out, que é o novo método que a gente tem aqui. E também nós podemos criar métodos do tipo Ah, eu quero criar um trailer que já está com o status code completed. Então, estou usando ali o trailer.create. Ele vai criar o name com o location. E se eu jogar logo um complete, ele retorna a instância do próprio trailer.

**[04:54]** Já coloca ali na variável, enfim. Também tem o vídeo completed. Aí tem os relacionamentos aqui. Tem a questão do title inválido. E aqui embaixo nós vamos fazer a criação. Então, pega ali os relacionamentos. A gente está fazendo a mesma lógica lá do Jammas. Estou verificando se tem alguma coisa dentro de categories. Se não, ele vai criar, vai pegar um default. A mesma coisa para o gênero. A mesma coisa para o Cast Member. E aí, ele vai criar. A mesma coisa para o gênero. A mesma coisa para o Cast Member. Porque relacionamento tem que ter sempre um. E aí, vai chamando o call factor para todo mundo. E passando ali os relacionados. Mais o createdAt. E o id do vídeo.

**[05:40]** Se for um, ele retorna o primeiro aqui. Porque nós estamos utilizando... Cadê o array? Aqui com a quantidade de objetos. Então, tem que pegar pelo menos a posição zero. Se não, todos. E daqui para baixo as propriedades. Para que a gente possa capturar as informações avulsas. No caso dos uploads, a gente pega ali o valor e eu vejo se tem o banner. Beleza, se não tem, ele vai acabar gerando sempre um aleatório. A gente pode colocar aqui também um ponto png.

**[06:32]** E aqui fica thumbnail. ThumbnailRef. Trailer.mp4. E o vídeo.mp4. Beleza. Aí tem os relacionamentos. Aquele método lá do getValue. E o callFactory. Ele verifica ali se eu tenho a função.

**[07:18]** E se for uma função ele vai executar, mas eu posso ter um array também. Aí ele vai mapear cada valor. Exatamente isso por conta dos relacionamentos. Show de bola. Se a gente quisesse melhorar o TestDB, a gente não vai precisar, como eu falei, da questão do location. Mas se a gente quisesse fazer uma melhoria, eu poderia até fazer a criação ou a modificação aqui embaixo de cada um deles. Aqui eu poderia pegar o location aqui baseado no vídeo ID. Seria uma melhoria que pode ser acrescentada aqui.

**[08:05]** Também eu fiz a implementação de um arquivo que é um arquivo Também eu fiz a implementação do teste, porque é o que a gente já viu aqui nos aulas. Agora o que ele vai dar de zika, que provavelmente é por conta que eu mudei o nome dos arquivos. E aqui tem alguns comentários sobre algo que a gente vai ver daqui a pouco que vão ser os eventos. Então, pessoal, esse teste aqui não vai passar totalmente agora. Inclusive, até alguns testes ali deveriam passar, mas a gente faz uma revisão depois.

**[08:59]** Faz uma revisão depois nesses testes aqui. Eu não vou nem comitar eles por enquanto. Vou deixar só o TestDB que a gente mexe depois para poder consolidar, porque eu quero adicionar os eventos para a gente poder fechar essa parte das entidades aqui, mas nessa aula a gente fechou a criação aqui do vídeo. Nós já temos tudo que é necessário para poder começar a trabalhar ali com o banco de dados e depois irmos para a parte de caso de uso. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Criando regra de negócio para os campos de upload](../m19-video-entidade/f344-m19-a11-criando-regra-de-negocio-para-os-campos-de-upload.md) · [Introdução aos Domain Events](../m20-domain-events/f344-m20-a01-introducao-aos-domain-events.md) →
