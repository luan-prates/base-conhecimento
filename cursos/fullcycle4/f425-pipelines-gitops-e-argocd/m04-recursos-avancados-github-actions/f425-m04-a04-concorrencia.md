---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Recursos Avançados Github Actions"
aula: 4
titulo: "Concorrência"
duracao: "03:41"
status: transcrita
conteudo_id: 18954
video_id: "ade874da-cd2c-485d-90a1-18de754203b8"
temas: []
---

# Concorrência

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Recursos Avançados Github Actions](f425-m04-recursos-avancados-github-actions.md)

← [Matriz](../m04-recursos-avancados-github-actions/f425-m04-a03-matriz.md) · [Segurança](../m04-recursos-avancados-github-actions/f425-m04-a05-seguranca.md) →

## Transcrição

**[00:02]** E outro conceito importante que a gente tem de otimização é o padrão concurrence, onde a gente dá a capacidade do nosso pipeline cancelar runs antigos. O que é esse concurrence? Então vamos imaginar o seguinte cenário para a gente entender esse conceito de concurrence, que é a capacidade de cancelar as execuções antigas ou runs antigos. Imagina que você está corrigindo lá uma alteração do nosso sistema, corrigindo um bug. E quando você está corrigindo o bug, você vai lá, verificou tudo que tinha e fez o commit. Só que logo depois que você fez o commit e o push das informações para o nosso servidor, a gente percebe que teve um arquivo de teste ou alguma parte da nossa alteração que não subiu.

**[00:56]** Então, a gente pega... escreve de novo e faz outro push logo depois daquele. E aí a gente percebe que também pode alterar alguma informação dentro do nosso... melhorar alguma coisa dentro do nosso código. E aí a gente disparou mais um push. Ou seja, a gente disparou três pushes seguidos dentro da mesma branch. Ou ainda, quando a gente tem mais de um programador desenvolvendo dentro do mesmo repositório. Quando todos disparam a mesma alteração, quando a gente recebe três alterações simultâneas dentro do repositório, a gente pode ter algum problema de código antigo ser sobrescrito em um código novo. Então vamos no nosso primeiro cenário, onde você está fazendo a sua correção, subiu.

**[01:47]** Aí no próximo commit a gente tem realmente o arquivo que faltava para aquela correção ser aplicada efetivamente. e a gente dispara ele no segundo commit. Porém, esse segundo commit acaba finalizando antes do primeiro. Quando ele é aplicado, todo o código que estava dentro dele é aplicado na nossa main, por exemplo, com o nosso contexto aqui da nossa aplicação. Porém, se o run antigo demora para ser executado, quando ele for aplicado, ele acaba sobrescrevendo a nossa alteração mais nova, ou seja, ele acaba quebrando o nosso código.

**[02:35]** Então, para não acontecer isso, a gente seta essa propriedade, concurrence, dentro do nosso arquivo de workflow, onde a gente define um grupo, ou seja, toda vez que a gente enviar uma informação, um push, que faz parte daquele grupo, Se tiver algum job já em execução, ele cancela o job e sobrescreve pelo novo push. Ou seja, ele mata a execução antiga para que essa execução antiga não possa demorar muito e acabar sobrescrevendo a nova e garante que apenas a nova vai ser aplicada dentro do nosso repositório. De um commit antigo que foi feito em pouco tempo de diferença com um commit novo, sobrescreva uma correção ou um Código que realmente está mais atualizado.

---

← [Matriz](../m04-recursos-avancados-github-actions/f425-m04-a03-matriz.md) · [Segurança](../m04-recursos-avancados-github-actions/f425-m04-a05-seguranca.md) →
