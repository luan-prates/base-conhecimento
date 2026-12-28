---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Base de segurança em containers e imagens"
aula: 4
titulo: "cgroups"
duracao: "09:10"
status: transcrita
conteudo_id: 16646
video_id: "2e313438-0b80-44c9-b7dc-9d974bcfb7f9"
temas: []
---

# cgroups

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Base de segurança em containers e imagens](f405-m06-base-de-seguranca-em-containers-e.md)

← [Relação de containers com o kernel do Linux](../m06-base-de-seguranca-em-containers-e/f405-m06-a03-relacao-de-containers-com-o-kernel-do-linux.md) · [Fundamentos do gerenciamento dos usuários do linux](../m06-base-de-seguranca-em-containers-e/f405-m06-a05-fundamentos-do-gerenciamento-dos-usuarios-do-linux.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre o Cgroups, ou Control Groups. Esse recurso surgiu alineados da década de 2000, foi criado pela Google para o Linux, e permite que nós isolemos e limitemos o uso de recursos de um processo. Você já tem isso na sua máquina. Esse recurso já existe desde lá do final dos anos 2010 Ele já vem por padrão, ele foi incorporado no kernel do Linux Então você já tem várias configurações na sua máquina Inclusive se a gente vier aqui e fizer um ls barra sys fs cgroup Que são todos os cgroups configurados para várias questões da minha máquina Cada máquina vai ter as suas devidas configurações. Se a sua máquina tiver o systemd, a gente pode fazer o systemctl status, aí nós vamos ver que uma hierarquia posso ter Segroups alinhados, aqui tem o que é chamado de slices. Para o meu usuário, por exemplo, posso criar um slice falando que quem roda em cima do usuário 1000, que é o meu usuário, tem tanto de CPU e tanto de memória. Dá também para poder fazer limitação de disco.

**[01:31]** Então, o que acontece com container é justamente a atribuição de um cgroup, mas por padrão no Docker não tem nenhuma limitação aparente. Ele vai usar os recursos de forma indiscriminada. Até que em desenvolvimento não tem problema. A gente poderia passar, na verdade seria até recomendado para poder fazer limitação dos recursos, mas em produção não tem o que fazer, você tem que fazer uma limitação desses recursos. principalmente porque senão um container só ele pode consumir todo o CPU e toda a memória da máquina e também existe um ataque muito comum que é usar alguma brecha de alguma coisa que está executando no container para aquilo consumir 100% de CPU e 100% de memória para ver se a máquina host cai. Aí caem todos os containers que você está rodando lá. Quando você está usando Kubernetes ou serviços gerenciados de containers, acaba que você é obrigado a fazer essas configurações. Mas quando você cria o seu servidor colocando Docker, Compose, um Docker Swarm, às vezes não se coloca essas limitações, então você tem essa brecha. Nós temos que ter essa limitação de recursos. Nós podemos fazer isso facilmente com o Docker, rodando o comando docker run. Vamos rodar aqui um alpine.

**[03:00]** Então vou colocar "-rm", para não dar o lixo do container. Aí eu posso passar "-cpus", e aqui eu coloco baseado no número de cores que você quer habilitar. Então eu posso passar aqui que eu quero utilizar no máximo uma CPU. Posso passar também memória. Aqui em memória, nós podemos colocar M, por exemplo, para... na verdade, M minúsculo para Mega ou G para Giga. E não se limita somente isso aqui. Daqui a pouco eu vou mostrar um arquivo com o Docker Compose, como nós podemos fazer essas configurações já no Docker Compose, mas existem muito mais opções em cima de CPU, de memória e também de disco. Mas só isso aqui já faz com que a gente consiga rodar esse container limitado. Então, eu vou dar um Alpine e de alpine nós podemos fazer aqui um tail-f-dev-nu só para poder manter o container de pé ele vai ficar aqui rodando, então com uma outra aba, a gente sabe que o container está rodando aqui, nós podemos fazer uma a ferição dos recursos que estão sendo utilizados. Então, obviamente de CPU, porque aquele tail só vai ficar lendo o dispositivo nulo, não vai mostrar nada, mas aqui nós já vemos a limitação de memória, então ele pode usar no máximo os 512. Está utilizando apenas 10% no momento.

**[04:41]** Também nós temos limitação em termos do uso de input-output, exatamente para a questão do disco. Eu vou mostrar isso daqui a pouco. Eu posso limitar até mesmo a taxa de leitura e de escrita desse container. É assim que nós fazemos isso em produção. Aqui no Docker Compose, nós vamos ver muitas opções que podem ser passadas então no próprio docker compose na opção de deploy isso aqui é suportado pelo docker compose por padrão mas quando se você for usar o docker em produção mesmo você quer usar o docker use o docker swarm então ele vai ler essa parte aqui do deploy. Nessa parte de ressources, eu posso colocar limites e o que está reservado. O que está reservado é o que ele tem que reservar no início para que ele contene. Então, eu posso colocar CPU, posso colocar memória. Estou reservando 0.5 de CPU, 256 GB de memória, mas o limite desse container vai ser 1.5 de CPU e 512.

**[05:54]** nós conseguimos chegar a esse nível de refinamento. Ficou muito mais fácil de escrever isso aqui no Docker Compose. Também nós podemos colocar limites como RAM mais SWAP, que é a troca que vai ser usado do próprio disco como memória também. Podemos colocar prioridades da CPU com o CPU Shares. que o padrão é 1024, mas se eu tiver um container que o CPU shares é 1024 e esse aqui é 512, então nós sabemos que esse aqui vai ter uma prioridade reduzida pela metade em detrimento do outro, quando eles vão estar disputando a CPU disponível ali.

**[06:45]** Também tem esse blkioconfig, que é o block IOController, que vai controlar o input e output do container. Com o peso igual a 300, que o padrão dele é 1.000, nós podemos colocar uma prioridade no momento que muitos estiverem fazendo operações no disco. Então, esse aqui tem uma prioridade quanto menor, menos prioritário. Então, ele não vai estar ali entre os primeiros. Com o deviceRead bps e o deviceWrite bps, nós controlamos aqui a partir desse dev sda, estou controlando com o read a taxa de leitura e escrita, read, write.

**[07:34]** Nós podemos colocar isso também. Tudo isso aqui faz parte desse SeedGroup. Em muitas situações, essa limitação faz com que a gente evite problemas de uso desnecessário de recurso. de ataques que vão fludar a máquina host, vão fazer cair, isso serve para qualquer ambiente, se você tem o seu servidor, se você tem Kubernetes ou qualquer outra máquina. Muitas vezes a gente não se preocupa com isso, mas você pode ter containers que não são prioridade, então uma configuração aqui do block.io.controller faz com que você limite mais ele, sobrando para outros A questão de CPU também faz com que você tenha um limite para aquele container, e se for o caso que a sua operação está com muita demanda, seria interessante criar réplicas e não colocar um container com muito recurso, porque aí você ganha mais resiliência a falhas, porque se você tiver réplicas Então você impede que o seu serviço deixe de continuar a ser oferecido. Então todas essas são boas práticas e manhas que nós devemos entender para poder fazer essas configurações. E, obviamente, muitas vezes essas configurações não são feitas de forma perfeita.

**[08:56]** você vai fazendo essas configurações também com ferramentas de monitoramento para entender o que está acontecendo no ambiente e aí você vai fazendo essas configurações ficarem mais maduras ao longo do tempo.

---

← [Relação de containers com o kernel do Linux](../m06-base-de-seguranca-em-containers-e/f405-m06-a03-relacao-de-containers-com-o-kernel-do-linux.md) · [Fundamentos do gerenciamento dos usuários do linux](../m06-base-de-seguranca-em-containers-e/f405-m06-a05-fundamentos-do-gerenciamento-dos-usuarios-do-linux.md) →
