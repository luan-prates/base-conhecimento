---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Segurança e Controle em Argo CD"
aula: 1
titulo: "Introdução"
duracao: "05:45"
status: transcrita
conteudo_id: 1131
video_id: "c8a3297d-dc93-4295-a82e-895517d6f30b"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Segurança e Controle em Argo CD](dp18-m07-seguranca-e-controle-em-argo-cd.md)

← [Comandos](../m06-argocd-cli/dp18-m06-a03-comandos.md) · [Gerenciamento de Usuários no ArgoCD](../m07-seguranca-e-controle-em-argo-cd/dp18-m07-a02-gerenciamento-de-usuarios-no-argocd.md) →

## Transcrição

**[00:00]** Fala aí, beleza? Seja bem-vindo, seja bem-vinda a mais esse capítulo aqui do nosso curso de GitOps com Argo CD. Esse capítulo aqui é importantíssimo para você utilizar o Argo CD de forma eficiente, de forma profissional e se destacar na área de DevOps e de Cloud. Por quê? Porque esse capítulo aqui é dedicado à segurança e não tem nada mais preocupante hoje em dia do que segurança quando a gente trabalha e define o nosso ambiente e as nossas aplicações, quando a gente coloca tudo para rodar, porque qualquer vulnerabilidade abre uma brecha para acontecer diversos problemas. Eu tenho certeza que você já passou por algum problema relacionado à segurança.

**[00:48]** E aqui eu vou falar alguns elementos chaves que a gente está fazendo aqui nas nossas aulas, que por enquanto está tudo bem, a gente está aqui no ambiente de estudo, mas que abrem diversas brechas para a segurança. Primeiro, nós até agora vimos como utilizar o Argo CD, autenticar, criar as applications, project e tudo mais, só que nós utilizamos tudo o usuário admin, certo? Que é o usuário administrador, que tem a capacidade de fazer qualquer alteração ali no seu ambiente Argo CD. E isso não é uma boa prática. Outro ponto muito importante. Vamos imaginar agora, eu estou trabalhando com você. Você criou o Argo CD, está criando suas applications, beleza?

**[01:38]** E agora eu estou trabalhando com você. E eu quero ver o Argo CD, quero trabalhar com ele também, manipular, quero acessar as informações. Como é que você faria aí para me passar o acesso? Provavelmente você ia pegar o usuário admin, a senha que você está utilizando e ia passar para mim para eu utilizar. E isso é também uma brecha de segurança. Além de estar utilizando o usuário admin, que é o usuário administrador, que pode fazer qualquer coisa, está tendo aí também o compartilhamento de usuários. Você está passando para mim um usuário que você também utiliza e aí a gente acaba perdendo o controle com isso. Certo? Outro ponto muito importante. Até agora, nós utilizamos aqui só repositórios públicos na web color e outros que nós utilizamos aqui até agora todos são repositórios públicos e a gente sabe que quando a gente trabalha em empresas quando a gente tem aí a preocupação com segurança nós não vamos utilizar os repositórios de forma pública.

**[02:46]** Eles vão ser privados e você só vai conseguir acessar se você tiver as credenciais de acesso. Então, esse capítulo é exatamente dedicado a isso. A ensinar você como criar usuários dentro do Argo CD para poder criar usuários para cada um que for utilizar o Argo CD e também dar as permissões adequadas utilizando o recurso de RBAC e também como trabalhar com repositórios privados de maneira correta utilizando as credenciais de acesso então tem muita coisa para a gente ver aqui. E o ambiente que nós vamos utilizar vai ser o mesmo dos capítulos anteriores. Aquele repositório WebColor, com o WebColor rodando, o review de filmes também e o cluster Kubernetes. Então, só para você ver aqui, eu vou compartilhar aqui a minha tela e você vai ver aqui, Kub, kubectl, get nodes, eu tenho aqui o cluster kubernetes, que no caso está rodando no ambiente Azure, certo?

**[03:53]** E aqui eu tenho também o Argo CD, né, rodando ali no namespace Argo CD. Vamos ver ali, ó, está lá, beleza, aqui, ó, Argo CD, tem aqui tudo rodando. E aqui no caso. Eu tenho essas applications aqui que eu estou utilizando. O app Color. O app Web. E o Project. Exemplo Project. Que a gente fez na aula anterior. Só para te ajudar aqui também. Para que você não precise rever ali o capítulo anterior para criar o ambiente, esses manifestos aqui, o AppColor, o AppColor Web e o Project, eu vou deixar disponível aqui embaixo.

**[04:40]** Então você vai utilizar o repositório que utilizou na aula anterior e vai utilizar aqui esses mesmos manifestos. Também é importante você colocar aqui o seu repositório, botar aqui tudo direitinho com as suas informações, tanto na application quanto no project. Mas o objetivo é ter aqui esse ambiente com o webcaller rodando, o review de filmes rodando e aí a gente vai ver como trabalhar aqui com as permissões utilizando esse exemplo fechado então tem muita coisa para ver aqui nesse capítulo é importantíssimo você se dedicar aqui porque segurança é algo fundamental que vai fazer você se destacar se Se você se preocupa com segurança, não importa se é desenvolvendo, criando o seu ambiente em cloud, você vai se destacar porque você sabe trabalhar com as melhores práticas do mercado e com a ferramenta da maneira correta.

**[05:37]** Então, se dedica, assiste e revisa depois tudo o que você vai ver nesse capítulo. Beleza? Então, vamos lá!

---

← [Comandos](../m06-argocd-cli/dp18-m06-a03-comandos.md) · [Gerenciamento de Usuários no ArgoCD](../m07-seguranca-e-controle-em-argo-cd/dp18-m07-a02-gerenciamento-de-usuarios-no-argocd.md) →
