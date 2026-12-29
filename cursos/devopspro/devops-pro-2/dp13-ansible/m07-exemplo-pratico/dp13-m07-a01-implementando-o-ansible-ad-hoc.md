---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Exemplo Prático"
aula: 1
titulo: "Implementando o Ansible Ad Hoc"
duracao: "05:14"
status: transcrita
conteudo_id: 322
video_id: "7e0c69bc-72f1-4864-aeaf-a9d31521e787"
temas: []
---

# Implementando o Ansible Ad Hoc

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Exemplo Prático](dp13-m07-exemplo-pratico.md)

← [Chave SSH com senha](../m06-ssh-seguro/dp13-m06-a01-chave-ssh-com-senha.md) · [Introdução](../m08-ansible-playbook/dp13-m08-a01-introducao.md) →

## Transcrição

**[00:00]** Agora que você já entendeu um pouquinho do Ansible, já começou a trabalhar com o Ansible Edge Rock, vamos fazer um exemplo prático, bem simples, para colocar em prática o que vimos até aqui. Eu tenho aqui quatro servidores vazios, que eu resetei aqui e coloquei o acesso agora com chave privada. Eu resetei aqui e coloquei o acesso agora com chave privada. Eu vou fazer o seguinte. Eu vou colocar agora um arquivo aqui. HTML. Index.html. Certo? E agora eu quero instalar o Nginx nas minhas máquinas. Mas não só instalar o Nginx. Eu quero colocar essa página aqui para rodar lá no NGINX então vou ter que executar mais de uma instrução vamos ver como é que vai ficar isso aqui eu volto para o terminal certo e eu vou primeiro executar o comando na de instalação do Nginx, que é o ansible, no caso todas as máquinas, "-i hosts", certo? Passando aqui o modo apt, onde eu vou passar o parâmetro "-a", aqui para passar os parâmetros, que vai ser o name, onde vai ser o Nginx, e eu vou colocar também o update cache.

**[01:32]** No caso aqui vai ser yes. Vai instalar o Nginx nas máquinas. Show, instalou ali o Nginx. Vamos conferir. Eu vou vir aqui e vou dar uma conferida vou pegar aqui todos os servidores e nginx aqui nginx aqui nginx também beleza, nginx, estou de bola. Agora vamos fazer o seguinte, eu tenho que mudar o arquivo HTML que está lá no servidor. Eu vou fazer o seguinte, eu vou pegar aqui o servidor e vou acessar, ssh, menos i, passando aqui o diretório da minha chave. No caso agora estou utilizando o padrão então não preciso. Posso botar aqui root, o ip, certo. Show de bola. Agora onde é que está o arquivo html que ele está executando? Esse arquivo aqui. Esse arquivo está nesse diretório aqui.

**[02:51]** cd barra var www html. Tem o index and next deb. Se eu pegar aqui. Olha lá. É o arquivo que ele está executando. Então o que eu vou fazer aqui? Eu vou sair do servidor e agora eu vou executar o ansible all-v host, passando aqui o parâmetro do módulo, o copy, e passando aqui os argumentos, os parâmetros do módulo, que vai o src no caso o index.html deixa eu até pegar o nome daqui do arquivo todo index.html e aí o destino eu vou passar o barra var barra www barra html barra index ponto nginx traço debian ponto html bota aqui executo vamos ver o que vai acontecer, ele vai fazer a cópia do arquivo, copiou, se eu atualizar aqui, olha lá, atualizou o arquivo em todos os servidores, certo? Então, executei esses dois comandos, apliquei ali a configuração que eu queria, que é instalar o Nginx e copiar o arquivo HTML novo para hospedar lá nos servidores, certo? Só que dessa forma, cara, eu tive que

**[04:36]** executar ali diversos comandos, não é o melhor, eu tive que executar dois comandos. Por quê? Porque eu estou utilizando o Ansible Edge Rock. Ele não é feito para executar várias instruções. Ele é feito para executar uma única instrução num momento pontual, onde eu não preciso reproduzir esse cara o tempo todo. Para esse cenário que a gente está começando a fazer aqui, de fazer instalação, copiar arquivo, poder reproduzir depois, a gente tem que utilizar o playbook, que é o cara que a gente vai ver agora em seguida.

---

← [Chave SSH com senha](../m06-ssh-seguro/dp13-m06-a01-chave-ssh-com-senha.md) · [Introdução](../m08-ansible-playbook/dp13-m08-a01-introducao.md) →
