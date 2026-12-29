---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "ArgoCD CLI"
aula: 2
titulo: "Instalação"
duracao: "03:18"
status: transcrita
conteudo_id: 1129
video_id: "31dbbe17-259e-4f49-a10e-f7ec884de85d"
temas: []
---

# Instalação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [ArgoCD CLI](dp18-m06-argocd-cli.md)

← [Introdução](../m06-argocd-cli/dp18-m06-a01-introducao.md) · [Comandos](../m06-argocd-cli/dp18-m06-a03-comandos.md) →

## Transcrição

**[00:00]** Bom, o primeiro passo para trabalhar aqui com o Argo CD Ciali é ter ele instalado aqui no nosso ambiente. E para fazer a instalação do Argo CD Ciali, tem o site com a documentação do Argo CD que você pode utilizar aqui para seguir o passo a passo. E você pode instalar o Argo CD Ciali em qualquer sistema operacional. Você pode instalar aqui no Linux, você pode instalar aqui no Mac com o M1, você pode instalar no Mac com arquitetura Intel e também no Windows. É só seguir o passo a passo aqui do sistema operacional que você está utilizando. Você vai utilizar aqui o binário, no caso do Linux, e aí mostra aqui como pegar com o curl e colocar na pasta bin você pode no Mac M1 também fazer aqui o mesmo processo, aqui com o Mac você pode utilizar o brio install e no Windows você tem aqui o PowerShell que você pode executar, de novo se você não estiver utilizando o Mac e estiver utilizando o Windows, eu recomendo que você utilize o WSL ou o ambiente Linux nativo.

**[01:07]** Então segue aqui o passo a passo de instalação. Eu no caso aqui, eu já tenho aqui Argo CDI. Aqui eu já estou com ele aqui instalado. Aqui, eu já estou com ele aqui instalado. E depois que eu faço a instalação, eu preciso conectar ao Argo CD, fazer a conexão com o Argo CD. E aí, para isso, o que eu vou fazer aqui? Eu vou pegar aqui o endereço do Argo CD, certo? Aqui, no caso, o IP, mas pode ser o domínio, pode ser localhost, se você estiver rodando local, enfim. Você vai pegar aqui o endereço e vai executar o comando argocd login, certo?

**[01:53]** Colocando aqui o endereço do servidor. E aí depois você precisa passar o username, que no nosso caso aqui é o admin. E também passar aqui o password, que vai ser a senha. E aí, para pegar a senha, no nosso caso aqui que é o admin, eu preciso pegar lá no secret, como eu fiz antes nas primeiras aulas. Eu vou colocar o comando aí também para você utilizar, mas é o mesmo comando dos primeiros capítulos então eu pego aqui ó o a minha senha cola aqui e executo ele vai fazer aqui autenticação ele fala que é uma conexão sem segurança que eu não tô trabalhando com certificado quer fazer quero ele vai lá e vai conectar para mim ela ele conectou com o argo cd e aí para testar vamos fazer o seguinte ó eu vou executar aqui argo cd cluster list para listar os clusters que eu tenho configurado beleza aqui ó eu tenho aqui só um que é o que eu tô utilizando beleza tá aqui é instalado e conectado o ar você disse a like com o meu argo cd agora as próximas aulas eu vou te mostrar aqui

---

← [Introdução](../m06-argocd-cli/dp18-m06-a01-introducao.md) · [Comandos](../m06-argocd-cli/dp18-m06-a03-comandos.md) →
