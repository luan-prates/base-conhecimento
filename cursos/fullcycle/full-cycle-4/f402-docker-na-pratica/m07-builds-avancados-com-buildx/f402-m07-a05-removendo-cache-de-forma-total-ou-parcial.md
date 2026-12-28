---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Builds avançados com Buildx"
aula: 5
titulo: "Removendo cache de forma total ou parcial"
duracao: "06:30"
status: transcrita
conteudo_id: 14635
video_id: "de29597f-af78-4cdb-8308-faed6ff98d06"
temas: []
---

# Removendo cache de forma total ou parcial

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Builds avançados com Buildx](f402-m07-builds-avancados-com-buildx.md)

← [Trabalhando com cache de forma explicita](../m07-builds-avancados-com-buildx/f402-m07-a04-trabalhando-com-cache-de-forma-explicita.md) · [Publicando imagens no DockerHub e Index Digest](../m07-builds-avancados-com-buildx/f402-m07-a06-publicando-imagens-no-dockerhub-e-index-digest.md) →

## Transcrição revisada pela plataforma

No vídeo anterior eu falei sobre cache e informei que, neste caso, estou trabalhando com cache local, apenas para que vocês saibam, caso optem por trabalhar com cache remoto. Ao usar o "--cache", faço essa observação; não é o objetivo deste curso, neste momento, abordar o cache remoto. No "--cache to", é possível definir "type=registry" e informar a referência do registro, de forma que a imagem seja enviada para o repositório. O mesmo se aplica ao "--cache from": basta definir "type=registry". Essa é apenas uma observação sobre a parte de cache.

Lembre-se de que também utilizamos imagens Docker com frequência, e os arquivos de cache consomem espaço no computador. O BuildX oferece a opção de limpar caches, o que pode ser feito utilizando o comando "docker buildx prune". Ao executar o prune, ele remove todos os caches órfãos (dangling build cache), ou seja, aqueles que não estão referenciados. Ao confirmar, ele liberou 4.258 gigas, pois limpou todos os layers que não estavam em uso. No entanto, não é desejável limpar 100% do cache, pois isso forçaria a reconstrução completa dos builds. Também não é ideal manter layers muito antigos, já que raramente se utiliza versões muito desatualizadas da aplicação. Por isso, ao utilizar o prune, é possível aplicar um filtro, informando, por exemplo, "until" com um período de 24 horas, para limpar apenas os caches não utilizados nesse intervalo. Dessa forma, os caches recentes serão mantidos, enquanto os mais antigos serão removidos. Isso permite equilibrar o uso do cache, evitando tanto o consumo excessivo de armazenamento quanto a reconstrução completa dos builds.

Acho que era isso que precisava transmitir sobre o BuildX. É importante lembrar que, ao utilizar "docker buildx ls", vocês poderão visualizar os builders configurados, bem como removê-los, se necessário. Por exemplo, executei "docker buildx rm mybuilder" para remover o builder "mybuilder". Após a remoção, ao executar "docker buildx ls", restou apenas o builder default.

Outro ponto importante para você: pode acontecer do seu builder ficar associado com o contexto do seu Docker. Lembra que eu falei que tenho docker-context Ls? Eu tenho um contexto principal, default, do meu Docker. Às vezes, ao criar um builder, pode ser que você tenha outro contexto ou aconteça alguma coisa semelhante.

Quando isso acontece, você não conseguirá remover o builder com o comando "rm mybuilder". Primeiro, será necessário remover o contexto para depois remover o builder. Nesse caso, o que você deve fazer é dar um "docker context rm" seguido do nome do seu contexto. Após remover o contexto, você poderá remover o builder.

Tome cuidado: se aparecer uma mensagem informando que não foi possível remover o builder por conta de sua associação com um contexto, remova o contexto primeiro e, em seguida, remova o builder. Eu posso ter mais de um contexto, por exemplo, ao trabalhar com duas máquinas virtuais diferentes ou com um ambiente mais remoto. Lembrando que, no Docker Client Server, é possível apontar contextos para diferentes máquinas; basicamente, cada contexto aponta para um endpoint diferente, e o Docker roda nesses contextos. Se esses contextos estiverem associados a um builder, você só conseguirá remover o builder se o contexto estiver desativado.

Acredito que era isso que eu tinha para falar sobre o BuildX, especificamente. Para finalizar toda essa parte sobre manipulação de imagens, geração de imagens com o Docker, geração de imagens usando o Dockerfile e utilizando o BuildX, eu mostrei o "--push" para subir essas imagens para um container registry. Quero finalizar essa parte falando sobre o Docker Hub, embora isso possa se aplicar a qualquer outro container registry. Vamos abordar esse assunto no próximo vídeo.

## Transcrição

**[00:00]** bom pessoal, no vídeo anterior a gente falou sobre cache e eu falei pra vocês que nesse caso eu estou trabalhando com cache local somente pra você saber se você for trabalhar com cache remoto quando eu dou um menos menos cache só estou fazendo essa observação a gente não vai fazer isso, não é objetivo inclusive desse curso nesse momento, que é cache2 desse curso nesse momento, tá? Que é cache to e no cache to você pode colocar type igual a registry tá? E no registry você coloca a referência de qual registro e você passa qual que é o meu, o repositório aqui do cara, pra ele conseguir subir a imagem. E a mesma coisa com o cache from você coloca type registry é só uma observação em relação a parte do cache, tá? Agora, lembra que nós temos também imagens de Docker que a gente utiliza o tempo inteiro, a gente tem cache e arquivos que a gente usa no dia a dia e vai comendo espaço do seu computador, então o BuildX, ele também tem a opção de você conseguir limpar caches e coisas desse tipo, tá?

