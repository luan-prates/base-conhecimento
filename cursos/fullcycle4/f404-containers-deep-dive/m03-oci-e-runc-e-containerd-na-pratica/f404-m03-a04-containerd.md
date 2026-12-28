---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "OCI e Runc e Containerd na prática"
aula: 4
titulo: "Containerd"
duracao: "10:39"
status: transcrita
conteudo_id: 14578
video_id: "02aceb92-bf6a-43a9-8b05-3b11e928be60"
temas: []
---

# Containerd

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [OCI e Runc e Containerd na prática](f404-m03-oci-e-runc-e-containerd-na-pratica.md)

← [Principais tópicos sobre containerd e runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a03-principais-topicos-sobre-containerd-e-runc.md) · [OCI e runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a05-oci-e-runc.md) →

## Transcrição

**[00:00]** Bom, pessoal, a gente falou agora há pouco sobre o RunC. O RunC é uma ferramenta de execução de containers. Mas a gente tem mais um cara aqui que atua em conjunto com o RunC, que é chamado de ContainerD. E é um cara que o Docker também utiliza. Então, olha só que interessante. O Docker utiliza o RunC, mas também utiliza o Contain, olha só que interessante. O Docker utiliza o runc, mas também utiliza o containerd. Vamos falar sobre esse cara. O containerd, ele é um container runtime também, de baixo nível, que gerencia o ciclo de vida dos containers, como execução, pausa, stop e remoção. Então, o que acontece? Se você perceber, o que acontece?

**[00:47]** Se você perceber, o Run-C, apesar de ele ser um cara mais de baixo nível, ele não foca apenas em executar o container. Ele foca muito mais no lado de gerenciamento dos containers. Então, novamente, como eu falei para vocês, o Docker inicialmente era um sistema monolítico onde tudo era gerado em um único binário. Quando houve a modularização dos componentes, o container D foi desenvolvido e o código fonte também foi extraído do monolito. Então, se você perceber, a gente tem o run C e a gente tem um container D. E nesse momento você deve estar inclusive se perguntando qual a diferença dos dois, já que eu falei que ambos são containers runTimes de baixo nível.

**[01:35]** Em 2017, a Docker doou o containerD para CNCF. Novamente, mais um componente extremamente importante que, além de executar, ele consegue gerenciar o ciclo de vida completo. Eu posso executar um container, eu posso pausar um container, eu consigo parar completamente um container e fazer a remoção desse container. Então, se você perceber, apesar de ele ser de baixo nível, o container D, ele é um pouco mais de alto nível se você comparar com o run C. O run C, o que ele faz? Ele cria o container e mantém o container em execução. Mas apenas isso não é o suficiente para que no ambiente, no ecossistema de containers, a gente consiga trabalhar, porque a gente precisa um cara em cima do Run-C para fazer esses tipos de operação em volta de um container que está rodando.

**[02:38]** Então, o que acontece? Atualmente, hoje, o Docker utiliza esse componente chamado de Containerd. E quais são os componentes que a gente utiliza quando a gente trabalha com Containerd? Então, é o seguinte, o Containerd tem um daemon, ou seja, é um serviço central que coordena todas as operações relacionadas aos containers, funcionando como um servidor de RPC para gerenciar o ciclo de vida dos containers. Então, se você perceber, a gente tem um serviço, tá? Que coordena a execução dos containers. Perceba que o Run-C, ele executa um container. O container-d, ele é um dos caras principais que, baseado nos containers que estão rodando, que normalmente são iniciados pelo Run C, tá?

**[03:33]** Esse cara, de um pouco mais alto nível, ele utiliza esses containers sendo executados e consegue gerenciar, e não apenas um container, mas diversos containers. Lembra que a gente falou que o Docker, ele tem o Docker D ali, que é um cara que coordena tudo que está rodando? O Docker utiliza ali no meio dessas operações, essa daemon, para conseguir trabalhar com essas tarefas de gerenciamento dos containers. O container D também tem uma interface que os usuários possam interagir com o daemon do container D, enviando comandos, recebendo respostas dessas operações, como a criação, execução e o gerenciamento dos containers.

**[04:28]** Então aqui novamente a gente está falando de client-server, que é exatamente a estrutura hoje que o Docker usa para manter todos os containers rodando e ali é aquele ponto único de falha normalmente porque se esses caras caem a gente perde o gerenciamento de todos os containers, um pouco diferente do Podman, que ele não trabalha dessa forma. Outra coisa interessante é a parte de armazenamento de imagens. O ContainerD, ele também consegue gerenciar o download, o armazenamento e a distribuição das imagens dos containers, garantindo que as imagens necessárias estejam disponíveis para a execução dos containers. Toda vez que eu tenho uma imagem, essas imagens são separadas em camadas, overlay file system, um file system que separa ali arquivos que quando eles rodam em conjunto, a gente consegue executar um container.

