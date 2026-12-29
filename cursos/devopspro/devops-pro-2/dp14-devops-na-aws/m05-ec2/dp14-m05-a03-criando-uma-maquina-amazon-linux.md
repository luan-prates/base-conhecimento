---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "EC2"
aula: 3
titulo: "Criando uma máquina Amazon Linux"
duracao: "06:56"
status: transcrita
conteudo_id: 353
video_id: "052774a8-439f-44d9-9aa8-858b3f2d78df"
temas: []
---

# Criando uma máquina Amazon Linux

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [EC2](dp14-m05-ec2.md)

← [Criando uma máquina Windows](../m05-ec2/dp14-m05-a02-criando-uma-maquina-windows.md) · [Criando uma máquina Ubuntu](../m05-ec2/dp14-m05-a04-criando-uma-maquina-ubuntu.md) →

## Transcrição

**[00:00]** E agora, a gente vai para a criação da minha máquina com o Amazon Linux. Novamente, eu vou vir aqui em Launch Instance. Launch Instances. Vou botar aqui o nome. Eu vou botar EC2 Amazon Linux. Certo? Amazon Linux, certo? Vou escolher aqui a imagem, no caso, Amazon Linux. Vou colocar aqui, aqui no caso já está a imagem, né? O free tire também. Vou definir a arquitetura como 64 bits. Vou definir aqui o tipo da instância, T2 Micro Aqui no caso, eu já vou escolher o par de chave aula Que é justamente o que eu já tinha criado, eu vou aproveitar esse cara Network Settings, mesma coisa, eu vou marcar aqui tudo a mesma coisa E aqui no caso, eu vou adicionar esse volume, beleza?

**[01:04]** Eu vou botar aqui 8 GB você nota que o fato de estar trabalhando com Linux ele já bota aqui uma quantidade menor de storage né no Windows ele bota uma quantidade maior não lembro se são 20 ou 30 mas ele colocou um storage maior e essa aqui é a configuração inicial. Eu venho aqui, roda esse cara, ele vai fazer aqui novamente a criação da instância para mim. Vem aqui em instâncias, ele vai estar aqui, ó, impending, está aqui, ó. Vou vir aqui, ó, running, não, não, running está a máquina Windows. Vou fazer aqui um refresh, certo? Cadê aqui ó, Pending, Pending, vamos atualizar aqui, deixa eu atualizar aqui, já entrou aqui inicializando, status check você vai ver que é muito mais rápido, vou fazer aqui um refresh é muito mais rápido criar uma máquina Linux do que uma máquina Windows, agora foi, status checked aqui checked, passed, beleza, então o que aconteceu aqui, eu criei aqui a minha máquina SE2 Amazon Linux, utilizando o sistema operacional próprio da Amazon, a distribuição Linux própria da Amazon.

**[02:36]** É importante o seguinte, essa distribuição Linux da Amazon, ela utiliza o gerenciador de pacote I1, ela é muito semelhante, ela tem a família Red Hat como base. Diferente do Ubuntu, que tem a família Debian como base. Então, quando você for trabalhar com a máquina utilizando o Amazon Linux, você vai utilizar o gerenciador de pacote I1. Então, vamos fazer um teste aqui. Aqui eu vou fazer o seguinte. Eu posso conectar de duas formas. Eu posso conectar aqui diretamente, aqui utilizando o EC2 Instant Connect, onde eu coloco aqui para conectar, vou aqui no Connect, e ele vai conectar aqui diretamente no browser, posso colocar aqui dessa forma, tá?

**[03:28]** Ele vai estabelecer aqui a conexão, ó, e vai fazer a conexão pra mim, certo? Direto aqui no navegador. Ou eu posso utilizar o SSH client, onde ele me dá aqui, inclusive, o passo a passo. Primeiro, executar um chmod 400 no AllAPen, na minha chave pública, para ela ter ali a questão de segurança de acesso, e executar aqui o comando ssh. Vamos fazer o seguinte, vamos conectar aqui com linha de comando. Eu vou abrir aqui o meu explorer, certo? vou pegar aqui o meu EC2 e eu vou abrir o meu terminal certo? vou abrir aqui o terminal utilizando o WSL vou abrir aqui deixa ele abrir aqui eu vou entrar aqui na pasta SSH.

**[04:27]** Eu nem tenho aqui ainda. Eu coloquei recentemente esse cara. SSH. Certo. Beleza. Deixa eu abrir aqui só o Explorer. Já que eu estou utilizando o WSR. Eu vou colar a chave aqui. Então eu vou fazer aqui o passo a passo. Primeira coisa, eu vou remover esse ponto identifier. Certo? E eu vou aqui usar o chmod 400 aula certo? e eu vou pegar ali o comando que está aqui de exemplo e vou colocar aqui para poder acessar lembrando o seguinte quando eu crio a minha máquina a minha máquina EC2 com o Amazon Linux o usuário padrão é o EC2-user é importante ter isso aqui em mente vou executar aqui e olha lá, ele vai fazer a conexão aqui pra mim adicionou, beleza, tem acesso a minha máquina, então agora eu posso executar aqui um em um update, tem que executar como sudo, executar aqui, depois eu venho, sudo e um install, sei lá, o Nginx, vou executar aqui a instalação do Nginx e agora eu vejo aqui, vou executar aqui e colocar aqui, eu tenho o Nginx rodando.

**[06:37]** Por quê? Porque eu criei a máquina SC2, instalei o Nginx E como ela está pública A gente vai ver mais sobre Público, privado, mais pra frente Quando a gente falar sobre rede E está aqui rodando Numa boa, eu consigo Acessar aqui o Nginx

---

← [Criando uma máquina Windows](../m05-ec2/dp14-m05-a02-criando-uma-maquina-windows.md) · [Criando uma máquina Ubuntu](../m05-ec2/dp14-m05-a04-criando-uma-maquina-ubuntu.md) →
