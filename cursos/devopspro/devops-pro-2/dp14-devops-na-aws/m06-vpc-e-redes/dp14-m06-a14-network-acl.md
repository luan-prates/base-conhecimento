---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "VPC e Redes"
aula: 14
titulo: "Network Acl"
duracao: "15:25"
status: transcrita
conteudo_id: 386
video_id: "30ea759a-8405-422b-aad8-9f7f75031724"
temas: []
---

# Network Acl

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [VPC e Redes](dp14-m06-vpc-e-redes.md)

← [Security Group](../m06-vpc-e-redes/dp14-m06-a13-security-group.md) · [Introdução](../m07-laboratorio-handson-01/dp14-m07-a01-introducao.md) →

## Transcrição

**[00:00]** Show de bola. Então, agora vamos entender como funciona o Network ACR. Então, vamos voltar aqui para a tela. Eu vou fazer o seguinte. Eu vou copiar esse gráfico aqui, esse desenho, mas eu vou descer aqui um pouquinho. A gente já viu aqui os elementos de rede da AWS. Nós temos aqui a VPC. Deixa eu botar aqui. Nós temos aqui a VPC, deixa eu botar aqui, nós temos aqui a VPC, certo? Nós temos aqui dentro, eu vou acabar não utilizando, mas tudo bem. Eu tenho aqui, ó, também as minhas subnets, certo? Tenho aqui as minhas subnets, certo? E nós temos também os nossos elementos de proteção.

**[00:47]** Vou botar aqui a EC2, EC2, e eu tenho aqui uma outra EC2. Você viu até agora o Security Group, que é um nível de proteção a nível de instância. Você pode pegar aqui e colocar o Security Group para fazer a segurança das suas instâncias, a nível de EC2, a nível de instância que vai estar rodando. Agora, a gente vai falar sobre o Network ACL, que é uma proteção baseada em rede. Então, o Network ACL, o Access Control List, ele vai entrar aqui, nessa camada, nesse nível de proteção.

**[01:50]** Então, se você quer bloquear requisições dentro da sua rede da AWS, você pode utilizar o Security Group a nível de instância e o Network ACL a nível de rede. a nível de instância e o network ACL a nível de rede. Normalmente, eu sugiro que você coloque o ACL com uma segurança mais abrangente, mais padronizada para a rede, e aí você refina no security group. E um ponto muito importante em relação ao network ACL é que a network ACL é stateless. Então, você precisa colocar também as regras de entrada e de saída. O retorno você precisa definir aqui também. Por exemplo, vamos lá. Eu tenho aqui as duas máquinas, né? Vamos ver como é que esse carinha vai funcionar.

**[02:38]** Eu tenho aqui, ó. Cadê? Ah, não. Aqui eu estou na EC2, eu vou vir aqui em VPC para poder criar a Network ACL. Então aqui, dentro da VPC, você tem Network ACL e você tem também o Security Group. Então você vai vir aqui em Network ACL e vamos criar aqui uma ACL. aqui é a aula network net acl e aqui eu vou especificar a vpc que eu vou colocar essa network acl então tem que sempre vincular uma vpc assim como eu faço com security group então especifiquei aqui vou criar a minha network SL, beleza?

**[03:28]** E agora eu venho aqui na minha network SL e eu vou fazer o seguinte. Eu vou associar uma subnet que está na minha VPC. Venho aqui, vou editar a associação, só tem uma, então vou colocar aqui, ok? Ele já criou. E aqui no caso, você percebe que eu não tenho nenhuma regra aqui ainda vinculada. Então, se eu tentar acessar aqui, você vê que eu já nem consigo mais acessar aqui a máquina. Se eu vir aqui, vou colocar aqui. E deixa eu ver aqui o meu history. Cadê? Aqui não não tá minha regra não tá aqui meu history botar aqui ó essa deixa eu entrar instância, cadê a minha instância aqui primeiro, a minha se2 colocar aqui se eu colocar dessa forma você vê que eu não estou conseguindo acessar mais mas por favor isso colocou lá né colocou lá o security group na máquina e tal puts deveria ter acesso no momento que eu coloquei a série, ele vai lá e não funciona.

