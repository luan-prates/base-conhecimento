---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Primeiros passos com Docker"
aula: 2
titulo: "Interagindo com o container"
duracao: "09:26"
status: transcrita
conteudo_id: 467
video_id: "3b363291-117f-449c-8d80-c1a16c3b4ac5"
temas: []
---

# Interagindo com o container

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Primeiros passos com Docker](dp05-m04-primeiros-passos-com-docker.md)

← [Criação e listagem básica de um container](../m04-primeiros-passos-com-docker/dp05-m04-a01-criacao-e-listagem-basica-de-um-container.md) · [Executando containers continuamente](../m04-primeiros-passos-com-docker/dp05-m04-a03-executando-containers-continuamente.md) →

## Transcrição

**[00:00]** Legal, você conseguiu executar os seus primeiros comandos com o Docker. Listou containers, criou containers, removeu, deu tudo certo. Mas vamos combinar uma parada? Essa execução foi meio ruim, foi meio bosta. Porque executamos ali o container, ele imprimiu a informação na tela e beleza, não fez mais nada. E a gente não quer isso, a gente quer funcional ali, fazer alguma coisa com o container. Então, agora, vamos entender um pouquinho como interagir com o container. Como é que a gente consegue executar um container e interagir com ele. Então, de novo aqui, vamos para o terminal. E eu vou agora mudar um pouquinho o nosso comando. Eu vou utilizar aqui o comando doc container run só que agora eu vou passar aqui é duas dois parâmetros eu vou passar aqui o it certo o it ele habilita o modo interativo ali do container e o t o tty ele me dá ali o terminal para eu poder conseguir conseguir interagir com o meu container, certo?

**[01:06]** E aí, o que eu vou fazer? Eu vou utilizar aqui docker container run. Agora, eu vou ter o terminal do container aqui para mim. Eu vou habilitar o terminal do container. Então, eu vou fazer o seguinte. Eu vou utilizar aqui uma imagem diferente. Eu vou utilizar a imagem do Ubuntu. Pô, Fabrício, a gente vai ter o Ubuntu instalado aqui rodando? É isso aí. A gente vai ter o Ubuntu aqui rodando só aqui no container. E aí, eu vou ver aqui, vou especificar depois da imagem, o barra bin barra bash. Por quê? Porque aí eu estou falando para ele, olha, eu quero executar esse container em modo interativo, habilitando o TTY e inicializando ali com o batch. Estou falando, ó, começa, inicializa esse container com o batch.

**[01:53]** Então, executo aqui, ele vai fazer o mesmo processo, vai verificar ali a imagem, não tem a imagem do Ubuntu local, ele vai pegar do Docker Registry e vai armazenar aqui e executar aí o container pra mim você percebe que o terminal mudou, eu antes tava com o meu usuário aqui, Fabrício Veronese, com FSV Desktop, que é o nome da minha máquina, e agora eu não tenho mais eu tenho usuário aqui, root ou seja, eu tô com o super usuário do sistema operacional e aqui o nome da minha máquina não é mais FSV Desktop, é esse conjunto aqui de caracteres. E se a gente notar aqui, parece o ID de um container. Se eu abrir aqui um terminal, um outro terminal, e executar o docker container ls, olha lá, olha a diferença.

**[02:47]** Eu agora estou com um container executando continuamente. Eu tenho aqui o container id igualzinho aqui, o que está definido aqui no host. Eu tenho aqui o nome da imagem. Eu tenho o comando de inicialização, que foi barra bin, barra bash, que foi, olha, eu quero entrar em modo interativo, eu quero abrir tal tty, que é o terminal, e eu quero inicializar com o bash. Então, eu botei o bash, aqui foi o comando de inicialização, foi criado há 43 segundos atrás, ele está ali no status up, ele está levantado, vamos dizer assim, há 43 segundos, e aqui o nome que ele gerou aqui para mim, certo? Bom, legal, né? Então, aqui eu já tenho o container em execução.

**[03:32]** E agora, se eu der uma olhada aqui, cat barra etc barra os release, olha lá, eu estou com uma versão aqui do Ubuntu, que é a 22.04 na última versão aí do Ubuntu então eu tenho aqui um sistema operacional tem uma distribuição Ubuntu completa eu posso ver aqui posso criar arquivos eu viro aqui ó pwd a todo o diretório raiz mas se eu ver aqui botar, pwd, ah, estou no diretório raiz, mas se eu vir aqui e botar o pwd, agora estou no barra root, eu posso criar aqui um arquivo .txt, né? Ele vai estar aqui com o arquivo, eu posso trabalhar aqui da maneira que eu quiser.

