---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Registers"
aula: 4
titulo: "Usando register em outros módulos"
duracao: "03:46"
status: transcrita
conteudo_id: 336
video_id: "6f5a3b55-9a27-490a-b727-0c6812f5f057"
temas: []
---

# Usando register em outros módulos

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Registers](dp13-m10-registers.md)

← [Exemplo Prático](../m10-registers/dp13-m10-a03-exemplo-pratico.md) · [Introdução](../m11-ansible-facts/dp13-m11-a01-introducao.md) →

## Transcrição

**[00:00]** Agora um ponto muito importante também é o seguinte. Aqui eu trabalhei com a execução de comando. E antes também executando o comando ps. Mas eu posso utilizar também aqui para registrar variáveis o resultado de qualquer módulo. E eu vou te mostrar isso agora. Eu vou deletar esse cara. Certo? E eu vou utilizar aqui um outro playbook eu vou pegar aqui e botar instalação do nginx a gente vai instalar aqui o nginx simples tão simples quanto isso botar aqui os hosts no caso vão ser todos remote user também vou botar aqui como root, autoc nginx e vou botar aqui o nome teste de instalação do nginx para não ficar igual e aí eu vou utilizar o ansible.builtin.apt certo aí eu vou botar aqui o name vai ser nginx vou especificar aqui o state como present ok botar aqui o update underscore cache para botar como verdadeiro para ele fazer aqui a atualização do repositório

**[01:49]** a um ponto aqui também que é importante o register para ir registrar como nginx out agora aqui, name, vou só verificar o resultado e agora eu vou copiar aqui essa parte inicial ok, vou botar aqui em debug, eu vou usar o debug e aqui eu vou usar a mensagem que vai ser justamente a minha saída aqui do Nginx out. Opa, beleza. Agora eu volto e aqui no caso eu estou na máquina virtual, saí dela.

**[02:39]** Vou agora executar de novo o comando. Cadê o Ansible Playbook? Vou executar e vai fazer a instalação nas três máquinas só que agora eu vou ver o output, eu vou ver o resultado do módulo de instalação do apt lá do Nginx. Então você pode utilizar o register para pegar o resultado da execução de qualquer módulo do Ansible. Aqui a instalação demora um pouquinho mais, ela está instalando. Deixa ele terminar para a gente ver. Olha lá, fez aqui a instalação e ele mostra todo o output. No caso, como ele está fazendo a instalação do pacote, ele vai mostrando aqui todo o resultado. O apt update você consegue ver aqui, o output também.

**[03:29]** Então, não importa qual módulo você está utilizando, você consegue pegar o resultado e trabalhar ali no seu playbook para fazer o gerenciamento de configuração e ter um playbook muito mais reaproveitável e customizável.

---

← [Exemplo Prático](../m10-registers/dp13-m10-a03-exemplo-pratico.md) · [Introdução](../m11-ansible-facts/dp13-m11-a01-introducao.md) →
