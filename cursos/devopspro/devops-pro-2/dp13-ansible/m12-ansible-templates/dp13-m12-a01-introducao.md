---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Templates"
aula: 1
titulo: "Introdução"
duracao: "02:50"
status: transcrita
conteudo_id: 340
video_id: "e3045c35-dab4-4bd5-b90d-a8e2eb8fd605"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Templates](dp13-m12-ansible-templates.md)

← [Facts no Playbook](../m11-ansible-facts/dp13-m11-a03-facts-no-playbook.md) · [Template Simples](../m12-ansible-templates/dp13-m12-a02-template-simples.md) →

## Transcrição

**[00:00]** Até agora a gente viu como trabalhar com variáveis no Ansible para poder reaproveitar os nossos playbooks, otimizar a configuração do nosso ambiente, conseguir distribuir entre as equipes, parametrizar. Ficou muito mais fácil de reaproveitar os nossos playbooks até agora. Mas tem muito mais coisa para se ver e muitos mais recursos no Ansible que eu posso utilizar. E o próximo que eu quero mostrar para você é o uso de template. Porque o que acontece? No exemplo anterior do Nginx, eu utilizei o nginx.conf para parametrizar o usuário que eu ia utilizar para executar o Nginx para poder expor lá a minha página web. Mas até agora, o uso de variáveis não faz com que eu consiga alterar os valores desse arquivo de configuração. Se você pensar aí, se eu quiser botar lá, tirar o Fabrício Veronese e colocar o fulano, pô, no playbook, beleza, eu consigo criar lá o usuário, consigo colocar uma variável e trocar numa boa. Mas como é que você faria com o arquivo de configuração?

**[01:08]** Não dá, né? Teria que trocar lá o Fabrício Veronese manualmente. E isso, putz, não é o que eu quero. Eu quero ter um reaproveitamento completo da minha configuração. Não quero me preocupar em alterar arquivo estático do gerenciamento de configuração do meu ambiente. E é por isso que eu vou te mostrar agora como trabalhar com templates no Ansible. Se você nunca trabalhou com templates, basicamente você cria uma estrutura semi-estática de arquivo. Você vai pegar um arquivo de configuração como o do Nginx, ou Prometheus, qualquer outro que você for utilizar, e vai criar parâmetros-chave dentro desse arquivo, que nós vamos chamar de templates.

**[01:54]** Aí eu tenho caracteres especiais que eu utilizo para isso. Eu posso colocar estrutura de repetição, posso colocar estrutura de decisão, e aí, dependendo dos valores que eu combino com esse template, eu vou ter um output que vai ser o arquivo que vai ser utilizado para configuração. No caso aqui do Ansible, eu vou trabalhar com o Jinja, que é uma ferramenta de template, de criação de template comum e muito utilizada no Python. Já que o Ansible é baseado no Python, é escrito em Python, faz sentido utilizar o Jinja, que é amplamente utilizado no mercado em criações de templates, criações de aplicações web também nesse formato de template. Se você já tem alguma familiaridade com Python, provavelmente você conhece. Se você não tem essa familiaridade, calma que a gente vai fazer aqui do zero.

**[02:48]** Eu vou te mostrar passo a passo para criar esse cara.

---

← [Facts no Playbook](../m11-ansible-facts/dp13-m11-a03-facts-no-playbook.md) · [Template Simples](../m12-ansible-templates/dp13-m12-a02-template-simples.md) →
