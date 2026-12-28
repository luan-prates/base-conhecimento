---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Recursos do Buildkit"
aula: 5
titulo: "Mount bind e mount cache"
duracao: "09:21"
status: transcrita
conteudo_id: 16474
video_id: "e05c1552-cc45-4dd5-87aa-4e1c01015701"
temas: []
---

# Mount bind e mount cache

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Recursos do Buildkit](f405-m04-recursos-do-buildkit.md)

← [Problemas do cache tradicional do Docker](../m04-recursos-do-buildkit/f405-m04-a04-problemas-do-cache-tradicional-do-docker.md) · [Cache storage backends](../m04-recursos-do-buildkit/f405-m04-a06-cache-storage-backends.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos ver o recurso mountBind e mountCache. Na verdade, eles não são obrigados a ser utilizados de forma mútua, mas eles são irmãos tecnológicos, porque se eu estou utilizando o cache, nós vamos acabar utilizando o bind, mas eles podem ser usados de forma separada. Então, eles vão resolver aquele problema em que nós temos o cache tradicional baseado apenas na no layer, que é resultado do run, e na cópia dos arquivos. Esses dois recursos vão permitir que nós tenhamos um cache muito mais inteligente. Então, vamos tirar isso aqui. A ideia vai ser fazer apenas um run, como nós fizemos para o mount-secret e o mount-ssh. Aí eu acrescento "-mount="type="bind"> E aí eu vou apontar o caminho do package.json com o source e depois com o target. Porque para poder fazer a instalação das bibliotecas eu vou necessitar copiar esses arquivos. Na verdade não só o package.json como o lock também. Então eu posso ter quantos binds forem necessários.

**[01:25]** Mas aqui tem uma diferença para a duplinha do copy e run. Porque no copy nós acabamos gerando uma nova layer que acaba aumentando o tamanho da imagem, isso depende do seu arquivo, mas no mount é só uma montagem simples para o processo de montagem da imagem. Depois dessa linha, independente do que esteja aqui, run, copy, enfim Esses arquivos são descartados, então depois eu teria um cópia aqui no... final para fazer a cópia de todos os arquivos, enfim, continua com as outras instruções necessárias aqui da imagem. Então, na verdade, quando eu utilizo a ideia, sempre quando você tem esse mount, independente do que seja, é ele não deixar esses lixos que às vezes podem ficar de forma desnecessária. Também por ser uma montagem read-only, os arquivos não são modificados, acaba sendo mais performática ainda. Tem como especificar Se você quiser fazer alguma mudança no arquivo que você montou, colocar ele como write. Então, aqui nesse caso, eu estou pegando o package.json do diretório do host, jogando no diretório corrente, que é justamente o //home//node//app. Então, eu terei esses dois arquivos nesse diretório. E o que eu vou fazer depois?

**[02:57]** o meu npm ciomitdev, que é o meu comando recomendado para produção. Então, isso aqui serviria para qualquer stack. Se você está aí com Java, Python, enfim, você vai copiar o seu manifesto para poder fazer a sua instalação. Então, ele não vai gerar uma nova camada com esses dois arquivos, mas eu quero o benefício do cache, porque senão ele vai fazer a instalação sempre do zero. Aí que vai entrar o mount cache. Nós vamos colocar mount type cache com o target igual a //root.npm. Por que isso aqui? Nesse momento desse run, eu estou ainda com o usuário root. Eu não especifiquei aqui um usuário não root. Então, quando o npm executar, ele vai tentar ver se na pasta do usuário, que no caso do root é saba-root.npm, tem alguma coisa lá, que é aqui que vai estar o cache do npm. Então, ele já vai aproveitar para poder fazer a instalação mais rapidamente. Mas o resultado disso aqui também, a NodeModules vai ser preservada nesse run. Nós vamos continuar tendo essa pastinha que nós vamos ver tudo ao longo aqui da aula, tá? Vamos agora para o terminal. Então eu vou executar um docker build x build-t test ponto. Ele vai fazer procedimento aqui novamente, vamos ver como que ele vai executar. Então ele vai executar aquela linha do mount e tal, ok. Então ele fez o cache, ele guardou o que está em root.npm no cache. Se eu executar novamente, o que vai acontecer? Ele não vai executar a linha de novo, ele só vai pegar o resultado

**[05:04]** que já está no cache aqui também desse run porque ele vai ver que o bindMount não teve mudança nenhuma então ele só vai reaproveitar a famigerada nodeModules mas aí que tá o pulo do gato porque se eu chego aqui no package.json e aí eu coloco aqui um tanto de uns no nome ou description fiz isso, né? Vou executar o meu build novamente, nós vamos ver que não é mais cached, mas o ponto é que ele vai pegar, ele não invalidou o cache, ele vai reusar o que eu tinha antes. A gente pode aqui, inclusive, fazer aqui um ls-la-root-npm e o nosso comando habitual. Aí aqui eu tenho que mudar alguma coisa só pra gente poder forçar um build novamente. Então aqui eu vou colocar em progress igual a plain pra gente poder ver o resultado totalmente exposto. Então aquela pasta ela tem aí um... pasta de cache, logs e outras coisas. Nós poderíamos fazer aqui

**[06:55]** um ls mais abrangente, mas para poder mostrar que nós temos isso aqui. Agora, olha que legal, se eu fizer aqui o comando do run, para poder executar esse container, "-it --rm", para ele não ficar aqui no container desnecessário. Se eu fizer um ls "-la inboot barra.npm". Sumiu? É, exatamente. O cache, esse cache, ele não fica presente. A não ser que você queira. Ele descarta isso aqui também, ele vai ficar ali como cache para o build em si. Então ele acaba não onerando a imagem final que seria ruim, porque no caso aqui do Node não tem sentido nenhum manter isso aqui vai apenas aumentar o tamanho da imagem de forma desnecessária causando mais custos demorando para poder fazer o devido deploy então a diferença desse cache que é justamente ter um controle mais granular do que você quer fazer o cache porque a dupla copy run você faz apenas o cache do resultado aqui nós estamos especificando uma pasta em si que eu quero fazer um cache ou as pastas que eu posso colocar vários para que ela seja usada nos builds que vão vir depois e ainda o bind faz com que eu não tenha o lixo ali daquele copy que acabaria gerando que depois eu acabaria copiando de novo agora se eu fizer um ls olha tá aqui a minha NodeModules lá com os trocentos mil arquivos que é o que tem normalmente uma aplicação Node eu não sei que você tem uma aplicação muito simples mas

**[08:54]** Quase sempre nós podemos usar esse tipo de cache com o mount, ao invés daquele tradicional. Em imagens mais atuais você vai acabar vendo esse tipo de instrução, mas isso que é crucial. Se você quer uma imagem bem montada, hoje, que é necessário ele trabalhar com cache, use o mount bind e mount cache pra isso.

---

← [Problemas do cache tradicional do Docker](../m04-recursos-do-buildkit/f405-m04-a04-problemas-do-cache-tradicional-do-docker.md) · [Cache storage backends](../m04-recursos-do-buildkit/f405-m04-a06-cache-storage-backends.md) →
