---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Introdução"
aula: 6
titulo: "Azure CLI"
duracao: "05:51"
status: transcrita
conteudo_id: 1111
video_id: "7db6cb8e-4e99-4709-9356-fd03310a564f"
temas: []
---

# Azure CLI

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Introdução](dp17-m01-introducao.md)

← [Service Principal](../m01-introducao/dp17-m01-a05-service-principal.md) · [Azure e Terraform](../m01-introducao/dp17-m01-a07-azure-e-terraform.md) →

## Conteúdo

Link para a documentação do Azure CLI:
[https://learn.microsoft.com/pt-br/cli/azure/install-azure-cli](https://learn.microsoft.com/pt-br/cli/azure/install-azure-cli)

## Transcrição

**[00:00]** Bom, então agora que você sabe os conceitos principais do Azure, a parte de região, zona de disponibilidade, o conceito de Subscription e Resource Group, além da parte de segurança e criação de usuários, Service Principal, vamos começar a dar os próximos passos para poder ir mais na prática nesse nosso módulo de DevOps no Azure. Então, aqui eu vou mostrar para você como instalar o AZ-Série I, o Azure Série I, a ferramenta de linha de comando no seu ambiente. E essa ferramenta é importante porque com ela você vai conseguir interagir com a sua conta Azure por linha de comando, ao invés de ter que ir na interface web que a gente viu aqui e tudo mais, você, com uma linha de comando, você consegue criar e gerenciar os seus recursos.

**[00:52]** E quando a gente trabalha com o Terraform, é muito importante ter ela aí no seu ambiente. Você vai ver isso depois, mas vamos fazer aqui a instalação para instalar o Azure CLI tem o link aqui de instalação onde tem a página de instalação eu vou abrir aqui no meu browser e eu vou deixar aí o link aí embaixo para você ver também para entrar aqui direto no link. Então, a instalação do Azure CLI, você pode fazer em qualquer sistema operacional. Você pode fazer aqui no Windows, no macOS, no Linux. Você pode executar em containers docker também.

**[01:37]** Se você estiver utilizando dev containers, por exemplo, é uma boa abordagem também. Você fazer o seu setup todo no Docker. Mas aqui, no meu caso, eu vou rodar no ambiente Linux, porque eu estou utilizando aqui o WSL. Então eu tenho aqui uma distribuição Ubuntu, que é o que eu recomendo que você faça se você estiver no ambiente Windows. Você pode botar no PowerShell, no seu ambiente Windows direto? Pode, mas eu sempre recomendo usar o WSL. É a melhor forma de você ter uma estação de trabalho para trabalhar com DevOps, com Cloud e desenvolvimento nos dias de hoje, utilizando o ambiente Linux com WSL ou o ambiente Linux nativo.

**[02:24]** E se você estiver no Mac mesma coisa então vamos fazer aqui a instalação no meu caso aqui no ambiente Linux vou botar aqui ó instalar Linux E aí dependendo da distribuição que você tá utilizando você vai colocar aqui a você vai selecionar aqui e vai ver a parte de instalação no meu caso estou utilizando o Ubuntu Debian estou utilizando aqui o apt vou selecionar aqui essa opção se você tiver utilizando Red Hat ou centos OS ou pensuse e por aí vai você vai selecionar aqui então feito isso vou ver aqui ó eu tenho como instalar tudo com um comando só pegar aqui esse comando de instalação e fazer tudo de uma vez ou eu posso fazer instalação aqui passo a passo cara eu sempre utilizo essa instalação direta ainda mais que é um material oficial da Microsoft é um script direto criado pela Microsoft.

**[03:27]** Então não tem problema nenhum. Vou copiar aqui esse comando. Vou colocar aqui na minha máquina. Eu no caso aqui, eu já tenho aqui instalado. Se eu vir aqui a Z, ele já vai ter aqui instalado. Mas eu vou executar aqui de novo para você ver como funciona ele vai pedir aqui a minha senha de usuário na porque eu tô executando aqui com alto privilégio E aí beleza ele vai fazer aqui todo o processo de instalação no meu caso aqui é bem rapidinho porque eu já tenho instalado no seu vai demorar um pouquinho mais e aí no final você vai ter aqui ó o agência lá e vai Jusser e instalado E aí depois que você faz a instalação é importante também fazer a autenticação para você ter ali o da sua ferramenta de linha de comando é vinculada a sua conta para sempre que você executar um comando e saber qual é a sua subscript um qual é sua conta e tudo mais então para isso eu vou executar aqui o az login e aí ele vai autenticar aqui a minha conta ele vai gerar aqui uma url onde eu vou pegar aqui, eu vou pegar essa URL, vou copiar e vou abrir no navegador, certo?

**[04:49]** Coloco aqui e aí ele vai pedir para eu autenticar. Vou colocar aqui a minha conta, beleza? Aí você vai colocar sua senha e tudo mais. E como eu tenho aqui no meu cenário várias subscriptions, tenho aqui vários tenants vinculados na minha conta, ele vai pedir para eu configurar aqui qual subscription que eu quero utilizar por padrão e tudo mais. No meu caso aqui, eu vou colocar para usar como padrão a minha assinatura do Visual Studio Enterprise. Se você tiver uma subscription só, ele já vai direto, não tem problema nenhum. Então, eu vou colocar aqui um, beleza, e aí já está configurado, certo? Então, feito essa configuração, a gente pode ir para o próximo passo, que é a criação e a configuração do Terraform para a gente pode ir para o próximo passo, que é a criação e a configuração do Terraform para a gente começar a criar os recursos no Azure.

---

← [Service Principal](../m01-introducao/dp17-m01-a05-service-principal.md) · [Azure e Terraform](../m01-introducao/dp17-m01-a07-azure-e-terraform.md) →