**[04:18]** Inclusive, eu posso também, né, executar aqui a instalação de pacotes, como por exemplo, vamos ver aqui o call. Eu não tenho o call aqui instalado, mas eu posso vir aqui, apt update, para atualizar a lista de repositórios. Eu estou como root, não preciso utilizar o sudo, então ele vai atualizar a lista de pacotes para mim. Eu posso também, apt install curl, certo? Aqui eu posso, poderia colocar aqui o yes, se eu quisesse, ou não. Aqui não vou colocar, ele vai pedir para eu confirmar. Ele vai confirmar agora. Beleza. Então, agora eu tenho aqui o curl instalado. Se eu olhar, tem aqui o curl instalado, funcionando de boa.

**[05:08]** Eu posso executar aqui, inclusive, CURL http://www.google.com. www.google.com executo executa que me dá o código da página do google certo? e aí pra sair eu venho aqui exit e vamos ver o que vai acontecer, eu agora listando aqui novamente opa aqui não saiu, eu botei errado exit, vai dar certo agora sim ó ele agora inclusive devolveu aqui o terminal para mim aí não tinha devolvido o exite saiu do container e agora sim se eu listar esse cara olha lá ele não tá mais ativo, eu tenho que vir aqui ls-a e aí ele vai mostrar aqui o container em modo exited aí eu posso remover esse cara docker container rm ele vai e remove aqui para mim se eu instalar novamente não tá mais lá certo e, tem um ponto muito importante.

**[06:25]** Eu falei que o container é sempre criado a partir de uma imagem. E tem um detalhe muito importante. O container é efêmero. Ele nasce e morre a qualquer momento. E quando você mata um container, como a gente fez aqui, o estado dele também é eliminado. o estado dele também é eliminado. Então, o que significa? Se eu executar novamente a criação aqui de um container, aqui com esse mesmo comando, docker container run menos it barra bin barra bash com Ubuntu, e executar esse cara, eu vou até fazer o seguinte, eu vou executar ele de novo, só que eu vou passar aqui um outro parâmetro, que é o menos menos rm, e a gente vai ver o que ele faz. Na verdade, o que ele faz?

**[07:15]** Assim que você entrar em modo exit, assim que você sair com o container, ele vai fazer a auto-exclusão do container, ele vai excluir o container assim que ele sair. Então, dessa forma, eu não tenho que eliminar o container depois. Mas o que acontece quando eu executo aqui, agora, esse container novamente? Eu crio um novo container. Primeiro, o ID é diferente. E se eu vir aqui, lá no meu diretório home do root, e der um ls, o arquivo não está lá. E se eu executar aqui o pwd, o curl, ele também não vai ser encontrado. Por quê? Porque aquele container que eu criei o arquivo, que eu instalei o curl, ele foi eliminado. Ele morreu. Então, eu perdi todo aquele estado do container. Isso tem que ficar muito claro aí para você.

**[08:06]** Toda vez que você executa um container e armazena arquivos, instala pacotes dentro dele e elimina esse container, tudo que está dentro dele é eliminado e você vai utilizar ali novamente uma imagem, ou melhor, um container baseado na imagem, direto do zero ali daquela imagem certo então isso é muito importante guarda isso com você e a Fabrício como é que eu faço para manter o estado manter as informações calma a gente vai ver isso depois mas é importante você agora que tá começando com containers entender isso aqui isso aqui é muito importante certo então vem aqui agora e agora se eu está posso estar até aqui ó docker container ls menos a eu não tenho container nenhum porque eu passei aqui o menos rm eu passei o rm para ele excluir o container assim que ele sair, certo? Bom, legal.

**[09:07]** A gente conseguiu interagir um pouquinho com o container, mas a gente ainda não está trabalhando da maneira que gostaria, porque a gente criou o output no container, a gente entrou em modo interativo, interagiu com o container, mas não processou nada ali, não tinha nada ali executando continuamente. Então, bora fazer isso agora no próximo vídeo.

---

← [Criação e listagem básica de um container](../m04-primeiros-passos-com-docker/dp05-m04-a01-criacao-e-listagem-basica-de-um-container.md) · [Executando containers continuamente](../m04-primeiros-passos-com-docker/dp05-m04-a03-executando-containers-continuamente.md) →
