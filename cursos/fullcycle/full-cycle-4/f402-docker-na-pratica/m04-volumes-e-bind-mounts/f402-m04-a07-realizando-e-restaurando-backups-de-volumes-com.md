---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Volumes e Bind-Mounts"
aula: 7
titulo: "Realizando e restaurando backups de volumes com busybox"
duracao: "10:39"
status: transcrita
conteudo_id: 14611
video_id: "75335db6-ab89-4943-a755-b883734ff38e"
temas: []
---

# Realizando e restaurando backups de volumes com busybox

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Volumes e Bind-Mounts](f402-m04-volumes-e-bind-mounts.md)

← [Realizando montagem de um volume e copiando arquivos](../m04-volumes-e-bind-mounts/f402-m04-a06-realizando-montagem-de-um-volume-e-copiando.md) · [Resumo do capitulo](../m04-volumes-e-bind-mounts/f402-m04-a08-resumo-do-capitulo.md) →

## Transcrição revisada pela plataforma

Agora, de forma geral, vocês já têm a base que precisam para trabalhar no dia a dia com o Docker, utilizando o bind mount e o volume. E, novamente, eu digo para vocês: normalmente o volume se usa em produção ou, principalmente, quando você não quer ficar mexendo por você mesmo naqueles arquivos, como o exemplo do banco de dados que eu já dei. Nesse caso, se você precisa fazer isso, você vai usar o bind mount.

Agora, o ponto é que, muitas vezes, você pode querer ter o backup do seu volume. Por algum motivo, por exemplo, o nosso volume, o my_volume, a gente sabe que está naquela pasta lá do Docker. Mas, se um dia eu quiser tirar esse backup para mim, para eu levar para outro computador, ou mesmo, por segurança, sei lá, se eu for formatar o meu computador, eu não posso perder os dados dos meus volumes. Como eu pego os arquivos desse volume se eu não tenho acesso a ele? Ou se eu tenho, eu tenho que entrar lá na pasta do Docker para conseguir achar onde o meu volume está e copiar os arquivos. Isso, assim, não tem sentido.

Então, existe uma prática muito interessante de backup. E é importante vocês entenderem que esse backup é realizado na execução de um container. Qual container? Isso é um ponto importante: a grande sacada de quando vocês trabalham com container é que podem ter diversos containers, com imagens que fazem coisas totalmente diferentes. Existe uma imagem de container chamada BusyBox. O BusyBox é uma imagem totalmente minimalista, mas ela tem um ferramental muito interessante de comandos do Linux para vocês utilizarem no dia a dia. Ele pode ser muito útil para várias coisas; obviamente, vocês não vão criar e desenvolver uma aplicação dentro de um BusyBox, nem vão usar um BusyBox em produção para rodar suas aplicações. Mas ele serve como uma caixa de ferramentas, caso vocês precisem usar comandos do Linux para fazer qualquer tipo de operação.

E o BusyBox pode nos ajudar a fazer o backup. Então, prestem bem atenção: o comando é grande, mas eu vou explicar passo a passo o que ele faz.

Primeira coisa: eu vou fazer o backup do meu volume. Eu vou dar um docker run, ou seja, subir um container do BusyBox — só para vocês saberem. Vou dar um "-rm", para ele ser removido assim que sair. E aqui eu vou dar um "-v", que monta um volume. Então, eu vou colocar "*my_volume:/data*". O que eu estou dizendo é o seguinte: pegue os dados do meu volume e monte esses dados numa pasta chamada "/data", no raiz do meu BusyBox, chamado "/data". Então, eu sei que, quando esse meu container subir, essa pasta "/data" terá os dados do meu volume. 

Olha só que ideia surpreendente: eu vou mapear aqui, no meu caso, um bind mount para a minha máquina. Então, observe que interessante: eu vou colocar assim, "*$(pwd):*", para pasta que eu estou agora, ou seja, para pasta "src" aqui. Então, ele está pegando o caminho do meu "src". E agora, eu vou montar isso numa pasta chamada "backup".

Então, agora, dentro do meu container, eu tenho duas pastas: uma pasta chamada "/data", onde tem os dados do meu volume, e uma pasta "backup", que é o bind mount da minha máquina. A pasta "backup" está totalmente… na realidade, vazia nesse momento. Deixa eu fazer o seguinte: eu vou criar uma pasta aqui: "backup_host", só para a gente não misturar. Então, eu vou colocar aqui, só para não ficar bagunçado, vou colocar assim, "backup_host", ou seja, essa pasta "backup_host" está vazia nesse momento. E essa pasta vai ser montada em "/backup" lá dentro da minha BusyBox.

