---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Ansible"
modulo: "Iniciando com ansible"
aula: 4
titulo: "Configurando Ubuntu com Ansible e Docker"
duracao: "05:20"
status: transcrita
conteudo_id: 7332
video_id: "a59dd9ea-ec9d-41d5-a65d-d6bc706c19b8"
temas: []
---

# Configurando Ubuntu com Ansible e Docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Ansible](../f312-ansible.md) › [Iniciando com ansible](f312-m01-iniciando-com-ansible.md)

← [Rodando primeiro ping](../m01-iniciando-com-ansible/f312-m01-a03-rodando-primeiro-ping.md) · [Configurando nodes e configurando chaves](../m01-iniciando-com-ansible/f312-m01-a05-configurando-nodes-e-configurando-chaves.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior eu falei pra você que a gente ia montar uma máquina pra essa máquina poder rodar como um controller, um controlador, pra fazer as chamadas pro Ansible fazer as chamadas todas pra fazer os nossos processos de otimização, de configuração. O grande ponto é que eu não quero que você gaste, nesse momento, o seu free tier ali da Amazon, do Google, da Azure, da Digital Ocean. Então o que a gente vai fazer? A gente vai trabalhar com o Docker. É isso mesmo, cada máquina nossa vai ser um container e a gente vai fazer o Ansible trabalhar aí nesses pontos com a gente. Show de bola? Então vamos nessa, porque a gente tem bastante coisa aqui pra configurar pra deixar as nossas máquinas zeradinhas. Vamos lá então, meu povo.

**[00:51]** Seguinte, estou aqui no meu Visual Studio Code, eu vou criar um arquivo chamado de Dockerfile, porque a gente vai precisar fazer algumas configurações. E eu já tenho esse Dockerfile pronto, galera, que eu não quero que vocês percam tempo, mas eu vou explicar o que a gente tem nesse Dockerfile. Esse Dockerfile, eu tô pedindo pra ele dar um apt-get update e eu tô pedindo pra ele instalar o Vim, o SSH, que a gente vai precisar, o Ansible precisa logar o SSH, e o Ansible em si. Legal? Outra coisa que eu tô fazendo é mudando o root password pra fullcycle. E aqui eu tô fazendo a permissão, eu tô dando permissão pra ele de login. Então existe um arquivo chamado etc, ssh, sshd config, que tem uma chavinha aqui antes, um hashtag, um sustenido do PermitLogin. O que eu tô fazendo? Eu tô removendo esse sustenido pra ele permitir eu fazer login remoto como root.

**[01:49]** Tô habilitando a porta 22 e tô ativando também a autenticação utilizando o public key e também utilizando o password authentication. Então é pra isso que eu criei esse nosso Dockerfile, pra isso que esse cara existe. Legal? Então vamos botar esses caras aqui pra rolar, galera. Seguinte, eu vou criar um arquivo aqui chamado de docker-compose.yml. Olha que maravilha. E nesse docker-compose.yml eu vou colocar aqui version 3, vou colocar aqui services e no primeiro services o nosso nome do nosso serviço, no final das contas, adivinha qual que vai ser? Eu vou chamar ele de control, pra gente saber que esse cara aqui é o responsável pra gente trabalhar. E aqui eu vou colocar build 2.0, pra ele utilizar o nosso Dockerfile, eu vou colocar aqui container, underline, name, eu vou chamar de control, vou falar também pra ele usar um command, que vai ser o seguinte, tail-fdev-null, show de bola, vou pedir pro hostname se chamar control também, vou pedir pra ele compartilhar o meu volume, volumes, e aí eu vou pedir o seguinte, eu vou pedir pra ele pegar o ponto e compartilhar pra mim, barra root, barra ansible. Então basicamente é isso que a gente vai fazer, galera. Nós vamos botar tudo isso aqui pra rodar,

**[03:31]** vamos ver se esse cara vai funcionar. Então vou dar um docker-compose, app-d, e vamos ver se esse cara sobe, e tem algum erro aqui. Services, ah, tô viajando, né? Dez anos com o docker, pô, e ainda fica cometendo esses erros? Então vamos lá, docker-compose, app-d, deixa ele criar aqui o nosso camarada. Vamos lá. Show de bola. Criou aqui, e agora eu vou dar um docker exec-it, control-bash, e agora aqui eu tenho o meu cara todo bonitão.

**[04:16]** Então se eu digitar ansible-version, ele vai trazer o ansible aqui pra mim, show de bola, e agora o que eu vou querer, no final das contas, vai ser o seguinte, tudo que eu rodar aqui utilizando o ansible é pra funcionar. Então se eu chegar aqui, barra-root, barra-ansible, a gente tem aquele hosts, aquele local-host que a gente colocou, então se eu dar um ansible-i, hosts-all, menos mping, ele tem que pingar ele mesmo aqui pra gente. Legal? Então tá funcionando o ansible na nossa máquina, nesse momento, ou seja, na máquina que a gente vai rodar como control. No nosso próximo vídeo, o que que a gente vai ter que fazer? Nós vamos criar uma segunda máquina, que vai ser um node, a gente vai chamar de node1, por exemplo, e aí a gente tem que fazer essa máquina poder logar na outra via SSH, para que tudo funcione bonitinho.

**[05:16]** Então vamos nessa, vamos lá configurar a nossa próxima máquina.

---

← [Rodando primeiro ping](../m01-iniciando-com-ansible/f312-m01-a03-rodando-primeiro-ping.md) · [Configurando nodes e configurando chaves](../m01-iniciando-com-ansible/f312-m01-a05-configurando-nodes-e-configurando-chaves.md) →
