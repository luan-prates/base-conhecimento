---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "OCI e Runc e Containerd na prática"
aula: 6
titulo: "Containerd e runc"
duracao: "05:09"
status: transcrita
conteudo_id: 14582
video_id: "94059575-49ec-4ea3-b5e5-e85bd4063607"
temas: []
---

# Containerd e runc

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [OCI e Runc e Containerd na prática](f404-m03-oci-e-runc-e-containerd-na-pratica.md)

← [OCI e runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a05-oci-e-runc.md) · [Instalando e configurando o runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a07-instalando-e-configurando-o-runc.md) →

## Transcrição

**[00:00]** Bom pessoal, eu acho que ficou um pouco claro pra vocês o papel do ContainerD e o papel do RunC RunC executa, ContainerD gerencia e orquestra esses caras de forma geral Então vamos lá, ContainerD Ele é um daemon que atua como runtime de alto nível Ele não é tão alto nível, você vai perceber Mas ele é mais alto nível do que o Run-C. Então, o que acontece? O Container-D gerencia o ciclo de vida dos containers. Download de imagens, armazenamento, rede, monitoramento dos containers. Quando um container é iniciado, o Container-D monitora para garantir que esse container está em execução.

**[00:47]** Quando eu estou falando do run C, olha só que interessa. O run C, ele é um runtime de baixo nível que lida diretamente com a criação e a execução dos processos nos containers. O foco dele é inicialização e execução. Então, ali no run C, a gente tem todas as propriedades que a gente precisa para que o container execute. Ele consegue ter todas as implementações para que os namespaces, os cgroups, a execução, tudo o que está acontecendo ali no container, ele consiga manter esse cara rodando. Mas eu também falei que o container D, ele giga manter esse cara rodando. Mas eu também falei que o container D, ele gerencia esse ciclo. Ele executa também os containers. Mas, o que que acontece? O run C, junto com o container D, eles têm uma integração. Então, eles rodam em conjunto.

**[01:45]** Então, quando o container D, ele utiliza o run C como container runtime para a execução dos containers. Então, olha que interessante. Quando um container é iniciado, o container D delega ao run C a tarefa de criação e execução de containers. O container D é mais alto nível. Ele gerencia o ciclo de vida, ele cria a rede, ele faz download de imagens, ele consegue parar, executar um container. Mas por baixo dos panos, quando eu falo container vai rodar, eu vou dar um run no meu container, o runC vai lá e fala, o container D fala, o run C, por favor, cria esse container aqui para mim, e o run C, ele faz isso.

**[02:35]** Então, eles separaram as responsabilidades de criar, executar e gerenciar o container. Quando o run C sobe o container, para garantir que esse container rode, quem faz isso é o container D. Mas quem executa o container pela primeira vez é o runC. Então, o container D não roda sem o container runC. E rodar o container C a gente consegue, porque ele simplesmente vai criar e executar o container. Mas daí a gente fica totalmente limitado a todo o ecossistema em volta para gerenciamento de containers. Então esse aí é um ponto importante para a gente saber.

**[03:21]** Após o container em execução, o container D assume a responsabilidade de fazer o monitoramento do estado do container. Então o run C subiu o container, o container D mantém o estado desse cara. Tá parado, tá funcionando, teve problema, teve erro, quais são os logs, todos esses tipos de coisa, quem responde por isso é o container D. Então, acho que esse é o principal ponto que a gente tem que levar em consideração. Agora, galera, a gente chegou num momento prático, como eu falei pra vocês. Coisas mais essenciais aqui são importantes. Então, antes de a gente usar Docker, na realidade, a gente tem cursos focados em Docker.

**[04:10]** Nosso objetivo nesse deep dive aqui é entender como que o Docker conseguiu abstrair, inclusive, o container G, criando toda uma coisa em volta para que a gente pudesse executar o container. Então, eu diria assim, Docker mais alto nível, container D, um pouco mais baixo nível, porque o Docker usa o container D, e para executar o container, o container D chama o run C. Então, é mais ou menos esse, é o fluxo de trabalho quando você dá um Docker run, por exemplo. A gente sabe que quando a gente cai no server, o docker d, que é o daemon do docker, esse docker d, ele mantém esse container d rodando e o container d usa o run c para trabalhar.

**[04:56]** Fechou? Essa é a ideia. Então agora a gente vai para o nosso Ubuntu para fazer a execução do container d mais o run c aqui na prática. Então vamos nessa.

---

← [OCI e runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a05-oci-e-runc.md) · [Instalando e configurando o runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a07-instalando-e-configurando-o-runc.md) →
