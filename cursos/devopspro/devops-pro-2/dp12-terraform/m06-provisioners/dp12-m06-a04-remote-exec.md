---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Provisioners"
aula: 4
titulo: "Remote-Exec"
duracao: "10:47"
status: transcrita
conteudo_id: 264
video_id: "28491428-f007-4144-9739-bdc8dd54de71"
temas: []
---

# Remote-Exec

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Provisioners](dp12-m06-provisioners.md)

← [Local-Exec](../m06-provisioners/dp12-m06-a03-local-exec.md) · [File](../m06-provisioners/dp12-m06-a05-file.md) →

## Transcrição

**[00:00]** Agora, eu quero te mostrar o Remote Exec. Com o Remote Exec, você vai fazer a execução remota. Você vai fazer uma conexão SSH na máquina e fazer a execução da instrução. Mas para utilizar o Remote Exec, eu também preciso definir a connection, o Provisioner Connection, que é justamente os dados de conexão para poder fazer o acesso a SSH e executar a instrução. Então, vou abrir o VS Code de novo, vou tirar aqui esse aula 1, aula 2, porque não vou utilizar esses dois caras, vou tirar aqui o local exec e vou agora definir primeiro a connection.

**[00:45]** Na connection, eu tenho que definir o tipo de conexão. No caso aqui, eu estou utilizando o ambiente Linux. Então, eu vou utilizar SSH. Você pode utilizar o WinRN, caso você esteja criando uma máquina Windows. Mas aqui é Linux, nós vamos trabalhar com SSH. Vou definir aqui também o user, que no caso vai ser o root mesmo. Vou utilizar aqui o usuário root. Vou botar aqui entre aspas. E aqui eu também preciso definir a chave privada que vai ser utilizada para fazer essa conexão. Aqui no caso, eu tenho na DigitalOcean definido a chave que está no meu diretório.

**[01:35]** Deixa eu colocar aqui. Ponto não, né? Diretório home barra ponto SSsh barra terraform. A chave que eu já tenho lá definida na DigitalOcean. Deixa eu até dar um confere aqui, dar um enquete aqui. Barra ponto ssh terraform. Está aqui, beleza. Então, eu já vou definir aqui a minha private key e aqui eu vou colocar qual vai ser o host. O host é o endereço IP da máquina que eu vou acessar. No caso vai ser digitalocean.droplet.vm-aula.ipv4-address Vou pegar aqui o endereço IP da minha própria máquina.

**[02:36]** Defini aqui a connection. Agora, eu vou fazer o seguinte. Eu vou definir o provisioner. Provisioner. Keymode. Exec. Opa. fazer o seguinte eu vou definir o provisioner remote exec agora eu vou definir aqui posso colocar aqui o inline e definir o meu comando deixou beleza coloquei aqui em lista E aqui eu vou executar uma série de instruções. Eu vou fazer a instalação aqui do Cão e também do Docker. Então, eu vou ver aqui, apt install update, install update, porque eu tenho apt update para atualizar a lista de repositórios. Vou executar aqui um apt install crawl, certo? Opa, colocar aqui vírgula ou executar também aqui um apt install, colocar aqui também o Nginx, fazer aqui várias instalações e em seguida aqui eu vou executar aqui o script de instalação do docker.

**[04:07]** https://get.docker.com.pypsh Vou fazer aqui a instalação. E aí, beleza. Então, eu vou utilizar aqui essa conexão SSH utilizando o meu private key, utilizando o host do meu droplet e executar aqui esse comando. É importante também o seguinte, eu não tenho aqui vinculado a chave pública desse cara para poder executar a instrução. Então aqui eu tenho que mudar também, Eu tenho que colocar o ssh keys. E aqui, vou botar ssh, beleza? O name vai ser aula-terraform, que é aqui minha aula terraform. Deixa eu até conferir aqui na DigitalOcean, deixa eu abrir aqui uma janela para a gente dar um confere.

**[05:35]** Dá um confere aqui. DigitalOcean vou autenticar. Cadê? Ok. DigitalOcean, vou autenticar. Cadê? Ok. Vim aqui em settings, security. Está aqui, aula Terraform. Está certo. Está certo, aula Terraform. Isso aqui a gente já fez, só dando uma revisada. Eu vou colocar data.ssh.id Ok. Então aqui eu vinculei a chave, defini a conexão, provisioner, beleza. Vou agora terraform smp para dar uma formatada, ficar bonitinho e aqui terraform apply. Deixa eu ver o que, opa, veio alguma coisa errada aqui. DigitalOcean, ah, coloquei aqui duas vezes. Beleza. Vamos lá, faz certo que dá certo. Apply. Ele vai destruir as duas máquinas que tem lá, que eu utilizei no local exec e vai adicionar uma nova. Yes, yes. Vamos ver agora o que vai acontecer.

**[07:02]** Vamos ver agora o que vai acontecer. Deu um erro aqui. O que aconteceu? Já sei o que é. Aqui, no caso, eu passei o arquivo. Na verdade, eu tenho que definir aqui o conteúdo do arquivo. Novamente, vou utilizar aqui uma função file que vai pegar o conteúdo aqui desse arquivo e vai definir aqui no private key. Calma, eu vou falar mais sobre função, sobre expressões lá na frente, mas basicamente ele faz isso. E aqui eu vou aplicar novamente. Vamos ver. Um ponto muito importante aqui que eu cancelei a execução que não vai funcionar é o seguinte faltou aqui o yes no final não vai interagir então tem que botar aqui o yes para poder fazer a criação Vai ter um destroy. Um yes aqui.

**[08:06]** E executar esse cara de novo. Que agora vai funcionar. Vou executar aqui agora o apply. Beleza. Agora com yes ele vai funcionar. Aqui, ó. Terminou agora sim. Fazendo certo. Dá certo, né? Só colocar lá o yes. Porque senão ele vai executar ali a instalação e vai esperar ali uma interação minha. E não tem interação, né? Porque eu estou executando remoto e ele não vai conseguir executar. E aqui, deixa eu subir aqui para ficar legal de ver. Aqui, ele começa a execução aqui. Olha lá, faz todo o processo de instalação dos pacotes, atualização do repositório, porque ele instala o Cull, o Nginx e o Docker.

**[08:55]** Aqui, começou aqui. A aula criou, executou aqui. Na verdade, ele conectou, fez a execução, mas para cá, para baixo. Começou aqui, na verdade ele conectou, fez a execução, mas para cá para baixo, começou aqui, aqui é a parte de conexão e aqui ele realmente trabalhando, aí faz toda aquela execução de instalação, de atualização, fazendo tudo isso e no final nós temos, deixa eu dar um clear aqui, pegar aqui o IP na DigitalOcean, porque eu não utilizei o output,gar aqui, beleza, copy, vou fazer aqui o acesso, ssh root, está lá, docker instalado. O curl está instalado também, que ele utiliza para fazer a instalação.

**[10:12]** E se eu vir aqui em systemctl status nginx, está lá, nginx rodando. Então, ele fez a instalação. O importante é que aqui deu bom, funcionou, mas como o Terraform não tem controle dessa execução, pode ser que falhe a execução e a sua máquina não tenha a instalação. Por isso que é recomendado utilizar os recursos de cada Cloud Provider ou utilizar o Ansible.

---

← [Local-Exec](../m06-provisioners/dp12-m06-a03-local-exec.md) · [File](../m06-provisioners/dp12-m06-a05-file.md) →
