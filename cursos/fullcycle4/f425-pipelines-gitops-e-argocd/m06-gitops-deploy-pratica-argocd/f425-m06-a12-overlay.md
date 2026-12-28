---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "GitOps Deploy Prática ArgoCD"
aula: 12
titulo: "Overlay"
duracao: "04:24"
status: transcrita
conteudo_id: 18971
video_id: "6bbbe9c0-e7ab-4908-bbda-9cfa2e026008"
temas: []
---

# Overlay

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [GitOps Deploy Prática ArgoCD](f425-m06-gitops-deploy-pratica-argocd.md)

← [Kustomize](../m06-gitops-deploy-pratica-argocd/f425-m06-a11-kustomize.md) · [Demo Kustomization](../m06-gitops-deploy-pratica-argocd/f425-m06-a13-demo-kustomization.md) →

## Transcrição

**[00:00]** Agora que a gente já entendeu as configurações que a gente vai fazer, a gente vai lá nos nossos arquivos de configuração e vamos começar a fazer essas modificações para que a gente possa ver na prática isso acontecendo aqui no nosso ambiente local. Mais uma vez, partiu para a parte prática. E agora, como que é a configuração de um ambiente específico? Bom, aqui para um ambiente específico a gente tem três novas estruturas, três blocos. De parâmetros que a gente tem que informar. Bom, o primeiro bloco é o Resources. Esse bloco é responsável por a gente informar para o nosso Customization de produção, aqui no caso, qual que é a referência dele, qual que é a base, onde ele vai buscar os arquivos.

**[00:47]** E o primeiro deles é o Resources. Bom, esse Resources tem a função de referenciar para a gente... onde ele vai recuperar os arquivos de base, ou seja, quais são os arquivos que ele vai ter de referência para criar toda a estrutura do seu ambiente. Ou seja, todas as informações que vão ter, que independe do ambiente, vão permanecer as mesmas. A próxima seção é a seção de réplicas, que a gente vai adicionar aqui. Nessa seção, a gente vai aumentar de 2 para 4 pods dentro do nosso ambiente de produção. Aqui a gente começa a fazer as configurações específicas que a gente tem para cada ambiente. Outro ponto também que a gente vai ter aqui, a gente vai dar uma informação de qual é a tag, qual que é a versão da imagem que a gente está utilizando. Bom, e outro ponto também que a gente vai colocar aqui diferente é a parte de images.

**[01:45]** Ou seja, aqui a gente não pode deixar aquela versão latest. Por quê? Se a gente deixa a versão latest, o nosso arquivo no kit de configuração, ele nunca vai ser alterado. Logo, se teve alguma alteração, alguma inclusão de novas features, se a nossa imagem do Docker foi atualizada e gerou uma nova versão, a gente não vai saber. Por quê? Porque ele vai estar usando a versão latest. Ou seja, mesmo que o nosso código seja atualizado, toda a pipeline seja executada, e aqui, como ele vai estar com uma função latest, ele não vai modificar, ou seja, ele não vai acessar lá o kit, pegar a nova versão da imagem e atualizar, porque ele entende que não foi modificado, não mudou o ambiente, não mudou o nosso repositório kit. E aí, como não foi alterado, não precisa ser replicado no nosso cluster.

**[02:43]** Outro ponto de configuração que a gente também vai precisar fazer aqui, vai ser o nosso arquivo de application, nas nossas configurações do Argo, porque lá, a gente estava apontando direto para a pasta Manifests. Só que agora a gente vai apontar para o arquivo que a gente quer que ele aplique no nosso ambiente. Bom, e agora que a gente está utilizando um novo recurso, que a gente está utilizando uma nova Forma de recuperar as configurações do nosso cluster, A gente precisa também informar isso para o nosso Argo. E para modificar isso, A gente vai acessar lá o nosso arquivo application e A gente vai mudar o nosso parâmetro path, Onde a gente vai apontar para qual ambiente a gente quer que ele utilize. Ou seja, A gente vai apontar lá, em vez de estar apontado para a pasta manifest, A gente vai colocar aqui a referência do overlays para a produção, ou seja, Para o arquivo que a gente quer que seja a referência que tenha as informações.

**[03:49]** Lá que a gente quer aplicar no nosso cluster. E aqui um ponto interessante. Quando a gente modifica o nosso arquivo application, O Argo já se resolve sozinho. Ou seja, A interface gráfica nossa que a gente vai ver. Ela sincroniza com o overlay. Então ele já vai entender que ele está utilizando customize, Que não é a configuração antiga, E vai se adaptar, Para a nova configuração e também subindo as portas da forma que a gente quer.

---

← [Kustomize](../m06-gitops-deploy-pratica-argocd/f425-m06-a11-kustomize.md) · [Demo Kustomization](../m06-gitops-deploy-pratica-argocd/f425-m06-a13-demo-kustomization.md) →
