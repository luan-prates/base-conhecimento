---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Registers"
aula: 1
titulo: "Introdução"
duracao: "01:32"
status: transcrita
conteudo_id: 333
video_id: "168218ac-1ddd-4489-98b0-60045a635168"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Registers](dp13-m10-registers.md)

← [Variáveis no inventário](../m09-variaveis-no-playbook/dp13-m09-a06-variaveis-no-inventario.md) · [Register Hands On](../m10-registers/dp13-m10-a02-register-hands-on.md) →

## Transcrição

**[00:00]** Agora que você já começou a entender como trabalhar com variáveis para ter reaproveitamento de código, tem um ponto muito importante também. Essas variáveis que eu utilizei até agora, eu defini previamente. Eu peguei ali um valor que eu quero especificar na execução do meu playbook e, cara, ele vai lá e aplica essas variáveis e executa o gerenciamento da configuração do meu ambiente. Mas pode acontecer também, como acontece no mundo de programação, eu trabalhar com variáveis que são criadas, com valores que são criados na execução do meu código, na execução do meu código, na execução do meu playbook. Então eu posso querer, por exemplo, pegar uma variável resultado que vai ser a execução de uma tarefa, a execução de um módulo que eu tô fazendo no playbook e utilizar essa variável para setar algum valor, para fazer uma estrutura de decisão, para fazer uma estrutura de repetição, tudo isso é possível de fazer no Ansible e você vai ver como fazer isso.

**[01:10]** Mas o primeiro passo para fazer isso é utilizar ali as variáveis que eu coleto no momento de execução no playbook, sem especificar anteriormente, previamente na execução. E para isso, você vai utilizar um recurso chamado Register Nuanceable. E a gente vai ver como fazer isso agora.

---

← [Variáveis no inventário](../m09-variaveis-no-playbook/dp13-m09-a06-variaveis-no-inventario.md) · [Register Hands On](../m10-registers/dp13-m10-a02-register-hands-on.md) →
