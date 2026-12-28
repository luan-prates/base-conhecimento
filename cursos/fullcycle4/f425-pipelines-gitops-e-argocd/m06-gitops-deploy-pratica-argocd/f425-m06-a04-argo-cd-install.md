---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "GitOps Deploy Prática ArgoCD"
aula: 4
titulo: "Argo CD Install"
duracao: "02:37"
status: transcrita
conteudo_id: 18963
video_id: "89cd7850-203b-4d3a-b43f-421cdba59cc8"
temas: []
---

# Argo CD Install

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [GitOps Deploy Prática ArgoCD](f425-m06-gitops-deploy-pratica-argocd.md)

← [Argo CD Interface](../m06-gitops-deploy-pratica-argocd/f425-m06-a03-argo-cd-interface.md) · [Get Pods](../m06-gitops-deploy-pratica-argocd/f425-m06-a05-get-pods.md) →

## Transcrição

**[00:00]** Perfeito. Agora que o nosso cluster está rodando, o nosso cluster kind está rodando, a gente precisa criar o espaço de trabalho onde o Argo vai morar. A gente vai criar onde vai ser a casinha do nosso Argo CD dentro do nosso servidor kind. E o comando que a gente vai usar para isso é o kubectl create namespace Argo CD. E esse namespace cria um espaço lógico lá dentro do nosso cluster. que é onde o nosso Argo CD vai estar sendo executado. Bom, então a gente aplica esse comando. O namespace foi criado. Bom, e depois que a gente cria a nossa pasta lógica, o nosso diretório onde a gente quer que o nosso Argo CD seja executado, onde ele vai morar, a gente vai realmente criar o nosso Argo CD.

**[00:48]** Ou seja, a gente vai dar um comando aqui, onde ele vai realmente pegar as informações que ele tem lá do manifesto do Argo CD. e vai instalar todos os componentes que ele precisa para executar o Argo CD dentro desse nosso diretório. E aqui um ponto interessante. A ferramenta que é responsável por gerenciar e criar deploys de forma declarativa, também é instalada no ambiente dele de forma declarativa. Ou seja, a gente não precisa de um script aqui que vai executando linha por linha de comando. Não. Ele pega, dá um kubectl apply, A gente passa aqui como parâmetro o nosso namespace, que foi o que a gente acabou de criar, que é esse Argo CD, e também o arquivo de referência onde estão todos os componentes que a gente precisa que ele funcione.

**[01:40]** Ou seja, dentro aqui desse GitHub User Content, dentro dessa URL, ele tem declarado dentro dele todos os recursos e dependências que o Argo CD vai precisar. para executar aqui no nosso ambiente de trabalho. Bom, agora ele vai executar, está criando os projetos, criando as dependências e já executou. E aqui é um exemplo de como isso vai funcionar com as nossas apps. O Argo CD vai gerenciar e criar dessa forma, de forma declarativa, ou seja, aqui foi tudo criado para a gente poder utilizar o nosso Argo CD. E agora que o nosso Argo CD foi criado aqui no nosso cluster, agora que ele foi instalado, a gente vai voltar para os slides, porque eu vou explicar alguns recursos que são instalados com o Argo CD, algumas coisas de como ele funciona.

**[02:35]** Vamos lá para o slide?

---

← [Argo CD Interface](../m06-gitops-deploy-pratica-argocd/f425-m06-a03-argo-cd-interface.md) · [Get Pods](../m06-gitops-deploy-pratica-argocd/f425-m06-a05-get-pods.md) →
