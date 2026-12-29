---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Module"
aula: 1
titulo: "Introdução"
duracao: "03:09"
status: transcrita
conteudo_id: 316
video_id: "70bd1a58-f83a-4363-88d3-df2b148dcc1c"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Module](dp13-m05-ansible-module.md)

← [Criando o seu Inventário](../m04-ansible-inventory/dp13-m04-a02-criando-o-seu-inventario.md) · [Módulo Reboot](../m05-ansible-module/dp13-m05-a02-modulo-reboot.md) →

## Transcrição

**[00:00]** Bom, então agora a gente vai falar sobre módulos. O que são os módulos? Eu já dei uma palhinha antes, já adiantei, que o módulo é o bloco de código que é executado nas minhas máquinas remotas para executar uma ação. Eu vou utilizar o módulo no Ansible Edge Rock, como nós fizemos aqui já. Posso executar também num playbook, que a gente vai fazer depois. Mas o módulo executa um comando ou uma ação na minha máquina remota. E como é que eu sei quais os módulos que estão disponíveis para serem utilizados? Eu também já dei essa palhinha falando que o módulo é distribuído em collections no Ansible, onde eu tenho não só os módulos, mas eu tenho o playbook, tenho o role, tenho diversos elementos. E eu tenho o site, a lista de collections, onde eu consigo ver dentro das collections os módulos. Deixa eu compartilhar aqui a minha tela e mostrar aqui para você. Aqui em cima eu tenho diversas collections que fazem parte aqui do Ansible o importante é o seguinte você não vai ter todas essas collections direto na sua máquina nesse momento depois a gente vai ver como utilizar outras collections que estão aqui na documentação mas não estão disponíveis a gente vai utilizar o Ansible Galaxy para isso, mas calma, a gente vai ver isso mais na frente.

**[01:28]** Aqui a gente vai focar nesse Ansible built-in que ele já tem aí na sua máquina, quando você instala o Ansible. Mas vamos dar uma olhadinha aqui. Vamos ver aqui o que a gente tem aqui. Fora esse, eu tenho de Community para DigitalOcean, eu tenho da Amazon AWS, eu tenho de community para digitalocean eu tenho da amazon aws eu tenho aqui de windows tenho aqui de azure que também é da comunidade digitalocean tenho aqui mongodb tenho o de docker cadê o de docker docker está aqui então deixa eu abrir aqui por exemplo mongodb para a gente dar uma olhadinha e ver aqui as possibilidades. Eu posso criar index, eu posso utilizar o módulo de manutenção, eu posso criar aqui, replica set, deixa eu abrir aqui o de docker também, para a gente dar uma olhada.

**[02:18]** A gente mais para frente vai trabalhar com esse módulo de docker, mas vamos ver aqui, eu tenho como criar um container, gerenciar container, eu posso utilizar, tem aqui embaixo, cadê, Compose, ó, para utilizar Docker Compose, para gerenciar network, para gerenciar volume, cara, eu posso fazer praticamente todas as operações do Docker aqui utilizando esse módulo do Ansible, certo? Mas como eu disse, a gente vai focar agora nesse Ansible built-in, que são aqui os módulos default, certo? Onde eu tenho aqui o módulo para gerenciar pacotes no apt, tenho do IUN também, caso você utilize Red Hat, certo? Eu tenho aqui diversos módulos. Eu quero mostrar alguns para você ver na prática alguns módulos.

---

← [Criando o seu Inventário](../m04-ansible-inventory/dp13-m04-a02-criando-o-seu-inventario.md) · [Módulo Reboot](../m05-ansible-module/dp13-m05-a02-modulo-reboot.md) →
