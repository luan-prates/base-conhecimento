---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Deploy do Kube-News"
aula: 3
titulo: "Criação do Cluster Kubernetes"
duracao: "02:31"
status: transcrita
conteudo_id: 689
video_id: "0fb50686-8fb7-4eab-857f-af3ebdb1079a"
temas: []
---

# Criação do Cluster Kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Deploy do Kube-News](dp06-m07-deploy-do-kube-news.md)

← [Criar a imagem da aplicação](../m07-deploy-do-kube-news/dp06-m07-a02-criar-a-imagem-da-aplicacao.md) · [Criação do Manifesto Kubernetes do Banco de Dados](../m07-deploy-do-kube-news/dp06-m07-a04-criacao-do-manifesto-kubernetes-do-banco-de-dados.md) →

## Transcrição

**[00:00]** Bom, agora um ponto muito importante aqui, né? Qual cluster Kubernetes a gente vai criar? Até agora aqui nas aulas, eu utilizei o K3D e, como eu sempre disse, cara, você pode utilizar aí qualquer cluster Kubernetes. Você pode utilizar o K3D, você pode utilizar o Kine, você pode utilizar a Nuvem, a KS, EKS, não tem problema nenhum. Certo? Não importa. Você tem que ter o cluster Kubernetes. O que vai mudar ali é o acesso você vai utilizar no de porte vai ter que fazer o porte mais vai ter que criar aí o sexo do tipo ou de bala ser até aqui é tudo bem tá mas agora eu vou fazer o seguinte eu nesse momento eu vou criar aqui localmente o nosso Cluster Kubernetes e depois eu vou executar no ambiente de nuvem agora só para ficar diferente eu vou utilizar aqui o kind não vou utilizar o K3D não certo então aqui no caso eu tenho o kind instalado na você pode utilizar aí qual você quiser e eu vou utilizar aqui um arquivo de configuração para criar aqui o cluster kubernetes certo no caso aqui deixa eu abrir o vs code deixa eu pegar aqui o arquivo de configuração que eu vou utilizar eu vou colocar esse arquivo aí embaixo também junto com o conteúdo aqui da plataforma, deixa eu botar aqui, kind config.yml, certo?

**[01:30]** E vou colar aqui, mas estou fazendo um port bind com a porta 30.000, utilizando aqui um cluster com alta disponibilidade, um cenário que eu fiz também com o K3D. Então, agora eu vou criar aqui o cluster com o comando kind cluster create. Vou utilizar aqui o name meu cluster. Passar aqui o config, que vai ser kind config.emo. Executo. Opa! Kind... Ah, não! Puts, eu falei que a gente confunde sempre o kind com o k3d é kind create cluster, cluster create no k3d, isso acontece galera bota aí name meu cluster ok agora ele vai criar aqui o cluster kubernetes mim. E aí, assim que terminar, a gente passa para a etapa de criar o manifesto, tanto do banco de dados quanto da aplicação.

---

← [Criar a imagem da aplicação](../m07-deploy-do-kube-news/dp06-m07-a02-criar-a-imagem-da-aplicacao.md) · [Criação do Manifesto Kubernetes do Banco de Dados](../m07-deploy-do-kube-news/dp06-m07-a04-criacao-do-manifesto-kubernetes-do-banco-de-dados.md) →
