---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Module"
aula: 5
titulo: "Módulo Service"
duracao: "03:21"
status: transcrita
conteudo_id: 320
video_id: "acd4942f-a2cc-4435-87b9-db16211507b3"
temas: []
---

# Módulo Service

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Module](dp13-m05-ansible-module.md)

← [Módulo Apt](../m05-ansible-module/dp13-m05-a04-modulo-apt.md) · [Chave SSH com senha](../m06-ssh-seguro/dp13-m06-a01-chave-ssh-com-senha.md) →

## Transcrição

**[00:00]** Para finalizar aqui os módulos que eu vou te mostrar agora, porque você já viu que tem ali uma porrada para você ver, eu vou te mostrar o módulo Service. O módulo Service, ele estarta, restarta serviços que eu tenho rodando ali na máquina. Service Module. Então, com ele, eu consigo paralisar serviços, consigo restartar serviços, consigo estartar serviços, garantir que ele está ali realmente em execução. Então, por exemplo, você está mexendo na configuração do Jenkins, instalando Jenkins, utilizando o Ansible. Aí você está fazendo alguma configuração ali que precisa restartar o Jenkins. Você vai utilizar o módulo service justamente para fazer esse processo. E aí agora eu vou fazer o seguinte, eu vou vir aqui e vou parar o nginx. Ansible all-i host, vou botar aqui ó, menos m service-a", e aí eu vou definir aqui o parâmetro name, que é o nome do serviço, e também o state, que é o estado, deixa eu botar aqui name, opa, name engine x, faz certo que dá certo, e o state onde eu defino aqui o estado.

**[01:26]** Cadê o state? Está aqui, reloaded para restartar, restarted para ele executar um reload, o restartar para ele restartar o serviço, para ele estartar e para ele estopar. Se eu ver aqui, stop, opa, executo, ele parar o serviço do Nginx, vou parar aqui tudo, vamos ver o que vai acontecer lá com os servidores, foi aqui, dá um clear e agora vamos dar uma olhada lá nos servidores ver o que aconteceu, executa, já tá ali tentando acessar, aqui está conseguindo porque eu parei os serviços do Nginx se eu acessar remotamente a minha máquina e executar aqui o comando Se sem ctr status, cadê o meu estado?

**[02:27]** Aqui, cadê, cadê, cadê? Inativo. Certo? Mas eu posso vir aqui agora, executar agora o state. Agora pegando aqui o started, ele vai verificar, ele vai garantir que seja inicializado e aí ele vai executar ali em todas as máquinas com uma linha de comando uma linha de comando, eu parei o Nginx de 4 servidores e agora eu estou startando novamente utilizando um comando com o Ansible Edge Rock, certo? vamos ver agora o que aconteceu. Voltou a funcionar. Estou vindo em terminal, SSH, beleza, status, ativo, rodando.

---

← [Módulo Apt](../m05-ansible-module/dp13-m05-a04-modulo-apt.md) · [Chave SSH com senha](../m06-ssh-seguro/dp13-m06-a01-chave-ssh-com-senha.md) →
