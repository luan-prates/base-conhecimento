---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "AWS"
aula: 18
titulo: "Bastion host"
duracao: "04:30"
status: transcrita
conteudo_id: 11789
video_id: "110a308f-f95b-41c6-b72e-437439ddb7c5"
temas: []
---

# Bastion host

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [AWS](f314-m03-aws.md)

← [Route table](../m03-aws/f314-m03-a17-route-table.md) · [NAT gateway](../m03-aws/f314-m03-a19-nat-gateway.md) →

## Transcrição

**[00:00]** Pô Fabrício, legal, mas como é que eu faço para acessar essa máquina que é a EC2 que está na subnet privada? Você vai ter que acessar a máquina que está na subnet pública e fazer a partir dela o acesso à máquina privada. Nós vamos utilizar aqui o conceito de jump server ou também chamado de bastion host. Dessa forma a gente consegue acessar a EC2 para fazer qualquer tipo de configuração. Primeiro eu vou ter que pegar essa chave, essa chave FC key pair e colocar na máquina EC2 que está lá pública. Nessa máquina que está aqui, essa máquina aqui, senão não consigo acessar.

**[00:49]** Então para isso eu vou utilizar o SCOP, onde eu faço uma cópia segura para a máquina virtual. Essa máquina, ou melhor, esse arquivo vai ser o FC key pair que vai para o Ubuntu, o usuário Ubuntu, o IP. E aí eu vou copiar esse cara para o barra home, barra ubuntu, barra .ssh, barra... Deixa eu colocar aqui o mesmo nome para não fazer besteira. Esse carinha aqui. Faço aqui a cópia, faço o SCOP, beleza, fiz a cópia, dou um clear.

**[01:37]** E agora se eu acessar esse carinha, essa máquina que está exposta publicamente, se eu acessar esse cara, está lá, consegui acessar. Se eu der um ls, eu estou na minha pasta home, eu tenho que entrar no .ssh, se eu der um ls, está lá a minha chave. E agora eu posso acessar a minha máquina privada, a minha EC2 privada. Mas é importante o seguinte, lembrando, vamos recapitular aqui, eu tenho o IP público e eu tenho o IP privado. Aqui para poder acessar a minha máquina privada, eu vou utilizar o IP privado. Então eu vou pegar aqui e vou utilizar o comando ssh-i sc, vou botar aqui o usuário Ubuntu, vamos executar.

**[02:32]** Olha lá, eu consigo acessar esse cara. E aí eu posso fazer todas as operações. Inclusive eu posso executar aqui o app update, para executar aqui o update. E olha só, ele vai dar erro aqui, ele está dando erro. Por quê? Ele não está conseguindo conectar aqui. Por quê? O que acontece? Aqui eu tenho a minha subnet pública com acesso à internet, lindo, belo, maravilhoso, mas eu tenho um problema. A minha subnet privada, ela está sem acesso à internet total. Eu não consigo expor ela à internet e eu também não consigo acessar a internet.

**[03:17]** Mas, muitas vezes, você vai precisar da internet nas máquinas para fazer o processo de manutenção. Se você quiser instalar um pacote, quiser fazer uma instalação ou acessar uma atualização, você não consegue. Então, eu preciso fazer com que esse cara, ele tenha acesso à internet, mas um acesso diferenciado. Que ele tenha um acesso, acabei mudando a cor aqui da subnet, mas que ele tenha um acesso somente de saída. Onde apenas ele consegue acessar a internet. Um processo de outbound, onde ele sai para a internet e não a internet acessa ele. Um processo de inbound, de entrada para a minha máquina virtual.

**[04:08]** Então, o Internet Gateway não vai atender a minha necessidade aqui. Porque ele vai criar entrada e saída, inbound e outbound. Eu preciso de um cara que faça só o processo de outbound. Então, agora a gente vai conhecer o elemento que vai fazer isso, que é o NAT Gateway.

---

← [Route table](../m03-aws/f314-m03-a17-route-table.md) · [NAT gateway](../m03-aws/f314-m03-a19-nat-gateway.md) →