**[05:29]** Então, o nosso querido container D consegue fazer isso. E o container D tem a responsabilidade da responsabilidade para iniciar e supervisionar a execução dos containers. Então, se eu tenho um container rodando e esse container parou, o container D consegue fazer esse gerenciamento e dependendo de como você configurou, ele tenta subir o seu container novamente. Então, já existem ali um monte de abstrações, inclusive há abstrações que o Docker roda em cima do container D. Mas se você perceber, o Containerd é um componente essencial para o Docker funcionar, tá? E outra coisa interessante é que o Containerd, ele também fornece recursos para criação, modificação e exclusão de interfaces de rede, permitindo que os containers se conectem em redes conforme necessário.

**[06:25]** A gente percebeu, né, e eu acho que é tudo muito claro, que não adianta apenas um container listar a execução. Então, eu tenho um container que tem a minha aplicação e essa aplicação usa o banco de dados. Então, eu tenho que subir o container da aplicação, o container do banco de dados, fazer esses caras ali se comunicarem através de uma rede. O container de também ajuda a criar essas possibilidades de dados, fazer esses caras ali se comunicarem através de uma rede. Containerd também ajuda a criar essas possibilidades de você criar ali redes virtuais que rodam ali entre containers pra esses caras se comunicarem, tá? E existe também um plugin, né, que é chamado de Container Runtime Interface que implementa a interface do runtime de containers para o Kubernetes, permitindo que o container D seja utilizado como runtime em ambientes Kubernetes.

**[07:18]** No passado, o Docker era a ferramenta principal que você precisava instalar para rodar o Kubernetes. Era um fato. Como que instala o Kubernetes? Instala o Kubernetes, instala o Docker, o Kubernetes vai querer subir os seus pods, e aí o que acontece? Ele utilizava o Docker com todas as abstrações para que o Docker chamasse ali o container D. Existia um projeto chamado DockerChain, acredito que eu já falei, que ele era a interface entre o Kubernetes e o Docker. E o que acontece nesse momento? Há uma quebra em algum momento na comunidade que o pessoal falou que eles não iam mais dar conta do Docker Scheme e que se o Docker quisesse falar diretamente com o Kubernetes, ele teria que seguir essas interfaces que é chamada de CRI, Container Runtime Interface.

**[08:20]** Ali, o que aconteceu naquele momento? O Docker não implementava essa interface logo, saiu um grande buzz no mercado que o Docker não mais suportava o Kubernetes e aí, houve uma desinformação gigante em toda a comunidade eu lembro que quando lançou essa, como se diz essa publicação lá no site do Kubernetes todo mundo entrou em pânico eu gravei um vídeo imediatamente falando que não é porque o Docker não é mais suportado com o Kubernetes que eu não posso usar o Docker para desenvolver, gerar minhas imagens e fazer com que essas imagens rodem no Kubernetes as pessoas pensaram que todo mundo que trabalha com Docker não poderá mais fazer deploy no Kubernetes, porque o Docker não era mais suportado para o Kubernetes, mas ele não era mais suportado pelo runtime.

**[09:16]** Isso não significava que as imagens geradas pelo Docker, que seguiam os padrões da OCI, pudessem rodar no Kubernetes. O Docker não era apenas o runtime. Ele implementava padrões de imagens, por exemplo, que possibilitavam rodar no Kubernetes. Então, a única coisa que mudou nesse momento é que se você quisesse rodar o Kubernetes, o que ia acontecer? Você ia precisar utilizar outro container runtime e foi o que aconteceu, botaram outro sistema runtime, Docker não precisava mais ser instalado como dependência para rodar o Kubernetes. Simples assim. Então, quando a comunidade entendeu, ficou claro. Eu posso continuar usando o Docker, a única coisa é que se eu for rodar o Kubernetes, eu não vou instalar o Docker, mas eu vou utilizar um outro runtime.

**[10:08]** E aí a gente, durante todo esse processo, existiu a iniciativa do Cryo, por exemplo, que é um container runtime otimizado apenas para rodar um Kubernetes. Então é aí que é a história de todas essas coisas. E aí no próximo vídeo, a gente vai falar sobre container D versus o run C, porque eu acho que é aí que gera uma confusão. Porque se eu tenho run C, por que eu preciso do container D? E se eu tenho container D, por que eu preciso do run C? Então vamos lá.

---

← [Principais tópicos sobre containerd e runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a03-principais-topicos-sobre-containerd-e-runc.md) · [OCI e runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a05-oci-e-runc.md) →