E agora, qual é o meu próximo comando? Meu próximo comando é dar um "enter", passando minha imagem, que é busybox. Feito isso, meu busybox vai rodar, mas ele vai cair porque não tem nenhum comando, nenhum processo executando.

E agora que vem a sacada: eu vou dar um *tar* para gente fazer a compactação dos meus arquivos. Então, eu vou dar um tar czf /*backup/backup.tar.gz*. Isso está dizendo é o seguinte: você vai pegar todos os arquivos do seu backup e gerar um arquivo compactado. Mas, de onde eu vou fazer isso? Da minha pasta "/data".

Então, eu estou fazendo o seguinte comando: vai lá na pasta "/data" — que é um volume montado — e compacta esses arquivos desta pasta "/data" dentro dessa pasta "backup.tar.gz". Quando você gera esse arquivo nessa pasta, esse arquivo “magicamente” vai aparecer na pasta do meu computador, como um bind mount, então eu terei acesso aos dados do meu volume compactados dentro da pasta do meu computador. Dessa forma, eu fiz um backup muito simples. Compactando arquivos mesmo, facilitando para caramba a minha vida.

Eu vou dar um run aqui, e quando eu for rodar isso pela primeira vez, como eu não tenho a imagem do BusyBox no meu computador local, ele vai baixar a imagem primeiro e depois vai fazer a execução desse comando. Então, eu vou dar um enter aqui; não achei a imagem, baixei e ponto.

Ele baixou a imagem e aqui ele colocou "tar: removing leading '/' from member names", então provavelmente é um output do tar. E agora vou aqui dentro da minha pasta "backup_host" e olha só o que está, que bonito aqui, o meu "backup.tar.gz". Isso me ajuda demais, porque simplesmente eu peguei os dados do meu volume e joguei aqui na minha máquina.

Agora, eu quero fazer o contrário, porque não adianta fazer o backup; você tem que poder restaurar o seu backup também. Mas a ideia é exatamente a mesma. É eu executar esse comando. Então, vamos lá:

d*ocker run --rm -v my_volume:/data -v $(pwd)/backup_host:/backup busybox*

E agora, o meu comando é diferente, porque o comando tar aqui vai descompactar. Então, agora é:

*tar xzf*

E agora, onde que eu vou descompactar? Eu vou fazer o seguinte: eu tenho que passar o caminho desse meu arquivo tar.gz. Então, eu vou fazer o seguinte, ó:

*tar xzf /backup/backup.tar.gz -C/*

Espere um pouco. Eu fiz algo errado aqui. O correto é: "*/backup_host:backup*". Sim, aqui ele tem que montar o meu bind mount; eu só tinha colocado até a pasta do meu computador e poderia ser ruim. Então, a pasta de backup é "/backup".

Então, agora eu vou buscar aquele meu arquivo "*/backup/backup.tar.gz*" e agora vou pedir para ele descompactar esse arquivo na minha pasta raiz. Por que na pasta raiz? Porque quando eu gerei esse arquivo, eu pedi para ele gerar esse arquivo compactado pegando a pasta raiz desde o "/data". Então, o "/data" vai ser extraído junto. Quando eu fizer isso, ele vai extrair esse arquivo dentro da pasta "/data", que é onde o nosso volume está montado. Logo, eu consegui restaurar o meu backup.

Portanto, toda vez que você precisar fazer um backup, pegar dados do seu volume, você pode utilizar essa forma, uma forma bem simples e bem comum de se utilizar, porque a grande sacada não é só copiar os arquivos. A grande sacada é que, quando você faz um backup, você compacta para botar todos os arquivos, todos os dados, num arquivo só. Por isso que eu estou usando o *tar*. Eu podia dar um "*cp -r*", Jogado também, poderia ter dado, mas nesse caso eu preferi compactar, porque a gente tá falando em backup mesmo. Backup, a parada é compactada.

Eu acredito que era isso que eu queria falar para vocês sobre bind mounts e volumes. Não é um capítulo tão grande, mas é um dos principais, porque é aqui que possibilita vocês, principalmente, trabalharem com Docker no ambiente de desenvolvimento.

Um grande abraço para vocês e até o nosso próximo vídeo.

## Transcrição

**[00:00]** agora pessoal de forma geral você já tem a base que você precisa pra trabalhar no dia a dia com o docker utilizando o bind mount e o volume, e novamente eu digo pra você, normalmente o volume se usa em produção ou principalmente quando você não quer ficar mexendo por você mesmo naqueles arquivos, tá? Como o exemplo do banco de dados que eu já dei, nesse caso aqui, se você precisa fazer isso, você vai usar o bind mount, legal? Agora, o ponto é que muitas vezes, tá? Você pode querer ter o backup do seu volume. Por algum motivo, por exemplo, o volume nosso do MyVolume, a gente sabe que está naquela pasta lá do Docker. Mas e se um dia eu quiser tirar esse backup pra mim, pra eu levar pra um outro computador, ou mesmo por segurança, sei lá, eu vou formatar o meu computador, eu não posso perder os dados dos meus volumes, né?

