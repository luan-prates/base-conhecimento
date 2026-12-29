---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Facts"
aula: 1
titulo: "Introdução"
duracao: "01:12"
status: transcrita
conteudo_id: 337
video_id: "0d678bb8-7464-4c74-a754-affb68a14588"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Facts](dp13-m11-ansible-facts.md)

← [Usando register em outros módulos](../m10-registers/dp13-m10-a04-usando-register-em-outros-modulos.md) · [Consultando facts com Ansible ad hoc](../m11-ansible-facts/dp13-m11-a02-consultando-facts-com-ansible-ad-hoc.md) →

## Transcrição

**[00:00]** Até agora você viu como trabalhar com variáveis declaradas por você, utilizando o playbook, arquivo separado e linha de comando. Viu também como trabalhar com o register, que é o resultado da execução de um módulo, de uma tarefa, e inserido numa variável para que você utilize em várias outras tarefas, em vários módulos, na execução do seu playbook. Mas agora eu quero te mostrar como trabalhar com Facts. Facts são variáveis coletadas pelo Ansible em cada máquina que está sendo gerenciada pelo playbook. Então, toda vez que você executa um playbook, lembra que aparece lá o Gathering Facts? Então, naquele momento, eu estou pegando as variáveis das máquinas que eu estou gerenciando e eu posso utilizar essas variáveis também para otimizar e melhorar a minha gestão de configuração utilizando os playbooks com o Ansible.

**[00:58]** Então agora eu quero te mostrar como visualizar essas variáveis e como você pode utilizar aqui de uma maneira simples e depois a gente vai ver em laboratórios mais complexos. Mas vamos entender como é que funciona esse lance do FACTS.

---

← [Usando register em outros módulos](../m10-registers/dp13-m10-a04-usando-register-em-outros-modulos.md) · [Consultando facts com Ansible ad hoc](../m11-ansible-facts/dp13-m11-a02-consultando-facts-com-ansible-ad-hoc.md) →
