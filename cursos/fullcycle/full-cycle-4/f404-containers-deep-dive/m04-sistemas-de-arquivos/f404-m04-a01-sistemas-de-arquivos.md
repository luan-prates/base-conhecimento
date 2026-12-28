---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "Sistemas de arquivos"
aula: 1
titulo: "Sistemas de arquivos"
duracao: "06:01"
status: transcrita
conteudo_id: 14587
video_id: "f599d9cf-d257-434a-ac6d-3ecea2a3e3eb"
temas: []
---

# Sistemas de arquivos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [Sistemas de arquivos](f404-m04-sistemas-de-arquivos.md)

← [Tutorial de execução do containerd](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a11-tutorial-de-execucao-do-containerd.md) · [Entendendo tmpfs e procfs](../m04-sistemas-de-arquivos/f404-m04-a02-entendendo-tmpfs-e-procfs.md) →

## Transcrição

**[00:00]** Bom, pessoal, para a gente ir aí, vamos dizer, para a última parte desse nosso curso, Containers Deep Dive aqui para a gente, eu quero falar para você sobre sistemas de arquivos, tá? E por que eu coloquei entre aspas sistemas de arquivos? Normalmente, quando a gente fala em sistemas de arquivos, normalmente quando a gente fala em sistemas de arquivos a gente está acostumado com sistemas de arquivos meio que normais do nosso sistema operacional por outro lado, o que acontece existem alguns sistemas de arquivos ou pseudo sistemas de arquivos que eles são criados para facilitar a execução de containers, por exemplo, e pra uma outra série de coisas, né?

**[00:49]** Obviamente que eu quero focar muito mais nessa parte de containers, e é por isso que quando eu tô falando desses sistemas de arquivos, são na realidade pontos que os nossos containers, quando eles são executados, eles utilizam. Quando eu mostrei para vocês ali aquele nosso arquivo config.json, mostrando as especificações do nosso container que iriam ser executados, naquela parte de mounts, ele falava em quais pastas as coisas seriam montadas, ou seja, do sistema operacional pai, né? Para o container e também tinha a especificação dos sistemas de arquivos, tá? Então aqui, esse vídeo, esses vídeos aqui que a gente vai falar especificamente disso, eu quero trazer um pouco mais de clareza pra você, obviamente que eu não vou me aprofundar em sistemas de arquivos, mas eu quero que você saiba que isso existe, tá? Porque não existe mágica por trás da execução de containers, né?

**[01:52]** Não adianta você, por exemplo, pegar apenas todas as pastas de um Alpine Linux, tá? E tentar executar essa parada. Por quê? Porque apenas as pastas, mesmo que tenha um monte de arquivos dentro, elas não vão nos dar acesso, por exemplo, ao kernel. Que é onde a gente consegue fazer execuções de comandos, fazer I.O., ter recursos de rede e coisas desse tipo. Então, isso aí é muito importante. Da mesma forma que a gente precisa de diversas outras coisas, para a parte de devices externos, a gente tem muita coisa que é utilizada. E por conta disso, quando esses nossos containers sobem, no momento que eles sobem, esse monte de pastas são montadas e algumas delas são apontamentos para o próprio sistema operacional host, mas algumas outras passas também são montadas para utilização ali no container e você vai ver que algumas delas utilizam, por exemplo, um sistema de arquivo temporário.

**[02:58]** Esse tipo de sistema de arquivo, a gente vai falar sobre isso, ele ajuda na velocidade de execução porque ele tem algumas nuances um pouco diferentes com sistemas de arquivo padrão que a gente utiliza na nossa máquina, onde os dados, por exemplo, estão persistidos no disco. Então, vamos falar um pouco sobre isso, porque é extremamente importante que você entenda a necessidade de sistemas de arquivos diferentes para que a gente consiga fazer execuções do container acessando o sistema operacional pai, mas sem ter que instalar um sistema operacional inteiro da mesma forma que uma máquina virtual acaba fazendo. E eu acho que esse aí é o grande ponto.

**[03:44]** Toda vez que a gente está criando uma máquina virtual, ele está duplicando e reinstalando completamente o ambiente e tem uma camada de virtualização que possui. No nosso caso, quando a gente está falando de execução de containers, a gente não reinstala o sistema operacional. A gente tem as pastas que são utilizadas naquele container e a gente faz a montagem para que o container tenha acesso a alguns pontos importantes do sistema operacional para que ele consiga estar em execução. E é por conta disso, por exemplo, que você não necessariamente, quando executa um container, você precisa ter essas pastas. Nesse caso, por exemplo, que a gente deu o exemplo do Alpine Linux, eu quero um Linux rodando. Então, nesse caso aí, eu preciso ter as pastas do Linux, tem que ter os apontamentos e coisas desse tipo.

**[04:34]** Porém, existem imagens, por exemplo, que é baseado na Scratch, que é uma imagem completamente vazia. E essa imagem completamente vazia, ela vai permitir que você tenha apenas os arquivos que você precisa para rodar esse projeto mas você não tem comando nenhum você não tem sistema operacional nenhum ali trabalhando em conjunto para fazer a coisa rodar. Então é muito interessante como cada imagem de container ela possui as suas peculiaridades onde você consegue ter até acesso a um sistema operacional, ou como você tem algo completamente vazio, apenas por exemplo, com os arquivos que você quiser, ou até mesmo, né? Completamente vazio, sem nenhum arquivo ali dentro.

**[05:20]** Ou seja, uma imagem completamente em branco que você acaba tendo. Então, próximo vídeo, a gente vai começar a falar um pouco sobre cada um desses sistemas de arquivos. Novamente, a minha ideia aqui não é fazer um aprofundamento, depois, se você quiser, você pode até olhar isso com mais calma, mas o nosso ponto importante aqui é você entender que a gente tem diversos sistemas de arquivos ou pseudo sistemas de arquivo pra que nós possamos fazer execução de um container e ter acesso a informações que são importantes pra execução ali no sistema operacional, fechou? Então vamos lá pro nosso próximo vídeo onde a gente vai começar a falar sobre isso.

---

← [Tutorial de execução do containerd](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a11-tutorial-de-execucao-do-containerd.md) · [Entendendo tmpfs e procfs](../m04-sistemas-de-arquivos/f404-m04-a02-entendendo-tmpfs-e-procfs.md) →
