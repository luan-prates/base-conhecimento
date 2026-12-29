---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "EC2"
aula: 4
titulo: "Criando uma máquina Ubuntu"
duracao: "03:37"
status: transcrita
conteudo_id: 354
video_id: "2446baa6-922a-431e-a72b-d25038340c46"
temas: []
---

# Criando uma máquina Ubuntu

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [EC2](dp14-m05-ec2.md)

← [Criando uma máquina Amazon Linux](../m05-ec2/dp14-m05-a03-criando-uma-maquina-amazon-linux.md) · [Estados das Instâncias EC2](../m05-ec2/dp14-m05-a05-estados-das-instancias-ec2.md) →

## Transcrição

**[00:00]** Agora, vamos fazer o seguinte, vamos criar outra máquina. A gente vai criar a mesma máquina EC2, né? Voltei aqui. Vou criar uma máquina EC2 também, só que agora com o Ubuntu. Vem aqui, certo? Vou rodar novamente uma instância. Vou botar EC2-ubuntu, certo? Vou definir aqui a imagem Ubuntu. Certo? Vou definir aqui arquitetura como 64 bits. O tipo de instância como T2 micro. Vou botar aqui o que pera aula também. Mesma coisa. Vou deixar aqui configuração padrão de rede. Certo? Dou aqui um allow também, para ter acesso também.

**[00:48]** Roda aqui o launch instance. Esse cara vai rodar da mesma forma. E aí a gente tem que aguardar lá a inicialização da máquina. Pending. Beleza. Vou rodar aqui. Agora sim, ó. Ele passou aqui também ó o Ubuntu e eu vou fazer aqui o acesso da mesma forma eu vou pegar aqui o Instance ID e aqui você vê que ele mostra várias informações instância ID, o IP público, o public IPv4 address, o private, o endereço privado dele na rede. Eu tenho aqui o DNS público, eu também posso utilizar aqui o DNS.

**[01:37]** Eu posso utilizar aqui, no caso aqui também mostra o host type, qual é o tipo de instância, aqui no caso o ID da VPC, a gente vai ver mais sobre essas informações mais na frente, parte de segurança, networking, storage, a gente vai ver isso mais para frente, quando a gente avançar mais na formação. E aí, agora eu posso fazer o seguinte. Eu posso ver aqui, no caso, eu vou sair da minha máquina. E posso ver aqui em Connect. E pegar aqui o comando SSH para conectar também. Vem aqui, executo, mesma coisa.

**[02:24]** E aqui eu tenho agora a máquina EC2 só que agora com o Ubuntu e aí eu posso fazer a mesma coisa posso vir aqui sudo, no caso aqui eu vou utilizar o apt, vou utilizar o apt update, vou utilizar depois, vou botar aqui já junto no mesmo comando, o sudo apt install enginex vou botar aqui o yes, para ele já fazer a instalação para mim nota o seguinte, aqui no caso o usuário é diferente, o usuário é o Ubuntu, não é o usuário lá, s2 Ubuntu, não é o usuário lá SE2-user como é na distribuição Linux da Amazon.

**[03:11]** Eu tenho aqui também diferença no usuário. Pego aqui, já fez a instalação, se eu vir aqui na informação da instância, aqui na informação da instância, eu posso utilizar o DNS público também. Posso vir aqui, executo, vamos ver o que vai acontecer. Abriu o Nginx pra mim também. Certo? Show de bolas.

---

← [Criando uma máquina Amazon Linux](../m05-ec2/dp14-m05-a03-criando-uma-maquina-amazon-linux.md) · [Estados das Instâncias EC2](../m05-ec2/dp14-m05-a05-estados-das-instancias-ec2.md) →