**[00:58]** Como que eu pego os arquivos desse volume se eu não tenho acesso a ele? Ou se eu não tenho acesso a ele? Ou se eu tenho, eu tenho que entrar lá na pasta do Docker pra eu conseguir achar onde o meu volume tá pra eu copiar os arquivos. Isso aí, assim, não tem sentido. Então, existe uma prática muito interessante de backup, tá? E é importante você entender que esse backup ele é realizado na execução de um container, tá? Qual container? Isso aí que é umução de um container, tá? Qual container? Isso aí que é um ponto importante, tá, galera? A grande sacada de quando você trabalha com container é que você pode ter diversos containers, as imagens que fazem coisas totalmente diferentes, tá? Existe uma imagem de um container que chama de Busy Box, tá? O que que a Busy Box faz? É uma imagem totalmente minimalista, mas ela tem um ferramental muito interessante de comandos pra você de comandos do Linux ali pra você trabalhar, ferramentas do Linux pra você conseguir utilizar no dia a dia e ele pode ser muito útil pra várias coisas, obviamente você não vai criar e desenvolver uma sua aplicação dentro de um Busy Box, você não vai usar um BusyBox em produção pra rodar suas aplicações.

**[02:10]** Mas ele serve como uma caixa de ferramentas caso você precise usar comandos do Linux pra fazer qualquer tipo de operação. E aqui o BusyBox ele pode nos ajudar o quê? A fazer o backup. Como que eu vou fazer isso? Então, preste bem atenção. O comando é grande, mas eu vou explicar passo a passo o que esse cara faz. Então, primeira coisa, eu vou fazer o backup do meu volume. Então eu vou dar um docker run, ou seja, eu vou subir um container do BusyBox, só pra você saber. Vou dar um "-rm", pra ele ser removido assim que ele sair. E aqui eu vou dar um "-v". O que o "-v faz? Monta um volume. Então eu vou colocar my volume, tá? Dois pontos barra data. Então o que eu estou dizendo é o seguinte, olha, pegue os dados do meu volume e jogue e monte esses dados numa pasta chamada barra data, no raiz do meu BusyBox, chamado barra data.

**[03:06]** Então eu sei que quando esse meu container subir, essa pasta barra data terá os dados do meu volume. Ok? Aí o que eu vou fazer? Olha só que muito louco essa ideia. Eu vou mapear aqui, tá? O quê? Eu vou mapear aqui no meu caso um bind mount pra minha máquina. Então olha só que mapear aqui, tá? O quê? Eu vou mapear aqui, no meu caso, um bind mount pra minha máquina. Então, olha só que interessante. Eu vou colocar assim, ó, pwd, tá? Pra pasta que eu tô agora. Ou seja, pra pasta src aqui, né? Então, ele tá pegando o caminho do meu src. E agora, o que que eu vou fazer? Eu vou montar isso numa pasta chamada backup. Legal? Então, agora dentro do meu container, eu tenho duas pastas. Uma pasta chamada barra data, onde tem os dados, o meu volume, e uma pasta backup, que é o bind mount da minha máquina. A pasta backup tá totalmente na realidade ela não tá totalmente em branco, né?

**[04:10]** Deixa eu fazer o seguinte, eu vou criar uma pasta aqui, ó, backup host, só pra gente não misturar aqui pra gente, tá? Então eu vou colocar aqui, só pra não ficar bagunçado, vou colocar assim, ó, backup host, legal? ou seja, essa pasta backup host está vazia nesse momento certo? e essa pasta vai ser montada no barra backup lá dentro da minha busybox, e agora qual que é o meu próximo comando? meu próximo comando é dar um a passar minha imagem, que é busybox aqui pra mim, feito isso que é busybox, aqui pra mim. Feito isso, meu busybox vai rodar, mas ele vai cair porque não tem nenhum comando, nenhum processo executando. E agora que vem a sacada.

