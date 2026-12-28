---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "AWS"
aula: 20
titulo: "Security group"
duracao: "12:37"
status: transcrita
conteudo_id: 11791
video_id: "99760212-f525-4d40-8717-e6f39f8b6996"
temas: []
---

# Security group

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [AWS](f314-m03-aws.md)

← [NAT gateway](../m03-aws/f314-m03-a19-nat-gateway.md) · [Destruindo tudo](../m03-aws/f314-m03-a21-destruindo-tudo.md) →

## Transcrição

**[00:00]** Mas, agora, eu quero falar com você sobre um outro ponto que é muito importante quando a gente fala em cloud, quando a gente fala em colocar a aplicação no ambiente de forma segura, principalmente, que é o Firewall. Quando a gente trabalha com um ambiente de nuvem ou com infraestrutura tradicional, eu sempre vou acessar uma máquina utilizando uma porta. No caso, o EC2, essa máquina que eu estou acessando lá em GeneXus, através da porta 80, o SSH, eu utilizo a porta 22 e por aí vai. Eu vou sempre utilizar uma porta para acessar um serviço na minha máquina ou no meu serviço que estiver rodando na nuvem.

**[00:47]** E, muitas vezes, eu posso querer restringir o acesso a essa porta por questões de vulnerabilidade, para evitar ataque, ou eu quero que apenas certas pessoas tenham acesso e, para isso, eu preciso utilizar o Firewall, que é justamente quem abre e fecha as portas nas minhas instâncias. Quando a gente fala de Firewall aqui na AWS, eu estou falando, na verdade, do Security Group. Se você olhar aqui, em segurança, a gente criou um Security Group que, na verdade, era o Wall, era aquele Security Group que, na verdade, liberava tudo, Firewall que tinha acesso liberado para tudo. Agora, a gente vai fazer o seguinte, a gente vai criar um Security Group e restringir mais os acessos.

**[01:37]** Então, vamos fazer o seguinte, eu vou vir aqui, vou colocar aqui em Security Group e vou criar um novo Security Group. Pô, Fabrício, mas é só esse nível de segurança que eu vou ter na AWS? Não, o Security Group é o nível de segurança vinculado a uma instância, no caso aqui uma EC2. Existem outros elementos de segurança na AWS, como o Network ACL, que é a nível de rede, mas eu não vou cobrir ele aqui no curso Full Cycle. Aqui, o objetivo é te introduzir os principais conceitos de cloud para a gente fazer o deploy da aplicação utilizando todas as ferramentas que você aprendeu aqui no Full Cycle.

**[02:25]** Então, o Network aqui, o Security Group, na verdade, aqui vai atender a gente. No caso aqui, eu vou criar meu Security Group, certo? E aí eu vou colocar aqui meu Security Group público, certo? Só vou criar aqui o público e eu teria que colocar aqui uma descrição, botar aqui meu Security Group público, certo? E aqui, no caso, eu vou colocar vinculado a minha VPC, certo? A minha VPC aqui que eu criei, certo? Toda vez que eu crio um Security Group, eu vou vincular a minha VPC, por quê? Porque como o Security Group é vinculado à instância, eu posso colocar aqui vinculado a qualquer elemento de infraestrutura que seja liberado colocar um Security Group.

**[03:22]** Por exemplo, EC2, a gente vai utilizar nos nodes do cluster Kubernetes que a gente vai criar daqui a pouquinho. Em serviços como o ECS, eu posso também vincular um Security Group. Ele é sempre vinculado a uma instância, ok? Então, eu poderia colocar aqui nos dois. No caso aqui, eu não vou. Deixa eu voltar aqui no Security Group, beleza. E aqui eu posso colocar as regras de inbound e de outbound, ou seja, as regras de entrada, ou seja, acesso à porta de entrada ou de saída. Saída, no caso, eu posso considerar a saída aqui o apt update. Eu estou saindo para a internet, eu estou saindo para consultar uma porta HTTP. Então, aqui entra o outbound.

**[04:09]** O inbound é quando você recebe uma chamada em uma porta. Então, por exemplo, eu posso colocar aqui, eu vou colocar uma regra onde todas as chamadas HTTP podem ser feitas por qualquer IP versão 4. Então, aqui eu estou botando o tipo HTTP e ele já pinge para mim, protocolo TCP, porto 80 e aqui, no caso, o Sustype é qualquer IP, certo? E botou aqui, 0.0.0.0.0. Então, se eu colocar isso aqui, eu estou dizendo, olha, qualquer um pode acessar a minha porta 80. Deixa eu colocar só esse carinha aqui, salvar, vou criar no Security Group, deixa eu criar esse carinha.

**[05:01]** Cadê? Vai, meu amigo, o que deu de erro aqui? Ah, não posso botar acento, não tem problema. Cria aqui o Security Group e agora eu vou fazer o seguinte, eu vou vincular esse cara, esse Security Group, a minha EC2. Venho aqui em instâncias, vou vir aqui em pública, vou digitar esse carinha, opa, botar aqui o público, vou, cadê, cadê, cadê, cadê aqui? Aqui em Security e aqui eu vou mudar o Security Group. E aqui eu vou remover esse cara e eu vou colocar o meu Security Group público. Salvo aqui. Ué, selecionei aqui, cadê, cadê, meu Security Group?

