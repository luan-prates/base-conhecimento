---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Montando o seu primeiro ambiente Kubernetes"
aula: 3
titulo: "Kubectl"
duracao: "03:53"
status: transcrita
conteudo_id: 634
video_id: "633bfc95-aeee-46cb-ab69-1a1ba246c369"
temas: []
---

# Kubectl

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Montando o seu primeiro ambiente Kubernetes](dp06-m02-montando-o-seu-primeiro-ambiente.md)

← [Requisito ambiente Windows](../m02-montando-o-seu-primeiro-ambiente/dp06-m02-a02-requisito-ambiente-windows.md) · [Montando o seu primeiro ambiente Kubernetes](../m02-montando-o-seu-primeiro-ambiente/dp06-m02-a04-montando-o-seu-primeiro-ambiente-kubernetes.md) →

## Conteúdo

Kubectl 
 https://kubernetes.io/docs/tasks/tools/

## Transcrição

**[00:00]** A primeira ferramenta que eu quero mostrar aqui para você e que você precisa instalar é o Kubectl. O Kubectl é a ferramenta de linha de comando que é utilizada para interagir com o Cluster Kubernetes. Então, se você vai criar o seu pod, se você vai criar o seu service, se você vai verificar informações do Cluster Kubernetes, você precisa ter o Kubectl para fazer essa comunicação. Por debaixo dos panos, ele vai se comunicar com a API do Kubernetes. A gente vai ver também como se comunicar com a API do Kubernetes direto, mas no dia a dia, mesmo na prática, você vai utilizar o Kubectl. Então, você precisa ter instalado. Eu vou deixar o link com essa página aqui de instalação do cubctl para você fazer todo o passo a passo de instalação e o cubctl pode ser instalado aqui ó no ambiente Linux Mac e Windows é só seguir aqui o passo a passo da plataforma que você tá utilizando que você não vai ter problema nenhum caso você tenha coloca lá na comunidade coloca lá no fórum que eu e a minha equipe vamos te ajudar.

**[01:07]** No Linux, você vai escolher aqui qual gerenciador de pacote que você vai utilizar ou se você quiser utilizar aqui direto o binário e fazer a instalação, certo? No meu caso aqui, eu utilizei a distribuição Ubuntu, que é baseada no Debian, e aí eu segui esse passo a passo aqui de instalação. Se você utiliza Red Hat, você vai utilizar Red Hat, SUSE e por aí vai, certo? No Mac, você vai utilizar o Homebrew, tem até aqui. No caso, aqui embaixo, você vai utilizar aqui Homebrew para fazer a instalação. E no Windows, você vai utilizar o Chocolatey, que eu falei para você instalar.

**[01:54]** Aqui você pode utilizar o binário, mas eu não gosto muito de utilizar essa instalação. Você pode utilizar direto o Choco show com install executando o PowerShell em modo administrador que você vai conseguir fazer aqui a instalação, eu no caso aqui, eu já tenho aqui instalado o Kubectl, ele já mostra que está funcionando e um ponto muito importante é que o Kubectl toda a configuração do Kubectl com o Cluster Kubernetes para ele Kubectl com o Cluster Kubernetes, para ele se comunicar com o Cluster Kubernetes, as credenciais de acesso, toda a parte de endereçamento do Cluster, ele vai ficar num cara chamado kubconfig. E esse kubconfig, ele fica aqui, no seu diretório home na sua pasta de usuário home e vai ter aqui um diretório oculto ponto kubi e dentro dele você vai ter aqui ó o arquivo config tem aqui outros mais o config é que é realmente o arquivo de configuração eu vou abrir aqui no vs code? E você vai ver que o arquivo config nada mais é do que um arquivo YAML com todas as informações para você acessar o cluster Kubernetes. A gente vai ver mais informações sobre esse arquivo de config mais na frente, quando a gente falar sobre gerenciamento de múltiplos clusters, quando a gente falar aqui de contexto, mas o kubectl funciona dessa forma.

**[03:27]** Então, faz a instalação aqui do cluster Kubernetes. Se não tiver a pasta .kub lá oculta no seu diretório home, pode criar, não tem problema nenhum. Mas, de qualquer forma, os próximos passos, quando a gente trabalhar com o K3D para criar o nosso cluster Kubernetes ele já vai fazer essa configuração então basicamente faz aqui a instalação do Kubectl e vamos para o próximo passo

---

← [Requisito ambiente Windows](../m02-montando-o-seu-primeiro-ambiente/dp06-m02-a02-requisito-ambiente-windows.md) · [Montando o seu primeiro ambiente Kubernetes](../m02-montando-o-seu-primeiro-ambiente/dp06-m02-a04-montando-o-seu-primeiro-ambiente-kubernetes.md) →
