---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Introdução"
aula: 2
titulo: "Ansible e seus concorrentes"
duracao: "04:04"
status: transcrita
conteudo_id: 309
video_id: "db4ada39-ae82-4df5-a28d-d8ed2c817241"
temas: []
---

# Ansible e seus concorrentes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Introdução](dp13-m01-introducao.md)

← [Infraestrutura como código e Ansible](../m01-introducao/dp13-m01-a01-infraestrutura-como-codigo-e-ansible.md) · [Estrutura do Ansible](../m01-introducao/dp13-m01-a03-estrutura-do-ansible.md) →

## Transcrição

**[00:00]** E um ponto muito importante que você deve estar se perguntando aí. Falei isso, quais são os concorrentes do Ansible? O Terraform é o concorrente do Ansible? Quem é que concorre com o Ansible? Então, os principais concorrentes do Ansible é o Chef e o Puppet. Mas a vantagem do Ansible é que o Ansible utiliza o YAML para criar as suas tarefas. Utiliza o YAML para criar as suas tarefas. Você não vai precisar aprender linguagens específicas para você trabalhar com o Ansible. Agora, eu não tenho certeza, porque eu realmente não conheço exatamente o Chef e o Puppet, mas eu não sei se é o Chef ou se é o Puppet que trabalha com o código Ruby. Então, para você utilizar, você tem que aprender Ruby, entendeu?

**[00:48]** E com o Ansible não acontece isso. Por quê? Porque você vai utilizar basicamente a estrutura de YAML para aplicar as configurações na sua infraestrutura. E um ponto muito legal também é que o Ansible, como eu mostrei aqui no nosso board, ele trabalha com um modelo baseado em SSH. Você vai acessar ele aqui via SSH. Você não vai precisar instalar nenhum cliente no Ansible, nada disso, quando você for trabalhar com ele. Você não tem que colocar ali um cliente nas máquinas. Você vai fazer isso direto com o Ansible, acessando via SSH e você não precisa de mais nada. Nessas outras ferramentas, você já precisa disso. E um outro ponto muito interessante é o seguinte. Você já deve ter visto lá o nosso módulo de Terraform, de infraestrutura como código. Eu já falei sobre isso lá no módulo de Terraform, de infraestrutura como código. Eu já falei sobre isso lá no módulo de Terraform, mas vou falar de novo, que é o seguinte.

**[01:49]** Fabrício, o Ansible, ele concorre ali com o Terraform? Quem é melhor, o Terraform ou o Ansible? E aí é que entra um ponto muito importante, que você precisa ter isso em mente, principalmente para você se diferenciar de outros profissionais que têm essa confusão aí na cabeça. O Ansible e o Terraform, eles não concorrem entre si. Vou voltar aqui para a nossa tela. Por quê? Porque o Terraform, ele é uma ferramenta de infraestrutura como código de provisionamento. Provisionamento. O que isso significa? Que o Terraform vai criar a infraestrutura, ele vai criar os elementos de infraestrutura no seu Cloud Provider, no seu Data Center, enfim, no ambiente que você declara a infraestrutura e vai criar os elementos. Já o Ansible, ele vai fazer diferente.

**[02:48]** Ele vai fazer o quê? Ele vai fazer a configuração. Certo? Isso significa o quê? Que o Terraform e o Ansible, na verdade, é esse complemento. Por quê? Você vai primeiro criar todos os elementos de infraestrutura utilizando terraform e o Ansible vai entrar aqui para fazer a configuração desses elementos. Então, putz, se tiver de novo aquela pergunta na sua cabeça ou alguém perguntar para você cara, qual dessas ferramentas aqui de infraestrutura como código é melhor? Pô, Terraform ou Ansible? Você já sabe a resposta. E isso pode parecer besteira, mas, cara, diferencia muito você de outros profissionais, certo? E fora que você saber o Ansible e a importância dele para o ambiente DevOps, que é toda essa parte de configuração de ambiente, de automação, para você criar essas camadas agnósticas na sua pipeline, você conseguir, com uma linha de código só, replicar a configuração em várias máquinas diferentes, vai fazer ou não você se diferenciar como profissional?

**[04:01]** Com toda certeza vai fazer você se diferenciar.

---

← [Infraestrutura como código e Ansible](../m01-introducao/dp13-m01-a01-infraestrutura-como-codigo-e-ansible.md) · [Estrutura do Ansible](../m01-introducao/dp13-m01-a03-estrutura-do-ansible.md) →
