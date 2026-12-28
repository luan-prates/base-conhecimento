---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Network"
aula: 5
titulo: "Network do tipo Host"
duracao: "08:35"
status: transcrita
conteudo_id: 14642
video_id: "3a6c162e-8425-4118-a92d-4a5ba54f5849"
temas: []
---

# Network do tipo Host

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Network](f402-m08-network.md)

← [Containers em múltiplas networks](../m08-network/f402-m08-a04-containers-em-multiplas-networks.md) · [Entendendo o host.docker.internal](../m08-network/f402-m08-a06-entendendo-o-host-docker-internal.md) →

## Transcrição revisada pela plataforma

Agora eu quero falar com vocês sobre um outro tipo de driver de rede, que é o chamado host. Esse recurso deve ser utilizado com muito cuidado, principalmente por conta do sistema operacional. Como vocês sabem, o Docker foi originalmente desenvolvido para Linux, e é possível fazer com que a rede dos containers se comunique com a rede do host, ou seja, com a rede da máquina. Isso significa que, por exemplo, se eu subir um Nginx e rodar um localhost na minha máquina, estarei acessando o container do Nginx sem precisar utilizar o parâmetro "-p" para publicação de porta, pois o container passa a fazer parte da rede do computador.

Esse recurso não é utilizado na maioria das vezes. Dependendo da situação, se houver uma máquina que receberá muitas requisições e interagirá com diversos serviços de rede – especialmente em sistemas operacionais como Mac ou Windows – pode ocorrer que não se note diferença entre a rede do computador e a rede dos containers, fazendo com que o container funcione de forma transparente, como se fosse um software local. Entretanto, rodá-lo de forma isolada é geralmente mais seguro para evitar complicações.

Esse recurso funciona muito bem no Linux. No Mac e no Windows, de forma geral, ele não funcionou adequadamente até o surgimento do Docker Desktop. No Docker Desktop, há recursos que podem ser ativados para que o Mac ou o Windows operem no formato de host. Embora essa funcionalidade esteja amadurecendo, há relatos de erros inesperados e seu uso em ambiente de produção não é recomendado, visto que, em produção, normalmente utiliza-se Linux. De forma geral, não dependeria desse recurso para os meus softwares, especialmente no Mac e no Windows. Ele iniciou como um recurso beta no Docker Desktop e, hoje, pelo menos no momento da gravação deste vídeo, nem consta mais como beta, mas ainda assim há relatos de erros inesperados. Portanto, recomendo trabalhar com o formato de bridge ou outras abordagens.

O que quero demonstrar é como trabalhar com esse outro tipo de driver, o host. Se eu executar o comando docker network ls, vocês verão que existe uma network chamada host, cujo driver é o host. Isso significa que, se eu criar um container especificando que a network é host, o container poderá ser acessado pela rede local do computador. Por exemplo, executarei um docker run -d --name nginx --network host para subir um container com Nginx. Um ponto importante é que, se estiver usando Mac, Windows ou outro sistema diferente do Linux, no Docker Desktop é necessário ativar essa opção, pois ela não vem ativa por padrão. No meu caso, essa opção já está ativa. Se vocês acessarem as configurações do Docker Desktop, em Resources > Network, verão a opção "Enable Host Networking", que permite o uso do host.

Com essa opção ativa, ao executar docker ps, o container do Nginx estará rodando normalmente. Anteriormente, para acessar o Nginx, era necessário utilizar o parâmetro "-p", como em 8080:80, mapeando a porta do container para a porta do computador. Com o network configurado como host, esse mapeamento não é necessário, pois o container passa a integrar a rede local. Assim, ao executar curl localhost, o Nginx será acessado normalmente.

Essa abordagem pode ser útil quando não se deseja expor portas, por exemplo, ao rodar um MySQL com network host, operando-o como se estivesse localmente instalado. Contudo, pessoalmente, prefiro sempre utilizar a bridge e expor as portas com o parâmetro "-p", pois considero essa abordagem mais segura, especialmente para usuários de Mac. Portanto, embora seja importante conhecer essa funcionalidade, ela sempre funcionará melhor no Linux, embora também funcione no Mac e no Windows, com eventuais relatos de erros inesperados.

