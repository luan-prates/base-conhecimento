---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Ansible"
modulo: "Trabalhando com Playbooks"
aula: 8
titulo: "Realizando join no manager"
duracao: "11:31"
status: transcrita
conteudo_id: 7383
video_id: "32faf526-8042-488f-bce8-c146f894efd4"
temas: []
---

# Realizando join no manager

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Ansible](../f312-ansible.md) › [Trabalhando com Playbooks](f312-m03-trabalhando-com-playbooks.md)

← [Inicializando docker swarm](../m03-trabalhando-com-playbooks/f312-m03-a07-inicializando-docker-swarm.md) · [Fazendo deploy da stack](../m03-trabalhando-com-playbooks/f312-m03-a09-fazendo-deploy-da-stack.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior, o que a gente fez? A gente inicializou o modo SWARM aqui. E outra coisa que a gente fez também, nós conseguimos pegar os dados do token do SWARM, token para o worker, para que os nossos outros nodes consigam fazer o join. Agora, o que a gente vai fazer no final das contas? Vamos trabalhar da seguinte forma, nós vamos duplicar esse camarada e nós vamos criar um camarada aqui para o worker. Então, esse comando foi realizado apenas no manager, esse comando aqui vai ser realizado apenas no worker. Ou seja, esses workers a gente já sabe o que eles são.

**[00:46]** No final das contas, a gente sabe que eles fazem parte do nosso grupo, do nosso inventário, que vai rodar nesses dois IPs. Então, o que acontece? Nesse momento, eu vou ter que rodar mais um ansible-galax-docker-swarm-worker. Aí eu tenho que dar um init, né? Docker-swarm-worker, vou copiar aqui, vou chegar agora aqui e esse cara vai iniciar. Tô feliz e contente e agora a gente vai para o cara mais tricky, o cara mais chatinho aqui que realmente a gente tem.

**[01:31]** Opa, aí eu rodei ele fora da pasta. Maravilha, não tem erro. Então, o que acontece? Esse cara aqui, ele tem as tasks dele e nessas tasks dele aqui, pera um pouquinho, docker-swarm-manager, abriu errado, né? Swarm-worker, esse cara aqui. E nessas tasks aqui que a gente vai colocar, a gente vai fazer apenas uma task, que é fazer o cara dar o join no worker desse camarada, tá? Essa que é a grande sacada. O grande ponto é que pra gente fazer o docker dar o join, nós temos um pontinho muito importante mesmo. E adivinha qual que é esse ponto? A gente tem que saber conseguir pegar o token que esse cara aqui gerou, a gente tem que conseguir pegar o IP desse cara e a gente tem que conseguir pegar o IP das nossas próprias máquinas para conseguir trabalhar.

**[02:29]** Então, isso aqui que a gente tem que ficar ligado. Então, vamos lá. Eu vou colocar name aqui, eu vou colocar join in a swarm cluster, legal? Aqui eu vou colocar docker-swarm aqui pra mim e agora aqui eu vou dar um state e eu vou dar aqui um join. E agora que ele vai ver, a gente tem o join, a gente precisa do advertiser-ddr, o que é o advertiser-ddr? Na realidade, é a URL do nosso próprio node, tá? É a nossa, a URL não, o IP do nosso próprio node. Como que eu pego o IP do meu próprio node? Na realidade, nesse caso, aqui é simples, que é o ansible-default-ip, aqui é o default-ip-address, ipv4-ip-address aqui, tá?

**[03:25]** Então, esse aqui é o nosso primeiro cara, eu vou colocar isso aqui entre aspas e beleza. Com isso, eu já tenho o IP, o meu IP. Agora, o que que eu preciso também? Eu preciso do token, tá? Que eu vou precisar, que eu vou trabalhar. Mas o token, eu peguei aqui, ó, join-token-worker. Então, eu preciso acessar os dados dessa máquina, desse playbook, pra conseguir pegar as informações. Como que eu consigo fazer isso? Da seguinte forma, olha só que muito louco. Existe um objeto aqui, tá? Chamado host-vars, tá? São as variáveis dos hosts. E eu quero pegar esses host-vars, eu quero entrar aqui e pegar os meus grupos, legal?

**[04:16]** Dentro dos meus grupos, eu sei que eu tenho máquina manager, né? Ou seja, olha só que interessante. Se eu chegar aqui, eu não tenho meu manager, então eu tô querendo chegar e chegar no IP desse cara. Eu quero chegar nessa máquina aqui pra eu pegar a informação dela, tá? Então, eu tenho o grupo manager. Mas, eu quero pegar aqui, eu posso ter diversas máquinas manager, certo? Então, eu vou falar que eu quero a primeira, ou seja, eu quero a máquina 0 aqui pra mim. E agora que eu tenho a máquina 0 que eu quero pegar, eu vou colocar aqui, dessa máquina 0, eu quero o join-token. Worker, legal?

**[05:02]** Da onde que vem esse join-token worker? Daqui, ó. Foi da onde que eu gravei, ó. Join-token worker, tá? Join-token worker, que é esse aqui. Então, eu acessei aquela máquina 0 e peguei o worker, o join-token que ela veio. Mas fora isso, eu também preciso pegar o IP dessa máquina, porque ele vai dar um join no IP, tá? Passando aquele token. Então, eu preciso também pegar o IP dessa máquina aqui. Como é que eu pego? Na realidade, é bem parecido com o que a gente acabou de fazer, tá? Eu vou colocar aqui o meu remote, ADDR, tá? E aqui, eu vou fazer o seguinte. Eu vou, basicamente, copiar essa parte inteira primeira, que são os meus hostivais, até eu chegar na máquina, legal?

**[05:53]** E agora, eu vou pegar o quê? O Ansible default IP v4, legal? Que tava aqui, ó. Ansible IP v4, address, legal? Então, com isso aqui, eu consigo pegar o IP da máquina de destino, o IP da minha máquina e o token da máquina que foi gerada pra mim, né? Que é aquela máquina do cluster, legal? Então, esse aqui é o nosso maior ponto quando a gente está trabalhando aqui com Ansible, tá? A gente consegue ter variáveis pra gente conseguir trabalhar. Porém, a gente tem uma pegadinha aqui, galera.

**[06:38]** Quando a gente vai dar join em um cluster, ele vai dar join, e no caso do Ansible, ele dá um join usando a porta 2377, tá? Mas, olha só que interessante. Se eu chegar aqui e for em security, em qualquer uma das minhas máquinas, você vai ver aqui que o meu security group que a gente gerou, ele tá dando permissão de inbound somente na porta 22, na porta 22. E se eu quiser rodar esse comando agora, a gente não vai conseguir se conectar, legal? Então, o que eu vou fazer aqui nesse camarada, aqui nesse nosso caso? Eu vou adicionar, tá? Essas nossas regras.

**[07:27]** E eu vou fazer a regra mais linda do mundo aqui pra vocês, tá? A regra mais básica do mundo é all aqui pra mim. All traffic, legal? Com a all traffic, o que eu estou dizendo no final das contas? Qualquer máquina, em qualquer porta, pode bater nessa minha máquina, legal? Então agora, as portas estão abertas e escancaradas pra que eu consiga trabalhar e agora eu consigo chegar nessas máquinas e eu vou ter permissão pra bater nelas, legal? Agora que eu tenho essa permissão, inclusive aqui, tá? O que nós vamos fazer? Nós vamos chegar aqui. Nós vamos nesse nosso main.

**[08:16]** Ele tá com o worker, ele tá com o docker swarm worker, docker swarm manager. Então agora chegou a hora da verdade. Eu vou dar um ansible playbook. Bora rodar esse camarada, ele não achou o meu... Ah, roles. Agora vai. Vamos botar esse camarada pra rodar. Então ele vai passar primeiro na primeira máquina que a gente já tinha dado init. Até então aí não é segredo. E agora ele vai dar um join cluster aqui pra mim, tá? O primeiro que ele funcionou um e não funcionou o outro. E eu acho que eu sei o que que é, tá galera? É falha minha.

**[09:01]** Essa máquina aqui eu tinha testado antes de a gente tentar dar um join. E daí eu lembrei do problema da port. Então o que que eu vou ter que fazer? Eu vou entrar nessa máquina aqui rapidamente. SH. E eu vou fazer... Dar um cluster leave aqui pra gente, tá? Bom que você já vai aprendendo. Docker swarm leave. Pronto, saiu do cluster. Vamos rodar novamente que agora vai funcionar, tá? Uma máquina já entrou no cluster, né? A outra máquina agora vai poder entrar. Vamos ver. Ó, uma entrou agora. Então aquela hora essa tinha entrado, agora essa aqui entrou. Porque eu tinha esquecido de sair de um cluster que eu tinha entrado pra fazer testes antes de gravar esse vídeo.

**[09:49]** Beleza? Agora como que eu sei, tenho certeza que realmente eu dei um join? Eu vou fazer o seguinte. Eu vou nessa máquina aqui Ubuntu. Legal? Que é a minha máquina manager, se eu não me engano. E eu vou dar um docker node ls. Ah não, essa não é um manager. Ó, eu não consigo dar um ls numa máquina que não seja um manager. Somente o manager, ele tem a capacidade no docker swarm de listar os nodes. Então eu vou fazer o seguinte, eu vou sair dessa máquina. E vou entrar na minha máquina que é o meu manager. Como que eu sei a máquina que é o meu manager?

**[10:34]** Eu pego o ip daqui ó, manager, é o final 203. Então eu vou entrar aqui. Loguei na máquina. Docker node ls. Ah, sudo su. Docker node ls. E agora sim galera, olha só que maravilha. Eu tenho as minhas três máquinas dentro do meu docker swarm. Legal? Estou muito feliz, estou muito contente. Porque a gente acabou de criar um cluster swarm. E a partir de agora a gente pode começar a fazer deploys de stacks.

**[11:20]** Ou seja, de serviços que a gente pode colocar para rodar aqui nessas máquinas. Maravilha? Isso a gente vai vendo nos nossos próximos vídeos.

---

← [Inicializando docker swarm](../m03-trabalhando-com-playbooks/f312-m03-a07-inicializando-docker-swarm.md) · [Fazendo deploy da stack](../m03-trabalhando-com-playbooks/f312-m03-a09-fazendo-deploy-da-stack.md) →