**[05:48]** Ah, tem que botar aqui o Edge. Salvei, esqueci aqui o botão, faz certo, dá certo, né? Beleza, então agora eu estou aqui no público, Security, aqui, mudei meu Security Group público. Então, agora, vamos ver aqui o que vai acontecer. Atualizo, funciona. Mas, se eu vir aqui, inclusive, eu devo ter perdido a conectividade, perdi, até travou aqui o meu console, mas se eu vir aqui agora, entrar aqui em .ssh e tentar acessar, aqui não está, mas vamos lá, vou pegar aqui o comando. Se eu tentar acessar agora a minha instância, cadê, conectar, pegar aqui o comando e eu tentar aqui conectar, olha lá, eu não consigo.

**[06:36]** Pô, Fabrício, não tem acesso à internet, eu não consigo acessar esse cara, não está lá o Internet Gateway? Está, mas o que acontece? Eu coloquei lá a regra do Security Group, deixa eu voltar aqui, aqui no Security Group, eu posso acessar, inclusive, aqui pelo VPC ou na EC2, né, aqui, eu coloquei na minha regra lá do Security Group que ele só tem o inbound da porta 80. Se eu quiser colocar .ssh, eu posso, eu tenho que vir aqui, adicionar essa regra, botar aqui o port range, aí eu posso colocar aqui de duas formas, eu posso vir aqui em .ssh e botar, ou posso botar um custom TCP e botar a porta 22, funciona também, que aí, aqui no custom TCP, eu consigo colocar qualquer porta ou range de porta, eu posso colocar aqui, sei lá, da 22 até, sei lá, 1.024, opa, 1.024, posso fazer isso, tá?

**[07:36]** No caso aqui, eu vou botar só a 22, certo? E eu posso também colocar aqui a UDP, eu posso botar aqui TCP ou UDP, ok? Funciona aqui, no caso, os dois, certo? Então, aqui eu vou botar TCP, não está diferente, eu vou botar aqui dessa forma, o src type, eu posso colocar qualquer IP, ou, olha aqui, eu posso botar o meu IP, faz sentido, pô, se eu estou acessando remotamente uma instância, pô, eu posso restringir que só o meu IP pode acessar essa porta 22, aí, quando chegar lá a chamada, ele vai, opa, esse endereço pode, ou então, esse endereço não pode, e aí ele bloqueia ou não o acesso a uma porta.

**[08:24]** Então, aqui eu posso fazer dessa forma, adiciono essa regra, não, isso aqui morre, não quero, e aqui eu salvo, aqui a regra, regra de inbound, de entrada, e aqui, se eu fizer agora, vou botar aqui agora, vamos lá, olha lá, consigo acessar de boa, porque eu adicionei aí a regra no security group. Se você reparar aqui no security group que eu criei, as regras de inbound estão aqui selecionadas, estou aqui, todas as SSH e HTTP, mas a de outbound, aqui, outbound rules, ele está aceitando qualquer tráfico para qualquer protocolo, e qualquer porta, e qualquer destino.

**[09:13]** Eu posso editar isso aqui também, eu posso vir aqui e deletar, salvo aqui, ele vai fazer aqui a alteração, e se eu vir aqui agora e executar o sudo apt update, ele já não vai ter a conectividade. Eu consigo conectar SSH na minha máquina, na máquina lá, porque o inbound está liberado, e como o inbound está liberado, a entrada está liberada, a resposta, a chamada devolutiva também é liberada. Se eu colocar aqui inbound, inbound rule, como entrada é liberado, ele já entende que a saída também é liberada.

**[10:00]** Isso a gente chama, é um conceito que a gente chama de stateful. O meu firewall aqui é stateful, ele guarda a regra de saída vinculada a uma entrada e também de entrada no caso de uma saída, certo? Por ele ser stateful, quando eu coloco dessa forma. Então, aqui está liberado o meu acesso a SSH, mas eu não consigo acessar HTTP. E aí, para isso, eu teria que colocar, aqui adicionando a regra, cadê, cadê, cadê, cadê, TCP, e colocar aqui a porta 80, e aí para qualquer destino, salvo aqui a regra, beleza.

**[10:49]** Agora, se eu executar de novo, ele funciona. Olha lá, aí funciona, certo? Bom, no nosso caso aqui, eu vou colocar, eu vou editar aqui o outbound e vou colocar aqui como todas as chamadas TCP liberadas, todas as TCPs para anywhere, ok? E aí, a gente consegue trabalhar com outbound tranquilamente. Mas, é importante você ter o conhecimento do security group também para ter segurança na sua infraestrutura de nuvem, certo? Pô, show de bola. Então, você entendeu os principais elementos da AWS, o EC2, descobriu também a VPC, a parte de security group que são importantes para você criar aí a sua solução da AWS, colocar o deploy da sua aplicação.

**[11:42]** Tem muito mais coisa para se ver na AWS. Você tem aí o SS, que é Serviço de Execução de Containers, um serviço gerenciado. Tem ali a parte de armazenamento, de storage, tem muito mais de rede para se ver, mas o foco aqui desse módulo é fazer o deploy da aplicação no ambiente de cloud. E isso, você já tem aqui os elementos básicos para a gente continuar a criar o cluster Kubernetes e fazer esse deploy, certo? Então, agora, a gente vai entender como criar o nosso cluster Kubernetes utilizando o EKS na AWS para dar o nosso próximo passo para fazer o deploy da aplicação utilizando o pipeline CSD, terraform e a parada toda, certo?

**[12:33]** Então, vamos lá entender mais sobre o EKS.

---

← [NAT gateway](../m03-aws/f314-m03-a19-nat-gateway.md) · [Destruindo tudo](../m03-aws/f314-m03-a21-destruindo-tudo.md) →