**[05:06]** Então, eu tenho que mudar aqui na network a série e colocar aqui a minha regra de inbound. Aqui, eu tenho que botar a regra de inbound. Então, eu adiciono uma regra. Esse rule number, ele vai te falar, vai te dar aqui a ordem de execução, né? A ordem de verificação dessas permissões. A gente já vai ver isso daqui a pouquinho. Eu vou botar aqui 100. E aqui eu vou botar, ó, SSH. Vou botar aqui qualquer source e vou salvar esse carinha. Agora, vamos ver o que acontece. Boto aqui, executo, não funciona ainda. Por que isso aconteceu? Porque a NetworkSR, ela trabalha de forma stateless.

**[05:57]** Então, eu coloquei só a regra de entrada. Eu preciso especificar a regra de saída. Então, aqui eu vou colocar mais uma regra no Outbound Rules, certo? E aí, vou botar 100 aqui também. E aí, o que eu vou fazer? Vou botar SSH? Não. Lembra das portas efêmeras, né? A requisição vai chegar na porta 22 e aí vai utilizar a porta efêmera, uma das portas efêmeras, para me dar o retorno. Então, aqui na documentação, inclusive, da AWS, ele sugere, olha, por padrão, libera entre as portas 1024 e as 65.535. Lembra que eu falei que é importante, na network a sério, você colocar regras mais abrangentes?

**[06:44]** na network a sério, você colocar regras mais abrangentes, você pode ter dentro da sua network, máquina Linux, você pode ter Elastic Load Balancer, Windows Server e tal. Então, pega esse range aqui que vai funcionar. Pô, Fabrício, se você colocar esse range aqui, vai funcionar? Vai, provavelmente. Então, vamos lá, vem aqui. Vou colocar aqui, aqui no caso é o outbound. Vou colocar aqui um custom TCP, port range. Vou colocar dessa forma. Vou salvar. Como eu estou trabalhando com máquina Linux, esse carinha provavelmente vai dar bom. Vamos ver. Olha lá. Funcionou. Consegui conectar mas é uma boa prática você colocar regras mais abrangentes então como editar aqui certo novamente outbound edito aqui cadê pá a carinha e salvo vai funcionar de boa certo e aí eu consigo acessar aqui agora vamos fazer um teste aqui eu tô na minha máquina é lindo na minha na primeira máquina que eu utilizei aqui eu vou fazer o seguinte eu vou entrar aqui na minha outra máquina que tem o IP 18 eu vou fazer aqui vou dar um CLE vou sair dar um EXIT e aqui é o 18 outra máquina 54 ah os dois tem o mesmo final. Puts, tem 234 e o final, no caso,

**[08:26]** aqui é igual. Beleza. Então, aqui eu vou fazer o acesso via SSH, novamente. Vamos ver aqui, ó. Conexão nova. Agora vamos fazer um teste. Eu vou fazer aqui uma requisição de atualização do repositório. Vou executar aqui, sudo apt update e vamos ver o que vai rolar. Olha lá, ele vai buscar, mas ele não tem resposta. Por quê? No meu security group, eu tenho lá a saída, eu posso fazer a saída tranquilamente. Se eu vir aqui em Security, o outbound está na porta 80, mas o network, a série está barrando.

**[09:12]** Então, o que eu vou fazer? Eu tenho que colocar aqui uma regra de saída para HTTP, certo? HTTP. E aqui eu salvo tem que botar também o dns cadê botar aqui o dns opa 120 eu vou botar aqui o meu DNS. Cadê? TCP, beleza. Dessa forma. E aí, eu executo aqui de novo. Vamos ver. Novamente, não funciona. Por quê? Porque as portas efêmeras na entrada tá aqui bloqueado. Só tem aqui a 22 liberada.

