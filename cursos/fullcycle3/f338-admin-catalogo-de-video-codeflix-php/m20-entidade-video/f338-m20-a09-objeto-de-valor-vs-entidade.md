---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entidade vídeo"
aula: 9
titulo: "Objeto de valor vs entidade"
duracao: "03:40"
status: transcrita
conteudo_id: 8209
video_id: "4d9ac637-1551-4686-af09-d9fdf5b4e0c2"
temas: []
---

# Objeto de valor vs entidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entidade vídeo](f338-m20-entidade-video.md)

← [Definir atributo de data de criação da entidade](../m20-entidade-video/f338-m20-a08-definir-atributo-de-data-de-criacao-da-entidade.md) · [Criar objeto de valor de imagem](../m20-entidade-video/f338-m20-a10-criar-objeto-de-valor-de-imagem.md) →

## Transcrição

**[00:00]** agora aqui na nossa entidade de vídeo a gente tem um ponto bem importante que eu quero trazer inclusive a provocação é o seguinte eu posso ter agora não só posso como a gente vai trabalhar com imagem com mídias e coisas do tipo a imagem eu poderia como a gente foi simplesmente armazenar o path da imagem a gente vai armazenar a imagem lá no storage, não importa onde a gente armazena eu pego essa imagem, pego apenas o path onde armazenou ela e depois disso simplesmente armazena esse path, eu vou ter simplesmente o path aqui, logo é um screen, mas perceba que como a gente quer trabalhar com tipos muito bem definidos, ou seja, com uma entidade bem rica, que é exatamente o que a gente está fazendo especialmente nessa entidade aqui, então é interessante a gente definir um velho objeto, ou seja, um objeto de valor, um objeto de valor do tipo image e a provocação que eu quero trazer é justamente nesse ponto para a gente saber diferenciar o que é uma entidade do que é um objeto de valor no caso vídeo, por que que vídeo é uma entidade? ela tem um ID, um ID único e etc, então a gente tem um ID que identifica essa nossa entidade, então a gente consegue identificar ela através do ID, mesmo que a gente troque os valores porque pode mudar, eu troquei aqui a descrição da entidade, da nossa entidade vídeo, mudou a entidade? não, apenas mudou a descrição, ou seja, eu mudei algo dessa entidade, já um objeto de valor, nesse caso da imagem que eu estou trazendo essa provocação, se eu troco o path da imagem, logo não é mais a mesma imagem, é outra imagem e o mesmo vai servir para questões de vídeo também o vídeo do vídeo, no caso a mídia do vídeo, a gente tem aqui o próprio trailer do vídeo, então vou trabalhar com um objeto de valor, sendo mídia, e a gente vai ter o

**[01:44]** próprio vídeo, a gente tem um agregado vídeo, que é a nossa entidade aqui e nela a gente vai ter a mídia, que vai representar tanto o trailer quanto a própria mídia em si, que é a própria mídia do vídeo, então para esses dois casos, para trabalhar com imagem e trabalhar com mídia, para seguir uma entidade aqui muito bem rica de tipos, a gente vai criar dois objetos de valor, eu até posso ter uma engineers, mas simplesmente para representação, para pensar depois na arquitetura do banco, embora que a gente não pense em banco ainda, mas o grande ponto é que, por exemplo, o mesmo caso vale para mídia, se eu altero algo do vídeo ali, da mídia, eu troquei a mídia, ou seja, é outra mídia, no caso é um outro objeto de valor, por exemplo, eu troquei o vídeo, não é mais o mesmo vídeo, eu não troco a propriedade do vídeo, eu troquei o vídeo de todo, geral, mesma coisa para o endereço, pensa o objeto de valor como endereço, eu já até dei esse exemplo antes, eu moro no apartamento X na rua tal, mudei do apartamento X para apartamento Y, é o mesmo endereço? Não é, embora mudou apenas o X para o Y, é outro endereço, então logo é um outro objeto de valor, e é exatamente com esse nível de detalhe que a gente vai trabalhar, justamente para gerenciar as mídias do vídeo, tanto imagens quanto mídias em si, que são os próprios vídeos, e a imagem aqui vai ter dois tipos, uma imagem que vai ser a imagem full, que é justamente aquela imagem que utiliza ali no próprio Netflix, tem aquela imagem maior, e uma imagem menorzinha, que é justamente para ter uma imagem com uma resolução menor, isso é bem importante para trabalhar essas resoluções, então a gente tem que lidar com isso aqui na nossa entidade, no nosso domínio, e vai ser bem interessante a gente fazer isso, trabalhar

**[03:26]** com esses dois tipos de objeto de valor, que vai servir muito bem para a gente deixar a nossa entidade de vídeo extremamente rica, que é exatamente o que a gente vai fazer a partir de agora. Então é isso aí, e bora ver como isso vai funcionar.

---

← [Definir atributo de data de criação da entidade](../m20-entidade-video/f338-m20-a08-definir-atributo-de-data-de-criacao-da-entidade.md) · [Criar objeto de valor de imagem](../m20-entidade-video/f338-m20-a10-criar-objeto-de-valor-de-imagem.md) →
