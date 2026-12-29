---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Gerenciamento do Ciclo de Vida do Terraform"
aula: 3
titulo: "Prevent Destroy"
duracao: "03:55"
status: transcrita
conteudo_id: 292
video_id: "83b90179-1826-4019-8c1a-698f5aaaac31"
temas: []
---

# Prevent Destroy

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Gerenciamento do Ciclo de Vida do Terraform](dp12-m11-gerenciamento-do-ciclo-de-vida-do.md)

← [Create before destroy](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a02-create-before-destroy.md) · [Ignore Changes](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a04-ignore-changes.md) →

## Transcrição

**[00:00]** Agora eu quero te mostrar aqui um outro recurso que é o prevent destroy. Antes eu mostrei o recurso que foi o create before, que é criava antes de destruir. Agora esse prevent previne que você não vai destruir um recurso. Então quando eu defino isso no lifecycle cycle de um recurso ele garante que esse recurso ele não vai ser destruído então quando você trabalha com o ambiente de produção ou até um ambiente de homologação que tem equipe de teste ali trabalhando e não pode ser realmente destruído o ambiente esse cara é o ideal porque você garante que ele não vai destruir ali esse recurso então vamos mudar agora vou pegar aqui e eu vou mudar o life cycle para botar justamente esse prevent destroy primeiro eu vou colocar aqui o falso tá vou colocar aqui é o falso como é que ele vai se comportar vamos dar uma olhada na botei ali como falso que é o padrão e vamos lá terraforme apply aqui ó e a não botei a fly faz certo que dá certo né terraforme destrói tá lá ó, aqui, enter a value, yes, ele vai destruir a infraestrutura, beleza, comportamento esperado, que ele destrua realmente, que o prevent destroy está como falso, vamos ver, aqui, vamos lá, ok, e agora eu vou fazer o seguinte seguinte eu vou botar aqui como verdadeiro então agora eu

**[01:51]** vou executar aqui o apply para aplicar aqui meu projeto certo tá lá rodando beleza tá lá ó criou e agora eu vou fazer o seguinte eu vou mudar aqui de novo New York City 1 vou colocar aqui terra terraform apply olha lá ele não deixa eu destruir a instância ele não deixa eu destruir a máquina virtual ele não deixa eu destruir o Life Cycle como Prevent Destroy.

**[02:45]** Previna a destruição. Então, dessa forma, eu não consigo destruir aqui o meu elemento. Certo? Se eu vir aqui e colocar em Terraform Destroy, mesma coisa certo? então caso você tenha ali que se preocupar com recriação de recurso principalmente em pipeline quando coloca lá o auto approve que executa ali direto e você tem que prevenir que certos recursos não sejam destruídos cara o prevent destroy é concreto e você tem que prevenir que certos recursos não sejam destruídos cara o prevent destroy é o elemento para isso para agora poder destruir novamente eu venho aqui false e aí eu vou conseguir destruir ó numa boa uma boa, normalmente. Beleza?

**[03:46]** Já deixei terminar. Deixei terminar aqui. Show de bola. Beleza.

---

← [Create before destroy](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a02-create-before-destroy.md) · [Ignore Changes](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a04-ignore-changes.md) →
