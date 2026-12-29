---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Gerenciamento do Ciclo de Vida do Terraform"
aula: 6
titulo: "Custom Condition Checks"
duracao: "04:13"
status: transcrita
conteudo_id: 295
video_id: "590ff343-0060-46cd-bb80-01ff5d474012"
temas: []
---

# Custom Condition Checks

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Gerenciamento do Ciclo de Vida do Terraform](dp12-m11-gerenciamento-do-ciclo-de-vida-do.md)

← [Replace triggered by](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a05-replace-triggered-by.md) · [Introdução](../m12-terraform-workspace/dp12-m12-a01-introducao.md) →

## Transcrição

**[00:00]** Agora, eu posso trabalhar com outro recurso aqui do Lifecycle, que é o Custom Condition. Eu posso definir para um recurso do meu projeto Terraform uma condição para ele ser criado. Eu posso colocar uma regra, por exemplo, em que eu só aceito criar o meu recurso computacional, o meu recurso no Terraform, em determinada região. Ou seguindo um padrão de nomenclatura eu posso criar várias regras eu vou criar aqui por exemplo um padrão baseado na região deixa eu criar aqui primeiro uma variable eu vou botar aqui vai ser região e aí eu vou especificar aqui eu vou botar aqui o default o default value vou botar aqui como New York City 1 certo e agora eu vou especificar o seguinte eu vou criar um life cycle aqui que vai ser uma pré condition na vai ser uma condição em que a condição vai ser o seguinte eu só vou aceitar é criar esse meu recurso caso a região do meu recurso aqui da da variável, seja igual a New York City 1, certo?

**[01:32]** Ou, vou pegar aqui, ou, deixa eu copiar aqui para ficar mais fácil, para não fazer cagada também, ou New York City 3, certo? E aí eu posso colocar um error message parecido com a validação também de variável, onde a região a região precisa ser New York City 1 ou New York City 3 certo? Defino isso E aí vamos dar uma olhada aqui No meu Apply Beleza Trabalha de boa Se eu colocar aqui o 3 Deixa eu colocar aqui No caso Apply Vou botar aqui o VAR Passando Região Igual a New York City 3, certo?

**[02:32]** Deixa eu executar. Aqui no caso, faz certo que dá certo, né? Pega aqui a região e coloca também no lugar, né? Vou botar aqui, né? var.região, faz certo que dá certo aplico aqui ó aí vai falar vai ser destruído doinhez ele vai recriar vai fazer todo aquele processo de recriação do meu do meu droplet deixa ele terminar para gente mudar show então terminou aqui de criar beleza do um cria agora vamos testar o seguinte eu vou ó a região precisa ser new york city 1 ou new york city 3 né esse meu inglês rebuscado joel santana mas agora eu criei uma pré condição para provisionar ali para criar o meu recurso então você pode criar algumas regras dependendo ali da cara dependendo da política que você tem se tiver alguma condição pode definir isso na variável ou você pode utilizar esse life cycle no seu recurso certo então essas são as opções que você tem para gerenciar o ciclo de vida dos seus recursos no Terraform.

**[04:07]** Agora a gente vai ver aqui um ponto muito importante que é o gerenciamento de ambientes.

---

← [Replace triggered by](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a05-replace-triggered-by.md) · [Introdução](../m12-terraform-workspace/dp12-m12-a01-introducao.md) →