**[04:56]** Eu vou dar um tar pra gente fazer a compactação dos meus arquivos, então eu vou dar um tar, czf barra, olha só que interessante, backup, barra, backup, ponto tar, ponto gz. O que isso está dizendo é o seguinte, você vai pegar todos os arquivos do seu backup e você vai gerar nesse arquivo compactado. Mas, da onde que eu vou fazer isso? Da minha pasta barra data. Então, o que que eu tô fazendo o seguinte? Ele faz o seguinte, olha, vai lá na pasta barra data, que é um volume montado, tá? Compacte esses arquivos dessa pasta barra data montado compacte esses arquivos dessa pasta barra data dentro dessa pasta barra backup .tar.gz quando você gera esse arquivo nessa pasta o que vai acontecer?

**[05:58]** esse arquivo magicamente vai aparecer na pasta do meu computador como um bind mount então eu terei acesso aos dados do meu volume compactados dentro do meu computador, dentro da pasta do meu computador. E dessa forma eu fiz um backup muito simples, tá? Compactando arquivos mesmo, facilitando pra caramba a minha vida. Eu vou dar um run aqui, e olha só que interessante, quando eu for rodar isso pela primeira vez, como eu não tenho a imagem do BusyBox no meu computador local, ele vai baixar a imagem primeiro e depois vai fazer a execução desse comando. Então eu vou dar um enter aqui, não achei a imagem, baixei e ponto. Então olha só que interessante, ele baixou a imagem e aqui ele colocou tar removing leading barra for member names, então aqui provavelmente é um output alguma coisa aqui do meu tar.

**[06:51]** E agora olha só que interessante, vou aqui dentro, dentro da minha pasta backup host e olha só o que que tá, que bonitão aqui, o meu backup.tar.gz. Show de bola, né? Isso me ajuda demais, porque simplesmente eu peguei os dados do meu volume e joguei aqui na minha máquina. Agora eu quero fazer o contrário, tá? Porque não adianta fazer o backup, você tem que poder restaurar o seu backup também. Mas a ideia é exatamente a mesma, tá? Qual que é a ideia? É eu executar esse cara, então vamos lá, ó. docker run menos menos rm menos v my volume tá?

**[07:37]** dois pontos barra data agora vem o menos v do meu bind mount, pwd barra, backup, host, e agora a imagem busybox, e agora o meu comando é diferente, porque o meu comando tar aqui, ele vai descompactar, então agora é tar xzf, legal? E agora, aonde que eu vou descompactar? Eu vou fazer o seguinte, eu tenho que passar o caminho desse meu arquivo tar.gz. Então eu vou fazer o seguinte, ó. Barra. Opa, pera um pouquinho, galera. Eu fiz uma besteira aqui, ó. Barra backup host. Dois pontos.

**[08:27]** Backup, né? é aqui que ele tem que montar o meu bind mount eu só tinha colocado até a pasta do meu computador ia dar ruim, tá? então pasta backup é barra backup beleza então, o que que vai acontecer agora? eu vou buscar aquele meu arquivo barra backup aqui para mim, barra backup.tar.gz e agora eu vou pedir para ele descompactar esse cara na minha pasta raiz. Por que pasta raiz? Porque quando eu fiz o... gerei esse arquivo aqui, eu pedi pra ele gerar, né, esse arquivo compactado pegando a pasta raiz desde o barra data. Então, o barra data vai ser extraído junto, tá?

**[09:20]** Então, quando eu fizer isso, o que que ele vai fazer? Ele vai extrair esse arquivo aqui dentro. Então vou dar um enter, executou e ponto. Ele pegou esse meu backup, descompactou e deixou dentro da pasta barra data, que é onde o nosso volume está montado, logo eu consegui restaurar o meu backup. Então toda vez que você precisar fazer um backup, pegar dados do seu volume, cara, você pode utilizar dessa forma, uma forma bem simples e bem comum de utilizar, porque a grande sacada não é só copiar os arquivos. A grande sacada é que quando você faz um backup, você compacta pra botar todos os arquivos, todos os dados num arquivo só. Então, por isso que eu tô usando o tar.

**[10:06]** Eu podia dar um cp, menos r, né? Jogado também, poderia ter dado, mas nesse caso eu preferi compactar porque a gente tá falando em backup mesmo. Backup a parada é compactada. Fechou? Galera, eu acho que era isso que eu queria falar pra você sobre bind mounts e volumes, né? Não é um capítulo tão grande, mas, cara, é um dos principais, porque é aqui que possibilita você principalmente trabalhar com Docker no ambiente de desenvolvimento. Fechou? Um grande abraço pra você e até o nosso próximo vídeo.

---

← [Realizando montagem de um volume e copiando arquivos](../m04-volumes-e-bind-mounts/f402-m04-a06-realizando-montagem-de-um-volume-e-copiando.md) · [Resumo do capitulo](../m04-volumes-e-bind-mounts/f402-m04-a08-resumo-do-capitulo.md) →
