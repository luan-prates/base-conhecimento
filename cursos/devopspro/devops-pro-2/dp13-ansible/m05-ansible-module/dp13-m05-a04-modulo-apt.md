---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Module"
aula: 4
titulo: "Módulo Apt"
duracao: "05:34"
status: transcrita
conteudo_id: 319
video_id: "cf928281-15fb-4313-8e51-d3430ec08b50"
temas: []
---

# Módulo Apt

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Module](dp13-m05-ansible-module.md)

← [Módulo Copy](../m05-ansible-module/dp13-m05-a03-modulo-copy.md) · [Módulo Service](../m05-ansible-module/dp13-m05-a05-modulo-service.md) →

## Transcrição

**[00:00]** Eu quero te mostrar um outro também, que esse você vai utilizar bastante. O copy também, a gente vai utilizar bastante. Mas eu quero te mostrar aqui o apt. O apt-module é para fazer instalação de pacotes em distribuições baseadas em Debian. Como se você estivesse executando o apt-install, apt-update e por aí vai. Eu tenho diversos parâmetros aqui, mas agora o que a gente vai fazer aqui para teste eu vou utilizar aqui os parâmetros nem me tá que é o nome do pacote eu vou utilizar e aí eu poderia colocar aqui o nome é o pacote e a versão quando eu não coloco a versão. Eu estou definindo que eu vou utilizar o latest. E também vou utilizar aqui o update cache.

**[00:50]** O update cache, ele verifica como é que está a lista de repositórios e executa aqui o apt-get update. Eu escolho se eu quero executar um apt-get update antes de executar a instalação. Então, agora, o que eu vou fazer? Deixa eu voltar novamente lá naquela máquina. E eu vou executar aqui o comando systemctl status nginx. Dá para ver aqui, não tem o endnex rodando na máquina. Por enquanto. Vamos executar agora o comando. Vou executar aqui o ansible all-i hosts passar aqui o módulo apt que eu vou utilizar menos a para passar os parâmetros, e aí eu vou definir o parâmetro name, que vai ser o nginx, e eu vou também botar o update cache, que no caso vai ser igual a yes.

**[01:59]** Executo, agora ele vai instalar o nginx em todas as máquinas, no caso nas quatro máquinas que eu tenho aqui definido no meu arquivo host. Show de bola, olha aqui. Agora eu instalei, me mostra aqui no terminal, eu fiz a instalação do Nginx nas quatro máquinas. De novo, vou voltar aqui, acessar via SSH aquela máquina, aqui, onClear, systemctl, status, NGINX, tem o NGINX rodando. eu posso inclusive agora pegar aqui o IP da máquina qual a máquina mesmo que eu utilizei deixa eu deixar eu sair aqui e vai ver m1 aqui ó o opa não tem problema beleza eu sei que o servidor é meu mesmo a indynex e aqui o indynex as quatro máquinas estão com o indynex eu posso também fazer o seguinte deixa eu ver aqui ó eu tenho o curl instalado eu tenho curl instalado aqui nessa máquina eu posso agora fazer a desinstalação posso remover um pacote também fazendo o seguinte eu vou utilizar aqui o mesmo comando, INCBOW, utilizando o apt,

**[03:46]** mas agora diferente. Eu vou colocar aqui primeiro o nome do pacote, que vai ser o call, e aqui o parâmetro eu vou mudar. Eu vou, ao invés de utilizar o update cache, eu vou utilizar aqui o state. E vindo aqui na documentação, está até aqui o state e vindo aqui na documentação aqui ó, está até aqui ó, state, eu defino o estado daquele pacote no meu servidor e aí eu tenho aqui ó o present que é o default, o latest que é a última versão e eu tenho também aqui ó um deles que é o absent que é para que ele não fique disponível no servidor. Eu quero que remova esse cara. Eu quero que ele não esteja lá. Aí eu posso botar, ó, absent. E ele vai remover o curl para mim.

**[04:34]** Executo. Vamos lá. Deixei terminar. Olha lá. Foi. Aqui, ó. Se eu acessar remotamente a minha máquina, vamos ver aqui. Cria curl. Olha lá comando inexistente. Se eu voltar, EXIT, se eu voltar aqui e botar PRESENT, vou voltar aqui e botar o PRESENT, aí já muda. Ele vai lá e instala novamente o pacote para mim. Então, eu consigo fazer o gerenciamento de instalação de pacotes nas minhas máquinas utilizando o módulo apt. Novamente, está utilizando o Red Hat, você vai utilizar ali o módulo do Ion da mesma forma.

**[05:21]** Deixa ele terminar aqui. Beleza. Vou fazer aqui. Vou executar. Olha lá. mesma forma. Deixa ele terminar aqui. Beleza! Agora vem com o crow, instalado novamente.

---

← [Módulo Copy](../m05-ansible-module/dp13-m05-a03-modulo-copy.md) · [Módulo Service](../m05-ansible-module/dp13-m05-a05-modulo-service.md) →