**[10:02]** Então, aqui eu tenho que colocar também as portas efêmeras coloco aqui botar aqui a custom tcp colocar lá o meu range pegar aqui na colinha cadê cadê cadê tá aqui tá aqui colocar aqui certo eu boto aqui um traço né para botar é um range de porta e aí eu salvo agora se eu colocar aqui ó ele funciona então quando você tá trabalhando com network a segue você tem que colocar inbound e outbound entrada e saída se não ele não vai funcionar e um outro ponto muito importante é que aqui no network a série eu também posso colocar regras de negação você vê que aqui ó por padrão ele tem um deny all. Por que isso? Porque, lembra quando eu coloquei aqui o rule number? Ele coloca aqui a ordem de registros do permissionamento e quando tem aqui o asterisco, ele mostra o padrão que é o deny all. Então, o que vai acontecer aqui? É como se fosse uma lista de festa. Quando você está ali, vendo ali uma...

**[11:28]** Você vai em uma festa e tem lá o registro de todo mundo que pode entrar. Quem está ali na segurança vai verificar ali a lista e assim que tiver o seu nome, já vê que você pode entrar. Vai olhar lá por Fabrício Veronese beleza pode entrar aqui acontece a mesma coisa assim que entra uma requisição ele vai verificar nessa ordem aqui né se eu tenho a liberação ou a negação então é muito importante você colocar aqui o número baseado nessa ordem você pode colocar aqui é cara um gigante, eu não sei de cabeça aqui agora, eu vou, vai estar aparecendo aí na edição o número máximo que você pode colocar, não sei de cabeça aqui o número, mas é uma boa prática você colocar aqui a partir do número menor, no caso, por padrão, se coloca 100, e você colocar aqui de 10 em 10.

**[12:29]** Por quê? Vai que você lembra que tem ali uma liberação que tem que ser feita entre essas duas regras, você tem aí um range de, aqui no caso 20, mas você pode colocar de 10 em 10, você tem esse range aqui para você especificar sem ter que reordenar tudo por exemplo, vou colocar aqui que vou botar aqui a regra 90, onde a porta SSH cadê? cadê minha porta? SSH ela vai ter aqui, ó, um deny se eu salvar isso aqui o que vai acontecer? eu não vou conseguir mais acessar via SSH aqui o meu servidor, deixa eu até salvar aqui primeiro, para eu poder dar um comando de exit certo? aqui exit beleza agora eu vou fechar aqui a conexão cadê cadê cadê tá aqui eu vou dar um deny ah você vê que ele já reordenou olha lá quando eu botei 90 save e agora eu coloco aqui, ó.

**[13:47]** Ah lá, ei, bloqueia. Por quê? Por conta da ordem aqui. Pô, Fabrício, mas tem aqui um allow aqui embaixo. Não importa, o primeiro é o deny, o primeiro item da lista não tem permissão, certo? Então, é importante você se atentar a esses detalhes do Network SL. O Network SL, ele é, Não é mais difícil, vai. Ele é mais detalhado, porque ele é estétil, você tem que colocar sempre entrada e saída, e ele tem esse lance das regras, da ordem de execução das regras, e ele pode ser tanto de permissão quanto de negação. Se eu vir aqui, deu um remove, vou remover essa regra, salvo aqui, e aí, executo aqui novamente, ele vai funcionar de boa.

**[14:37]** Olha lá, funcionou de boa. Então, é importante você revisar esse conteúdo de rede da AWS, VPC, subnet, network ACL, route table, internet gateway. Coloca isso em prática para que você exercite o seu conhecimento em relação a esses conceitos de rede. Principalmente se você vem da área de desenvolvimento de software. Quem é de infraestrutura já está mais familiarizado com esse tipo de conteúdo, mas se você é de desenvolvimento exercita bastante, se você é de infra, exercita também para você entender como aplicar esses conceitos de rede na AWS e a gente vai pular para o próximo tópico.

---

← [Security Group](../m06-vpc-e-redes/dp14-m06-a13-security-group.md) · [Introdução](../m07-laboratorio-handson-01/dp14-m07-a01-introducao.md) →
