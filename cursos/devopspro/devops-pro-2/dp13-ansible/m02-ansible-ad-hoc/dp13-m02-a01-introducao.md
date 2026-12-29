---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Ad-hoc"
aula: 1
titulo: "Introdução"
duracao: "02:23"
status: transcrita
conteudo_id: 311
video_id: "3364fd6a-b14c-499a-97b1-11ec96911e04"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Ad-hoc](dp13-m02-ansible-ad-hoc.md)

← [Estrutura do Ansible](../m01-introducao/dp13-m01-a03-estrutura-do-ansible.md) · [Executando comandos](../m02-ansible-ad-hoc/dp13-m02-a02-executando-comandos.md) →

## Transcrição

**[00:00]** Bom, vamos lá. Então, agora que você já sabe o que é o Ansible, você já entende para que ele serve, vamos dar os nossos primeiros passos aqui utilizando o Ansible. Eu vou mostrar para você aqui a forma mais simples de utilizar o Ansible, que é o Ansible AdHoc. Mas o que é esse Ansible AdHoc? Como eu disse, é a forma mais simples de executar uma tarefa no Ansible. Você pode executar uma tarefa em vários hosts simultaneamente gerenciados, mas ele vai executar só uma instrução. Digamos que você quer instalar o Nginx, ele vai lá e vai executar o comando o adhoc, você vai instalar o Nginx. Ah, eu depois de executar o Nginx, eu preciso pegar o arquivo HTML e subir para o servidor.

**[00:46]** Você vai ter que executar um outro comando utilizando o Ansible Edge Rock. Cada instrução, cada ação, cada tarefa, você vai ter que executar um comando diferente. Aí, putz, pô Fabrício, para que eu vou utilizar isso? Para que eu tenho que aprender esse Ansible Edge Rock? utilizar isso, para que eu tenho que aprender esse Ansible Edge Rock? O Ansible Edge Rock é legal quando você quer executar uma instrução pontual, como por exemplo, reiniciar a máquina, você quer desligar o servidor por conta do feriado, você quer, sei lá, fazer um ping ali na máquina para você ver se a máquina está no ar. Tudo isso você pode fazer com o Ansible Edge Rock, não tem que ficar ali criando o arquivo, definindo a tarefa, criando o play, o playbook, nada disso. Você vai lá, executa e está tudo certo. Então ele é legal para esse tipo de caso. E outros casos também é copiar um arquivo pontualmente, criar um usuário, definir uma permissão específica, coisas que você vai realmente executar com um comando só.

**[01:50]** A estrutura do Ansible AdHoc é a seguinte, você vai utilizar o comando Ansible, mas depois você vai ter o pattern, onde você vai passar o inventário, o arquivo de inventário, as máquinas que você vai executar, você vai passar o módulo passando a flag "-m", e você vai passar "-a", para definir alguns outros parâmetros. A gente vai ver isso na prática agora, porque agora a gente vai para o terminal e ver como executar essas instruções utilizando o Ansible EdgeHawk.

---

← [Estrutura do Ansible](../m01-introducao/dp13-m01-a03-estrutura-do-ansible.md) · [Executando comandos](../m02-ansible-ad-hoc/dp13-m02-a02-executando-comandos.md) →
