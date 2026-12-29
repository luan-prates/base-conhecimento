---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Introdução"
aula: 1
titulo: "Infraestrutura como código e Ansible"
duracao: "06:58"
status: transcrita
conteudo_id: 308
video_id: "9d1ed121-d96f-4cc4-a4e9-6edda5604d3d"
temas: []
---

# Infraestrutura como código e Ansible

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Introdução](dp13-m01-introducao.md)

[Ansible e seus concorrentes](../m01-introducao/dp13-m01-a02-ansible-e-seus-concorrentes.md) →

## Transcrição

**[00:00]** Para começar aqui, vamos bater um papo para falar sobre o que é o Ansible. O Ansible é uma ferramenta criada pela Red Hat. Acredito que você conheça já a Red Hat, uma empresa grande no mercado. Foi comprada pela IBM. Diversas soluções de nuvem, de infraestrutura, de DevOps, são criadas pela Red Hat. A Red Hat, por exemplo, é criadora do OpenShift, para a execução de ambientes baseados em containers. O Ansible faz parte da Red Hat também, foi criado pela Red Hat. Ele é um projeto open source, escrito em Python, e ele tem como objetivo ser uma ferramenta de infraestrutura como código, mas para gerenciamento de configuração.

**[00:47]** O que é isso? Você vai utilizar o Ansible para configurar o seu ambiente de infraestrutura. Você pode utilizar para nuvem, você pode utilizar para o seu ambiente on-premise, para as suas máquinas virtuais, sem problema nenhum. E o legal do Ansible é que ele utiliza a estrutura baseada em YAML. Então, você não tem que aprender uma linguagem nova para trabalhar com Ansible. Você não tem que entender de programação necessariamente para trabalhar com Ansible. Por quê? Porque o Ansible utiliza um padrão em YAML. Você vai ver que em alguns momentos, você pode acabar tendo que utilizar programação certo mas é uma programação bem básica se você saca aí de python se você saca de script tem preços ali com python utilizando o jinja dois caras você vai conseguir utilizar numa boa é realmente ali bem básico aqui o conhecimento de programação, certo? Mas vamos entender uma coisa, como é que o Ansible funciona? O Ansible, deixa eu mudar aqui minha tela, o Ansible funciona da seguinte forma, vamos imaginar aqui que eu tenho algumas máquinas virtuais, eu tenho aqui, deixa eu botar aqui, uma, duas, três, quatro, cinco, cinco máquinas virtuais no meu ambiente.

**[02:08]** E agora eu quero adicionar aqui, por exemplo, o Nginx, certo? Eu vou botar aqui o Nginx para rodar nessas máquinas. Você, profissional de infraestrutura, profissional DevOps, como é que você faria isso aqui num ambiente sem infraestrutura como código, sem gerenciamento de configuração, utilizando esse tipo de ferramenta? Você aqui estaria acessando essas máquinas via SSH, acesso remoto, e executando a instalação em cada uma delas, utilizando apt-install, utilizando o i1-install, executando script, mas você teria que fazer a configuração, a execução da instalação nessas máquinas individualmente.

**[03:04]** E aí eu te pergunto, é produtivo fazer dessa forma? Porque por mais que você tenha ali um arquivo de script, por mais que você tenha ali os comandos, você vai copiar e colar, você vai ter que acessar individualmente cada máquina, executar a instrução, verificar se foi feito, para depois partir para outra máquina e aí por aí vai. Aqui com cinco máquinas, você consegue até fazer relativamente rápido. Mas imagina aí que são 10, 20, 50 máquinas. Cara, é um processo aí trabalhoso. Por mais que você consiga automatizar algumas coisas, cara, vai te tomar um tempo. E o que o Ansible faz aqui? O Ansible vai entrar como um elemento intermediário aqui entre você e essa infraestrutura, onde você vai aqui utilizar o Ansible e vai aplicar toda essa configuração também utilizando SSH, só que agora com o Ansible aqui sendo utilizado, e você aqui fazendo a gestão de configuração, todo o setup desse ambiente com uma só linha de comando.

**[04:16]** Porra, fantástico, né? Você não vai mais ficar acessando cada máquina remotamente. Você vai deixar de utilizar aqui um shell script ou seu acesso remoto executando os comandos e vai criar aqui uma infraestrutura com código utilizando o padrão YAML, onde o Ansible vai interpretar esse arquivo YAML e vai aplicar em todas as máquinas. E quando eu falo aqui do ambiente, da sua infraestrutura, eu não estou falando só máquina virtual, não. Você pode utilizar para máquina virtual também. O uso mais comum do Ansible é para realmente uso em máquina virtual. Mas, claro, você pode utilizar para executar rotina de banco de dados, você pode utilizar para fazer backup do seu banco de dados, você pode criar containers Docker remotamente utilizando Ansible, junto com Docker Compose, ou até sem Docker Compose, utilizando linha de comando.

**[05:16]** A gente vai ver isso aqui nesse módulo da formação DevOps Pro também. Você pode trabalhar com Kubernetes, você pode provisionar elementos de nuvem também utilizando Ansible. Cara, dá para fazer muita coisa, muita coisa com Ansible. Então, se você acha que, ah, Fabrício, eu não vou aprender Ansible porque cara, é só para máquina virtual, eu não preciso disso, não é bem por aí. Você pode fazer muita coisa com Ansible, certo? Rotinas de backup, cara, o céu é o limite, tá? Então, você vai ter muitos ganhos aí como profissional DevOps que sabe trabalhar com Ansible, porque ele vai te ajudar muito nessa automação. E tem um outro ponto também muito importante. Quando você trabalha com Ansible, combinado com Pipelines CICD, você consegue criar uma camada agnóstica em cima da sua Pipelines CICD, você consegue criar uma camada agnóstica em cima da sua pipeline CICD. Porque, imagina o seguinte, toda pipeline CICD, você precisa utilizar as instruções da tecnologia de pipeline para fazer as suas tarefas. Se você utiliza o Ansible aqui, você cria uma camada agnóstica, onde você consegue pegar todo esse código Ansible e migrar entre as pipelines. Você pode utilizar esse código Ansible no Git Hub Actions, no Jenkins, no GitLab.

**[06:35]** Todos eles vão funcionar numa boa porque você vai estar rodando o Ansible ali por cima da pipeline. Certo? Você vai ter que fazer ali algumas alterações em particular de cada ferramenta, mas a ideia é que ele funcione como um todo em todas as tecnologias. Então você consegue criar uma camada agnóstica também em relação às tecnologias de pipeline.

---

[Ansible e seus concorrentes](../m01-introducao/dp13-m01-a02-ansible-e-seus-concorrentes.md) →
