---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Primeiros passos com Docker Images"
aula: 2
titulo: "OverlayFS na Prática"
duracao: "09:35"
status: transcrita
conteudo_id: 475
video_id: "47947358-eb28-465f-8f33-32422a7e00b8"
temas: []
---

# OverlayFS na Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Primeiros passos com Docker Images](dp05-m07-primeiros-passos-com-docker-images.md)

← [Introdução](../m07-primeiros-passos-com-docker-images/dp05-m07-a01-introducao.md) · [Copy-on-Write](../m07-primeiros-passos-com-docker-images/dp05-m07-a03-copy-on-write.md) →

## Transcrição

**[00:00]** Bom, então agora você já entendeu aí como é que funciona a construção da imagem, mas eu quero te mostrar agora, na prática aqui, como funciona a montagem de sistemas de arquivo utilizando o Overlay File System. Para ficar mais claro aí a construção de imagens de containers aqui com o Docker, certo? Bom, então eu vou compartilhar aqui a minha tela, vou abrir aqui o terminal e eu vou compartilhar aqui a minha tela. Vou abrir aqui o terminal. E eu vou fazer o seguinte. Eu vou entrar aqui no meu diretório barra, no meu diretório raiz. E eu vou fazer o seguinte. Eu vou criar aqui alguns diretórios onde eu vou colocar arquivos. Deixa eu ir criando aqui e eu vou te explicar cada um deles, certo? Show de bola. Então, vem aqui. sudo mkdir.

**[00:48]** Eu vou botar aqui o "-p", para ele já criar aqui os subdiretórios também, que eu vou criar diretório e subdiretório. O nome do meu diretório vai ser overlay, né? Sugestivo, né? E aqui, esse primeiro diretório vai ser a primeira... Vou botar aqui. Primeira camada. Opa, primeira camada. Certo? Aí vai ser a primeira camada que eu vou juntar. Eu vou criar uma camada, vou sobrepor com outra. E a gente vai ter ali um file system único. Então, eu vou pegar aqui. Vai ser a minha primeira camada. E aí, eu vou colocar aqui a minha senha, eu tenho que fazer isso como root certo vou utilizar aqui vou o mesmo comando para criar minha segunda camada então vou criar aqui dentro do diretório overlay a primeira camada a segunda camada certo vou criar aqui a minha camada de work né essa camada vai ser uma camada certo vou criar aqui a minha camada de work na essa camada vai ser uma camada intermediária para sobrepor e os conteúdos das duas camadas basicamente é um teste vai é uma camada que eu tenho que utilizar aqui de teste Ok então vai ser minha camada de work e eu vou criar aqui a minha camada de mergina o melhor o meu diretório de merg onde eu vou criar aqui a minha camada de merge, ou melhor, o meu diretório de merge, onde eu vou pegar a minha primeira camada, a minha segunda camada e vou colocar aqui dentro do merge e o work vai ser o meu cache para poder trabalhar com a junção dos arquivos, certo? Eu preciso ter esses quatro diretórios para trabalhar com o overlay, beleza? Criei aqui.

**[02:29]** Se eu vir aqui agora e utilizar o comando tri em cima do overlay, ele vai me mostrar... Opa! Ele não vai me mostrar nada, porque eu não tenho ele aqui instalado. Então, vamos lá. Deixa eu instalar aqui. Certo. Deixa eu botar aqui. Vamos lá. Beleza. Instalou. Agora sim. Olha lá. Ele vai me mostrar o que eu tenho aqui na minha árvore com todos os diretórios. Eu tenho o overlay, tenho o merge, tenho a primeira camada, tenho a segunda camada e tenho a work. E agora eu vou fazer o seguinte. Eu vou criar aqui alguns arquivos dentro da minha primeira camada e da segunda camada e tenho a work e agora eu vou fazer o seguinte eu vou criar aqui alguns arquivos dentro da minha primeira camada e da segunda camada então aqui eu vou utilizar tá o próprio eco e vou escrever aqui ó arquivo teste na primeira camada dessa forma aqui certo e aí eu vou utilizar aqui o sudo botar aqui o tri não precisava ter colocado esse sudo aqui mas tudo bem vai não tem problema vou colocar no overlay primeira camada vou chamar aqui o arquivo de 01-01.txt.txt vou botar aqui camada 01-camada.txt melhor certo executa aqui tá lá 01-camada eu vou botar o 02 na segunda camada vou aproveitar que o comando vou botar aqui 02 certo aqui eu vou teste na botar aqui segunda camada beleza executo tá lá o arquivo

