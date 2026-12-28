---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Introdução"
aula: 4
titulo: "Terraform vs Ansible"
duracao: "04:24"
status: transcrita
conteudo_id: 7288
video_id: "ddfe8589-f938-49af-a54a-a2a2c3204866"
temas: []
---

# Terraform vs Ansible

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Introdução](f311-m01-introducao.md)

← [idempotência](../m01-introducao/f311-m01-a03-idempotencia.md) · [Gerenciamento de estado](../m01-introducao/f311-m01-a05-gerenciamento-de-estado.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente falou sobre indepotência e o porquê isso é tão importante principalmente no contexto que o terraforme se encontra, legal? Nesse vídeo eu quero tirar algumas dúvidas que são extremamente comuns em relação ao terraforme e uma ferramenta também que é bem famosa chamada Ansible. Então presta bem atenção porque isso aí é muito importante mesmo. Então o que acontece? Normalmente quando a gente ouve falar em terraforme a gente também de leve ou bem pesado a gente escuta falar bastante sobre Ansible, mas afinal das contas o terraforme é um concorrente do Ansible, eu consigo substituir o Ansible pelo terraforme?

**[00:50]** Qual é a diferença entre essas duas ferramentas? Então vamos lá. A primeira coisa que eu gostaria de falar é o seguinte, o que o terraforme faz de melhor? O terraforme ele faz de melhor é provisionar a infraestrutura, o que o Ansible faz de melhor? O que o Ansible faz de melhor é fazer gerenciamento e automação de configurações. Então o que acontece aí nesse sentido aqui? Então eu tenho terraforme e eu tenho Ansible, cada um de forma geral ele tem o seu propósito mais forte, terraforme provisionar infraestrutura, o Ansible gerenciar automação e automatizar configurações e instalações e tudo mais.

**[01:39]** Por outro lado o que acontece? Eu consigo por exemplo criar um cluster Kubernetes, fazer ações na AWS utilizando Ansible. Eu consigo fazer isso com Ansible. Da mesma forma que eu consigo fazer uma instalação de alguns serviços e algumas configurações de alguns serviços com o terraforme. Então se você perceber, existe um overlap, um overlapping entre essas duas ferramentas. Mas o que você vai perceber é que o terraforme não faz tão bem, por exemplo, esse gerenciamento e automação de configurações. Da mesma forma que você vai perceber que o Ansible não é tão bom para o provisionamento de infraestrutura.

**[02:28]** Então no final das contas o que acontece muito nos dias de hoje é a galera de infra, de DevOps, os Devs e tudo mais utilizar em conjunto o terraforme e o Ansible. Então olha só que interessante, perceba que muitas vezes ao invés de você ficar pensando em utilizar apenas uma ferramenta e falar o que é melhor que o que, você pode utilizar essas coisas em conjunto. Wesley, eu não entendi muito bem essa história de gerenciamento de configuração e automação. Vamos imaginar que eu tenho 50 máquinas e eu quero nessas 50 máquinas instalar o Nginx e fazer algumas configurações do Nginx para ele trocar alguns arquivos, fazer algumas mudanças de host e também mudar o hostname de cada máquina e instalar o Vim e fazer um monte de coisa.

**[03:20]** Obviamente você não vai entrar em máquina por máquina para fazer essa alteração. Então no Ansible o que você faz, você pega o IP de todas as máquinas, coloca em uma espécie de inventário, roda o Ansible e ele entra em todas as máquinas e faz o serviço automatizado. Então esse aí é o grande ponto, o grande gol que a gente tem com o Ansible. O forte do Terraform é falar, eu quero esses servidores, eu quero botar esses 50 servidores no ar nessas configurações, nessa rede, nessa VPC, utilizando essa subnet com essas configurações de segurança e o Terraform sobe esses 50 servidores e o Ansible configura esses 50 servidores. Fez sentido para você? Espero que sim. Então no próximo vídeo a gente vai continuar avançando sobre esse assunto quando a gente está falando sobre Terraform.

**[04:07]** Eu quero explicar para vocês como o Terraform consegue, na realidade, garantir toda essa indepotência para ter um melhor resultado final quando você declara a sua infraestrutura. Maravilha? Então vamos lá, até o nosso próximo vídeo.

---

← [idempotência](../m01-introducao/f311-m01-a03-idempotencia.md) · [Gerenciamento de estado](../m01-introducao/f311-m01-a05-gerenciamento-de-estado.md) →