Portanto, aqui temos a network funcionando com o driver host. No próximo vídeo, abordarei como configurar um container para se comunicar com uma aplicação na máquina sem necessariamente utilizar o host. Vamos prosseguir.

## Transcrição

**[00:00]** Bom, pessoal, agora eu quero falar com vocês sobre um outro tipo de driver de rede, que é o chamado host, tá? E esse cara, você tem que usar ele com muito cuidado, principalmente por conta do sistema operacional. Como você deve saber, Docker é algo feito para Linux, tá? E o que você pode fazer com o Dockler na hora que você tá manipulando o Networks? Eu posso fazer com que a rede dos meus containers, ok? Ela possa, no final das contas, se comunicar com a rede do meu host, ou seja, com a rede da minha máquina. Então isso significa que, ou seja, com a rede da minha máquina. Então isso significa que, por exemplo, se eu subir um Nginx e rodar um localhost na minha máquina, eu vou estar acessando o container do Nginx sem precisar daquele "-p", para publicar a porta, porque a rede do container, as redes do container, o meu container, ele começa a fazer parte da rede do meu computador.

**[01:08]** Quando que você vai usar isso? Eu digo que quase nunca. Quais são as exceções? Olha, dependendo da situação, se você tem uma máquina que você vai ter muita requisição, ele vai falar com muita rede, e essa máquina não está rodando, vamos dizer ali num sistema operacional principalmente Mac ou Windows às vezes é comum você trabalhar com esse tipo de coisa, porque você quase que não vai sentir uma diferença entre a rede do seu computador e as redes do container então isso vai funcionar de forma transparente. É como se um container estivesse na mesma rede ali da sua máquina, como se ele fosse um próprio software dentro da sua máquina, tá?

**[01:54]** Mas, assim, não é algo muito comum que eu vejo, tá? Eu acredito que rodar isso de forma isolada é muito mais seguro para a gente não gerar essas complicações, mas isso é possível. Beleza? Agora, o ponto de tudo isso aqui é o seguinte, esse recurso, ele funciona muito bem no Linux, tá? Esse recurso, ele funciona muito bem no Linux. No Mac e no Windows, esse cara, por padrãorão de forma geral a vida inteira ele nunca funcionou ok? agora a Docker Inc. ela tem o Docker Desktop e no Docker Desktop existem recursos que você pode ativar esse tipo de network para que o seu Mac ou para que o seu Windows ele consiga trabalhar no formato de host.

**[02:48]** Então, essa é uma opção. Porém, esse negócio às vezes não funciona direito. Então, eu não rodaria isso, obviamente, em um ambiente de produção. Apesar que você não vai rodar o Mac, o seu Windows em produção com o Docker, você vai rodar o Linux nesse caso. Mas, de forma geral, eu não dependeria desse recurso, especificamente para os meus softwares, utilizando esse tipo de rede host, principalmente no Mac e no Windows. Eu sei que ao longo do tempo, e talvez até mesmo na hora que você esteja assistindo esse vídeo, esse recurso pode estar muito mais maduro. Ele iniciou como um recurso beta dentro do Docker Desktop. Hoje, pelo menos no momento da gravação desse vídeo, ele nem está constando mais como beta, mas eu já vi muita gente falando que às vezes acontecem alguns erros inesperados.

**[03:45]** Então, eu sempre recomendo você trabalhar isso no formato de bridge ou uma outra manha que eu vou passar aqui pra vocês, tá? Então, vamos lá. O que eu quero trazer aqui pra vocês é o seguinte, como que eu trabalho com esse outro tipo de driver chamado de host, tá? Se eu dar um docker network ls, você vai ver aqui que eu tenho uma network chamado de host, e o driver dela é host, tá? O que isso significa? E se eu criar um container falando que a minha network é host, basicamente esse meu container, ele vai poder ser visto da rede local do meu computador eu vou mostrar um exemplo claro aqui pra vocês eu vou dar um docker run menos d menos menos name vou chamar isso de nginx o nome da minha aplicação tá difícil hein nginx menos menos network tá difícil, hein?