**[04:19]** teste na segunda camada e agora executa aqui o tri na colocando aqui o overlay eu tenho botou na eu botei aqui no diretório primeira camada tá vendo ficou aprove tem problema vou colocar aqui como surdo eu esqueci aqui beleza vamos aproveitar aqui da maneira correta botar aqui primeiro na 02 camada vamos botar aqui segunda camada, segunda camada, beleza, vamos ver agora, o tri, overlay, agora sim, ó, primeira camada, 01 camada, segunda camada, 02 camada, então é isso que eu quero, o que eu vou fazer agora, eu vou montar o meu, a minha estrutura de diretório, o meu file system, montar o meu file system juntando aqui essas duas estruturas, a primeira camada e a segunda camada.

**[05:33]** Para isso, eu vou utilizar o mount utilizando o overlay, certo? Então, agora eu vou dar um clear e vou executar o comando sudo mount-t. Aqui para especificar que eu vou utilizar o overlay. Certo? E agora eu tenho que passar os parâmetros do overlay. A primeira coisa que eu vou passar aqui é o lowerD. O que é o lowerD? É o diretório inferior. É o diretório de baixo que eu vou utilizar para empilhar a minha camada. Vou colocar o lower e depois o upper. Vou botar o de baixo e depois o de cima, porque vai ser empilhado. Fabrício, faz diferença isso? Faz, porque se eu tiver aqui na minha camada inferior um arquivo e na minha camada superior o mesmo arquivo, o superior vai ter prioridade, ele sobre escrever o de baixo então é importante aí a ordem de empilhamento certo então vou botar aqui o hourd e vou especificar o overlay primeira camada certo Vai ser aqui o meu lower. E depois eu vou colocar o upper dir, certo?

**[06:49]** E aí eu vou especificar aqui o overlay, o segunda camada, certo? Depois eu tenho que especificar também o meu worker dir. Então eu vou botar aqui o work dir e aí eu vou colocar aqui o overlay work certo e agora eu vou especificar a minha camada de overlay que no caso vai ser o overlay merge onde eu vou juntar todos esses caras executo beleza funcionou né a princípio se eu der um tri aqui agora e entrar aqui com o overlay olha só que interessante aqui o work beleza não vai mostrar nada porque ele é o diretório de cache, é o diretório de trabalho. Mas olha só que interessante.

**[07:46]** Todos os dois arquivos que eu tenho aqui na segunda camada e na primeira camada, quando eu montei esse diretório aqui no meu diretório merge, utilizando o overlay e sobrepondo essas camadas, ele juntou os dois arquivos. Olha que interessante, muito maneiro né e agora se eu vir aqui e botar aqui ó é a com arquivo merge merge e botar aqui para dentro do meu sistema de arquivos aqui do merge, vamos ver o que vai acontecer. Vou botar aqui sudo theme, vou botar aqui overlay merge, teste, vou botar aqui merge.txt.

**[08:44]** Executo, ok, e agora, se eu botar aqui o tri, olha lá, eu tenho o merge.txt, e olha só que interessante, ele adicionou o merge na camada de merge, onde eu montei o sistema de arquivos utilizando o overlay, e ele adicionou também na segunda camada. Faz todo sentido. Porque como eu empilhei os diretórios, ele vai adicionar na camada superior. A diferença é que quando eu crio imagem, eu não escrevo diretamente na imagem. Eu adiciono essa camada e depois ela vira somente leitura novamente certo então é assim que funciona o overlay file system e assim que vai funcionar a construção de camadas de file system da imagem

---

← [Introdução](../m07-primeiros-passos-com-docker-images/dp05-m07-a01-introducao.md) · [Copy-on-Write](../m07-primeiros-passos-com-docker-images/dp05-m07-a03-copy-on-write.md) →
