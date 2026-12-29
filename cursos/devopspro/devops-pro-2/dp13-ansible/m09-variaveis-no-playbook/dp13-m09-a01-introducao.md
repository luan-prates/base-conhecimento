---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Variáveis no Playbook"
aula: 1
titulo: "Introdução"
duracao: "03:10"
status: transcrita
conteudo_id: 327
video_id: "703e91ae-dc1b-4567-85b9-f401588f5576"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Variáveis no Playbook](dp13-m09-variaveis-no-playbook.md)

← [Criação de Usuário com Playbook](../m08-ansible-playbook/dp13-m08-a04-criacao-de-usuario-com-playbook.md) · [Variáveis no Playbook](../m09-variaveis-no-playbook/dp13-m09-a02-variaveis-no-playbook.md) →

## Transcrição

**[00:00]** Então, até agora, nós utilizamos o Playbook, conseguimos criar o gerenciamento de configuração da nossa infraestrutura utilizando o Playbook direto nas máquinas virtuais, mas, cara, a utilização desse Playbook está muito fixa, está muito estática. Eu não consigo, por exemplo, mudar o nome do usuário Fabrício Veronese. Para mudar o parâmetro ali, mudar o usuário que eu vou criar, eu tenho que pegar o arquivo emul e alterar em cada local onde tem o Fabrício Veronese. E existe um recurso no playbook que é o uso de variáveis. Assim como na programação, quando eu quero reaproveitar um código quando eu quero fazer com que ele seja mais otimizável eu utilizo variáveis e quando nós falamos em infraestrutura como código isso também é uma preocupação então eu vou te mostrar agora como trabalhar com variáveis e toda vez que você quiser criar parâmetros fazer com que uma configuração seja reaproveitável para que você consiga distribuir para os membros da sua equipe ou para outras pessoas utilizarem só que de uma forma muito mais otimizáveis você vai utilizar variáveis e para você definir variáveis tem algumas formas diferentes. Você pode utilizar direto no arquivo yaml, onde você declara variável no arquivo yaml e ele é muito utilizado quando você tem ali vários lugares no seu arquivo yaml que precisa utilizar aquele valor. Então ao invés de você colocar em vários locais, você vai criar

**[01:42]** uma variável estática mesmo no seu arquivo YAML e vai utilizar sempre a variável. Precisa alterar aquele valor? Você só tem um ponto ali de alteração que vai ser replicado no seu playbook inteiro. E além disso, você pode passar variáveis também por linha de comando. Dessa forma fica muito mais otimizável. Você pode mudar sempre que você for executar a linha de comando. Arquivos e YAML também, onde você pode vincular pelo playbook ou via linha de comando e você também pode utilizar variáveis direto no inventário. A gente vai utilizar todas essas formas aqui, eu vou te mostrar um a um para você aprender e saber exatamente qual utilizar e em cada momento e um ponto muito importante em relação a nomes de variáveis é que você não pode utilizar palavras reservadas do Ansible e do Python já que o Ansible ele tem como base ali o Python você não pode utilizar você precisa trabalhar sempre começando com palavras, você não vai começar suas variáveis utilizando números e você pode utilizar letras, números e também underscore, certo? São as formas que você tem de nomear variáveis. Então agora eu vou te mostrar essas opções que eu te falei de criação de variáveis para você diferenciar e saber qual realmente utilizar.

---

← [Criação de Usuário com Playbook](../m08-ansible-playbook/dp13-m08-a04-criacao-de-usuario-com-playbook.md) · [Variáveis no Playbook](../m09-variaveis-no-playbook/dp13-m09-a02-variaveis-no-playbook.md) →