**[04:45]** Nginx menos menos network eu vou colocar host aqui na frente vou pedir pra ele subir o Nginx um ponto importante também, tá? se você estiver usando Mac ou Windows ou qualquer coisa desse tipo, né? que seja diferente de Linux normalmente no Docker Desktop você tem que ativar essa opção pelo menos pra mim ele não vem ativo por pad Desktop você tem que ativar essa opção. Pelo menos pra mim ele não vem ativo por padrão. Você tem que ativar. Quando nós formos falar sobre Docker Desktop, aí eu mostro pra vocês de uma forma mais específica ali, tá? No meu caso aqui, no meu computador, ele já está ativo no meu Docker Desktop. Então, é importante você saber esse tipo de coisa. Deixa eu até pegar aqui, cadê meu Docker Desktop? Tá aqui, go to dashboard, aqui, esse cara aqui é meu Docker Desktop, só pra você ficar sabendo.

**[05:34]** Aí, se você for nas configurações aqui desse cara, e depois em Resources, Network, você vai ver que tem essa opção aqui, Enable Host Networking, né? Então, isso tá permitindo com que eu faça esse host ser utilizado, tá? Então, isso aqui funciona. Se eu não me engano também, galera, você não precisa escrever Network inteiro, menos Net, eu acho que funciona também. Mas o grande ponto aqui é, eu vou rodar esse cara. Essa opção minha está ativa no meu Docker Desktop. Então, em tese, essa parada está funcionando. Eu vou dar um Docker PS para a gente ver. E você vai ver que o meu Nginx está rodando normalmente aqui para mim.

**[06:20]** Então, não tenho problema com o meu Nginx. Agora, eu não sei se você lembra que para eu acessar o Nginx, na hora que eu criava o meu container aqui, eu tinha que colocar o "-p", sei lá, 8080, 2.80, ou seja, apontar a porta 8080 da minha máquina para a porta 80 do meu container. Como o meu tipo de network é host, eu não preciso mais disso, porque o meu container está na rede do meu computador. Então, eu não preciso mais fazer esse redirecionamento de porta. Então, em tese, se eu digitar um curl localhost aqui, o que está acontecendo? Eu estou acessando o Nginx, que está rodando no meu container, mas o tipo de network dele é host, e é por isso que você vai ver esse resultado aqui funcionar.

**[07:11]** Quando você pode usar isso também de forma geral? Quando você não quiser ficar expondo portas, sei lá, eu vou rodar um MySQL, eu boto o network host, aí eu trabalho com o MySQL como se eu estivesse rodando ele no local, no meu computador também. É uma forma, mas eu ainda prefiro sempre usar a bridge e eu exponho a porta com menos P. Eu acho que é mais seguro, principalmente porque eu sou usuário Mac. Então, para que eu quero colocar esse tipo de complexidade a mais se basta eu fazer uma exportação de uma porta? Então, publicação de uma porta. Então, mas tá aqui. É importante você saber, funciona, tá? Ele sempre vai funcionar melhor no Linux, porque o Docker foi feito pra Linux, mas no Mac e no Windows funciona também, mas né? Há relatos que podem ocorrer erros inesperados por conta disso.

**[08:06]** Beleza? Então está aqui, network trabalhando com host. E você deve estar pensando, tá, mas e se eu não quiser necessariamente acessar, configurar host como é que eu faço pro meu container por exemplo, falar com a minha aplicação da minha máquina eu vou falar sobre isso no próximo vídeo, vamos nessa

---

← [Containers em múltiplas networks](../m08-network/f402-m08-a04-containers-em-multiplas-networks.md) · [Entendendo o host.docker.internal](../m08-network/f402-m08-a06-entendendo-o-host-docker-internal.md) →
