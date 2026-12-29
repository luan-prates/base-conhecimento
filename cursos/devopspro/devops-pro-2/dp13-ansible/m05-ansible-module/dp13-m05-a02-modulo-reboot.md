---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Module"
aula: 2
titulo: "Módulo Reboot"
duracao: "03:51"
status: transcrita
conteudo_id: 317
video_id: "fda04064-30e5-48da-b0b4-7b362643703b"
temas: []
---

# Módulo Reboot

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Module](dp13-m05-ansible-module.md)

← [Introdução](../m05-ansible-module/dp13-m05-a01-introducao.md) · [Módulo Copy](../m05-ansible-module/dp13-m05-a03-modulo-copy.md) →

## Transcrição

**[00:00]** Deixa eu abrir aqui a minha máquina. Ou melhor, abrir o meu VS Code. Deixa eu tirar aqui, mover. Vou deletar aqui esses arquivos. E aqui eu vou colocar as máquinas que eu tenho lá na DigitalOcean. Vou pegar aqui certinho todas elas. Deixa eu pegar aqui também. Certo? Vou pegar aqui a 3, pegar aqui a 4 e por aí vai. Fecha aqui, Ansible, vou colocar aqui e agora o primeiro que eu vou mostrar para você aqui vai ser o módulo de reboot.

**[00:50]** Deixa eu pegar aqui. Dar um CTRL F, reboot. Aqui, ó. Esse módulo serve para você restartar a sua máquina. Então, se você quiser restartar as máquinas que estão sendo gerenciadas, você vai utilizar esse carinha. E para utilizar ele, aqui embaixo eu tenho justamente o que o módulo faz, qual a função do módulo e aqui embaixo eu tenho todos os parâmetros que eu posso passar aqui para o meu módulo, certo? E aqui embaixo, aqui os atributos também, e aqui embaixo eu tenho exemplos de uso. Cadê aqui? Exemplos de uso. Esses exemplos aqui, eles estão utilizando o formato do playbook.

**[01:35]** A gente não vai utilizar por enquanto o playbook, a gente vai utilizar o adhoc. Então, por enquanto, vamos ignorar aqui esses exemplos. Tem aqui os parâmetros, certo? É só dar uma olhada na documentação. Eu vou colocar o link desses módulos que a gente vai utilizar agora para você dar uma olhada aí depois na plataforma. E vamos executar aqui o comando. Eu vou executar aqui o Ansible. Vou utilizar todas as máquinas, menos i. Vou passar aqui o meu host. E vou passar aqui o módulo só que ao invés de utilizar o ping como eu tava utilizando antes vamos ver se conecta aqui ainda vai fazer o ping certinho vamos lá foi vamos mudar esse cara ao invés do ping vamos utilizar reboot utilizar o reboot, certo? Coloca aqui, vamos ver a execução, ele vai executar aqui, vai reiniciar todas as máquinas que estão aqui na DigitalOcean, ele vai fazer todo o restart das máquinas, ele vai rebootar essas máquinas, certo? E vai aguardar ali que as máquinas estejam no ar novamente. Ele vai tentar conectar novamente.

**[02:47]** Eu posso alterar isso aqui no parâmetro, post reboot delay, posso colocar aqui. Tem vários reboots timeout. Aqui, tempo máximo para esperar a máquina para ele fazer o reboot e responder o comando. Então, se eu quiser mudar. Vai ser aqui. Ele tem aqui o tempo de 600 segundos. Vamos ver aqui. Deixa ele terminar. Já botou aqui. Ele vai mostrando aqui. Vai mostrando que alterou. Olha que interessante. Ele agora mostra. Ele teve alteração. Eu mudei o estado da minha máquina é antes ele não estava mostrando nada e só mostrava lá sucesso é verdinho aí botou aqui ó change mudou aqui o status mas calma a gente vai ver isso depois quando estiver trabalhando com playbook um playbook fica maneiro ver isso aqui depois eu adianto um pouquinho o que é, mas por enquanto deixa quieto. Mostrou o alt changes. E aqui, beleza, restartou.

---

← [Introdução](../m05-ansible-module/dp13-m05-a01-introducao.md) · [Módulo Copy](../m05-ansible-module/dp13-m05-a03-modulo-copy.md) →