**[01:12]** Então como é que funciona? Você dá um docker buildx prune e quando você dá um prune, o que que ele vai fazer? Ele vai remover todos os dangling build cache, ou seja, aqueles caras também que não estão ali fazendo a referência tá, então eu posso chegar, dar um yes e olha só, ele já me liberou aqui 4.258 gigas porque ele limpou todos aqueles layers, todos aqueles caras que a gente estava trabalhando, agora às vezes pessoal, principalmente quando a gente está trabalhando com o cache, eu não quero limpar 100% do meu cache. Por quê? Porque se eu limpar 100% dele, todo mundo que for utilizar, vai ser tudo construindo do zero. Mas eu também não quero ficar com layers muito antigos, porque raramente está tendo build de versões muito mais antigas da minha aplicação. Então, quando eu der o prune, eu tenho uma opção e é importante você saber que ela existe, né? A gente nem vai precisar rodar ela aqui, mas é build x, tá? Você vai dar um prune e daí você dá um filter e nesse filter você coloca until até as 24 horas.

**[02:26]** Aí ele vai limpar todos os caras mais antigos ali das últimas 24 horas. Então, isso aí pra gente vai ser muito bom, porque qualquer cache que não foi utilizado nas últimas 24 horas, ele vai limpar. Mas eu garanto que esses caras aqui, é que eu já tinha limpado todos, mas eu garanto que os mais recentes, vamos dizer, o cache mais quente, eles estão armazenados, mas os caches antigões lá, pra 24 horas, 50 horas, sei lá, você escolhe o período, eles vão ser removidos. Então é uma forma, vamos dizer assim, até que bem saudável de você equilibrar, cachear tudo e gerar um armazenamento gigante, ou não cachear nada, então eu acho que aqui você pode encontrar algo que realmente são, que é um pouco importante pra você conseguir se ligar. Fechou?

**[03:16]** Pessoal, eu acho que era isso que eu tinha que passar pra vocês em relação ao BuildX. Importante você sempre lembrar, né? Docker Build XLS você vai ver vocês em relação ao buildex importante você sempre lembrar né, docker build xls você vai ver os caras que eu tenho, né e como que eu removo esse cara aqui, isso é importante eu vou dar um docker build xrm mybuilder, vamos ver o que que acontece tá demorando um pouco removeu o meu mybuilder agora aqui, tá, então eu vou dar um docker build x ls e eu só tenho esse cara agora aqui, o default.

**[04:06]** Outro ponto importante pra você. Pode acontecer, tá? Pode acontecer do seu builder ficar associado com o contexto do seu docker. Lembra que eu falei que eu tenho docker-context? Eu acho que é ls. Eu tenho um contexto aqui principal, eu acho que é ls, eu tenho um contexto aqui principal, default, do meu Docker. Às vezes, na hora que você cria um builder, você pode ter um outro contexto ou acontecer alguma coisa desse tipo. Quando isso acontece, você não vai conseguir remover o rm my builder. Você vai ter que fazer o que primeiro? Remover o seu contexto pra depois remover o o rm my builder você vai ter que fazer o que primeiro? remover o seu contexto pra depois remover o seu builder então nesse caso, o que você vai ter que fazer?

**[04:52]** você vai ter que dar um docker context rm o nome do seu contexto tá? e depois que você fizer isso, remover o contexto você vai poder remover o seu builder, tá? então tome cuidado se ele falar não conseguisse remover o contexto, você vai poder remover o seu builder, tá? Então tome cuidado se ele falar, ó, não conseguisse remover seu builder por conta do seu, porque ele está associado a um contexto. Então você remove o contexto e depois remove o builder. Por que que eu tenho mais contexto? Sei lá, eu posso trabalhar com duas máquinas virtuais diferentes, eu posso trabalhar com uma coisa mais remota. Lembrando, Docker Client Server, eu posso trabalhar com uma coisa mais remota. Lembrando, Docker Client Server, eu posso apontar contextos para diferentes máquinas, né? Basicamente, ele vai apontar para um endpoint diferente para cada contexto, e daí o Docker vai rodar nesses contextos. Se esses contextos estiverem associados a um builder, você só consegue remover esse builder se esse contexto for desativado. Fechou?

**[05:43]** Pessoal, acho que era isso que eu tinha pra falar pra vocês sobre o BuildX, especificamente, tá? E pra finalizar toda essa parte onde a gente falou sobre manipulação de imagens, geração de imagens com o Docker, geração de imagens usando o Dockerfile, agora utilizando o buildx pra gente conseguir gerar essas imagens eu mostrei pra vocês o menos menos push pra subir, né, essas imagens pra um container registry e eu quero finalizar essa parte falando sobre nesse caso o Docker Hub mas isso pode se aplicar a qualquer outro container registry, então a gente vai fazer isso no próximo vídeo

---

← [Trabalhando com cache de forma explicita](../m07-builds-avancados-com-buildx/f402-m07-a04-trabalhando-com-cache-de-forma-explicita.md) · [Publicando imagens no DockerHub e Index Digest](../m07-builds-avancados-com-buildx/f402-m07-a06-publicando-imagens-no-dockerhub-e-index-digest.md) →
