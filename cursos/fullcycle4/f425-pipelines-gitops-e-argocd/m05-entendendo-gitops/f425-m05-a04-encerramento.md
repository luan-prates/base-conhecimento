---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Entendendo GitOps"
aula: 4
titulo: "Encerramento"
duracao: "03:11"
status: transcrita
conteudo_id: 18959
video_id: "987d76bf-a49b-4fd0-bc5d-0754c2131067"
temas: []
---

# Encerramento

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Entendendo GitOps](f425-m05-entendendo-gitops.md)

← [Como Funciona?](../m05-entendendo-gitops/f425-m05-a03-como-funciona.md) · [Introdução](../m06-gitops-deploy-pratica-argocd/f425-m06-a01-introducao.md) →

## Transcrição

**[00:00]** E quais são as ferramentas que a gente consegue utilizar para implementar o GitOps? No mercado, as principais que a gente tem são algumas, mas aqui eu vou falar sobre o Argo CD, que é uma das principais do mercado, que é uma ferramenta declarativa de contínuos de livre com foco em Kubernetes. Ela tem uma interface gráfica intuitiva e roda dentro do nosso cluster, onde ela consegue monitorar o Git. E também garante o estado do cluster com o código. Porque como ela está monitorando o Git, e ela roda dentro do servidor, ela consegue garantir, o nosso agente consegue garantir essa integração. E garantir o nosso loop de reconciliação. Outra opção que a gente tem é o Flux CD.

**[00:47]** Ele é um... ele também o operador de que chops só que ele é focado em automação via linha de comando ele tem acesso a todas as vezes lá do kubernetes consegue acessar consegue consumir bem só que ele não tem uma interface gráfica mas é o principal corrente do arco -íris bom a gente também tem um terraform é utilizado né para provisionamento de infraestrutura onde a gente usa infraestrutura essa cold Mas ele também pode ser adaptado para fluxos de GitOps. A gente tem outras ferramentas no mercado também, como GitLab, CICG, Jenks. São outras opções que a gente tem como destaque. Mas aqui no nosso curso, a gente vai utilizar o Arco CD. Porque ele tem uma interface gráfica que facilita a visualização para a gente.

**[01:37]** A gente vai conseguir acessar, ver os pods rodando. de todo o nosso fluxo do nosso cluster, também é o mais popular no mercado e ele também ajuda na depuração, por ter uma interface gráfica, o debug dele, quando tem algum erro em alguma pod, em algum ponto do nosso cluster, ele exibe ali na nossa tela. Essas vão ser as ferramentas que a gente vai utilizar nos próximos módulos. Bom, o que a gente aprendeu nessa aula, nesse módulo? A gente entendeu o que é o GitOps, a gente aprendeu... o que é o estado declarativo, a gente entendeu os quatro princípios do que é o GitOps, o que permeia, o que faz ele ser tão consistente assim, a gente entendeu o que é reconciliação contínua, a gente também aprendeu que o GitOps dá mais poder, ou seja, a gente começa a garantir que aquilo que está no nosso repositório, aquilo que... está no nosso código fonte, aquilo que está sendo declarado, aquilo que a gente está construindo no workflow, automatizando, a gente garante que vai ter uma consistência em todos os ambientes.

**[02:46]** E se por acaso alguma coisa acontecer no nosso servidor, ele volta para o estado original a partir do Git. Bom, e a gente também viu algumas ferramentas do mercado que aplicam esses princípios do GitOps. E é isso. Agora... a gente vai entrar nos próximos modos, a gente vai colocar todo esse conhecimento, tudo aquilo que a gente entendeu do que é o GitOps na prática.

---

← [Como Funciona?](../m05-entendendo-gitops/f425-m05-a03-como-funciona.md) · [Introdução](../m06-gitops-deploy-pratica-argocd/f425-m06-a01-introducao.md) →
