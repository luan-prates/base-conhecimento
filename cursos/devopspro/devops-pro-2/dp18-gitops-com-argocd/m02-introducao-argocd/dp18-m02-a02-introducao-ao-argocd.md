---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Introdução ArgoCD"
aula: 2
titulo: "Introdução ao ArgoCD"
duracao: "06:03"
status: transcrita
conteudo_id: 1051
video_id: "6812d547-a2a7-45c2-938b-f6e7979f9b3f"
temas: []
---

# Introdução ao ArgoCD

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Introdução ArgoCD](dp18-m02-introducao-argocd.md)

← [Introdução](../m02-introducao-argocd/dp18-m02-a01-introducao.md) · [Arquitetura do ArgoCD](../m02-introducao-argocd/dp18-m02-a03-arquitetura-do-argocd.md) →

## Transcrição

**[00:00]** O que é o Argo CD? O Argo CD é uma ferramenta de agente de GitOps. Então, com o Argo CD, você vai poder implementar GitOps utilizando, aplicando aqueles quatro pilares que eu falei antes. Você vai ser capaz de declarar toda a sua infraestrutura e seus recursos em repositórios Git, e ele vai sincronizar periodicamente para verificar se o estado atual é o que bate com o que está declarado no repositório, garantindo a sua fonte única de verdade. Mas ele não faz só isso, ele tem diversos outros recursos que a gente vai falar aqui. O Argo CD, ele pertence ao projeto Argo. E aqui é o site do projeto Argo e ele mesmo define aqui no site como o Argo sendo um conjunto de ferramentas open source para a Kubernetes onde você consegue executar workflows, gerenciar clusters Kubernetes e aplicar GitOps da maneira correta.

**[01:05]** Então o Argo CD é uma das ferramentas que faz parte do projeto Argo. Você tem também aqui o Argo Workflows, o Argo CD, o Argo Rollouts e o Argo Events. A gente vai utilizar esses caras aqui em conjunto também e você vai ver que tem diversos recursos que você pode utilizar para garantir não só as boas práticas de GitOps, mas também garantir entregas eficientes no seu ambiente. O projeto Argo foi criado aqui pela Intuit, eu não conhecia esse projeto, né, essa empresa, mas é uma empresa, pelo que eu vi aqui, né, de finança global, né, uma empresa de tecnologia lá da área financeira, mas hoje o Argo, ele pertence à CNCF. Então, aqui, ó, ele é um projeto graduado na CNCF. Então, cara, é um projeto maduro, é um dos principais projetos hoje utiliz visualizar todo o processo de entrega e manutenção, verificação do Argo CD via interface web.

**[02:34]** Ah, Fabrício, mas só pela interface eu vou ficar clicando e tal? Não, você também tem ferramentas CLI que a gente vai utilizar aqui fora a utilização dos manifestos no Kubernetes, já que o Argo CD funciona dessa forma. Se você não sabe o que é CRD, Custom License Definition, tem lá no Kubernetes Aplicação. Confere que é importante você entender esse conceito para saber como as ferramentas que trabalham com Kubernetes agem.

**[03:21]** Além da interface web, ele funciona em qualquer cluster Kubernetes. Então, se você quer começar a estudar aqui o Argo CD, montar o seu laboratório, estudar aqui no nosso curso, na nossa formação, você pode utilizar qualquer cluster Kubernetes. Você pode utilizar local, com Kind, com K3D, você pode trabalhar com AKS, com EKS no seu ambiente on-premise, não tem problema. Qualquer cluster Kubernetes vai ser capaz de trabalhar com o Argo CD. E além disso, você pode utilizar o Argo CD para fazer o deploy, para aplicar GitOps nesse cluster Kubernetes que vai estar executando ele ou trabalhar com múltiplos clusters Kubernetes, tendo ali o Argo CD como um centralizador de deploy em múltiplos clusters Kubernetes e gerenciar todos eles.

**[04:13]** Além disso, eu tenho suporte a diversas formas de deploy e de uso no Kubernetes. A gente vai utilizar aqui arquivo de manifesto, arquivo YAML, que é o tradicional, mas eu posso utilizar com Helm, Customize, com JSONet. Cara, dá para utilizar as principais formas de declaração de deploy do Kubernetes. A gente vai trabalhar com todos eles aqui, na verdade. Os primeiros passos a gente vai utilizar YAML, depois eu vou mostrar para você como utilizar o Helm e o Customize também. Além disso, você consegue trabalhar de forma multi-tenancy. Então você consegue ter diversos clientes, diversas equipes, utilizando a mesma ferramenta. Você não precisa ter múltiplas instâncias do Argo CD para trabalhar com um cenário mais complexo, com diversos clientes e diversas pessoas na equipe.

**[05:08]** E além disso, eu posso trabalhar também com webhooks e customização de deploy. Eu consigo definir eventos que vão ser executados antes e depois do meu deploy. Então, por exemplo, você quer executar uma migration, você precisa executar uma alteração no banco de dados antes de fazer o meu deploy. Então, por exemplo, você quer executar uma migration. Você precisa executar uma alteração no banco de dados antes de fazer o seu deploy. Você pode fazer isso aqui com Argo CD, executando eventos anteriores, fazendo customização do seu processo de deploy. Beleza? Então, esse é o Argo CD. Foi a empresa que criou. Hoje ele faz parte da CNCF. Você entendeu os principais recursos do Argo CD, foi a empresa que criou, hoje faz parte da CNCF, você entendeu os principais recursos do Argo CD. Agora, quais são os componentes que formam o Argo CD? Como é que é a arquitetura? Como é que esse cara funciona?

**[05:55]** O que eu vou ter que instalar de componentes no Kubernetes? Vamos ver isso no próximo vídeo para falar sobre a arquitetura do Argo CD.

---

← [Introdução](../m02-introducao-argocd/dp18-m02-a01-introducao.md) · [Arquitetura do ArgoCD](../m02-introducao-argocd/dp18-m02-a03-arquitetura-do-argocd.md) →
