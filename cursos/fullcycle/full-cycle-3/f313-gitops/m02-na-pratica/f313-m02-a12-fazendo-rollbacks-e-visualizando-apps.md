---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "GitOps"
modulo: "Na prática"
aula: 12
titulo: "Fazendo RollBacks e visualizando Apps"
duracao: "04:57"
status: transcrita
conteudo_id: 9202
video_id: "770e3f2c-8b7e-4553-87ef-83eea863f062"
temas: []
---

# Fazendo RollBacks e visualizando Apps

[Full Cycle 3.0](../../00-full-cycle-3.md) › [GitOps](../f313-gitops.md) › [Na prática](f313-m02-na-pratica.md)

← [Fazendo deploy com ArgoCD](../m02-na-pratica/f313-m02-a11-fazendo-deploy-com-argocd.md) · [Últimas dicas](../m02-na-pratica/f313-m02-a13-ultimas-dicas.md) →

## Transcrição

**[00:00]** Galera, já deu para vocês perceberem aí que o Argo é uma ferramenta fantástica, principalmente se ele estiver na mão dos desenvolvedores, porque daí hoje em dia a gente vê tanta empresa criando, como se diz, um time de plataforma para ajudar a fazer os deploys e tudo mais, mas empresas médias, empresas pequenas, às vezes não tem toda uma infraestrutura dessas, e como que eu consigo rodar com o Kubernetes sem fazer com que os desenvolvedores fiquem relando em manifesto o tempo inteiro? Essa é uma solução muito fácil, aqui dentro a gente usa isso, obviamente a gente não é uma empresa, sei lá, com mercado livre, com um time de 300 pessoas para manter um time de plataforma, então o que a gente faz?

**[00:46]** Nós damos acesso ao Argo para os nossos devs, e os devs, eles fazem os deploys, cuidam dos deploys e tem tudo visual do que está rolando aqui, entendeu? Então isso facilita bastante as coisas. O Argo, ele tem algumas coisas bem interessantes que eu gostaria de pontuar aqui para você antes da gente finalizar esse módulo, que é o seguinte, olha só que interessante, vamos imaginar que eu subi essa versão e deu ruim, putz, tinha um erro mesmo, um bug aí que subiu junto, e eu quero voltar, perceba galera, se você está rodando com Kubernetes, o comando para você rodar é um kubernetes, rollout, etc, etc, agora se você tiver com Argo, o seu próprio dev, ele pode chegar aqui, ele consegue ver o histórico das versões, e ele pode olhar, esse aqui foi feito a 3 minutos atrás, esse aqui foi feito a 6 minutos atrás, esse aqui está com um bug, o que eu faço?

**[01:49]** Clico aqui, dou um rollback, ok, e ele já está voltando a versão aqui para mim. Obviamente, vai ficar out of sync, porque eu voltei uma versão, não está na última, mas eu consegui fazer um rollback aqui para mim. Então isso aí é uma das coisas interessantes, super importantes que você tem que estar ligado, então agora você consegue verificar. Uma outra coisa importantíssima é que se você clicar aqui no seu pod, você consegue ver o seu manifesto, e esse manifesto é um manifesto que está online, está vendo que está aqui como live manifest, eu posso esconder os campos gerenciados, daqui fica mais próximo ao que a gente subiu, legal?

**[02:38]** Outra coisa interessantíssima são os logs, às vezes a gente está precisando de pegar log nas nossas aplicações, uma forma rápida, se você não tiver um sistema decente de logs, o que eu recomendo que você tenha, mas você consegue pelo menos ver os logs do seu pod Kubernetes, então isso aí vai te ajudar para caramba, e você consegue ver todos os eventos que aconteceram aqui também, legal? Uma outra coisa que você vai perceber, eu já te dou de cara isso falado, é o seguinte, é muito bonito ver tudo isso aqui, mas o lance é o seguinte, aqui a gente tem aplicações grandes que usam config map, que usam disco, que usam secrets, que usam um monte de coisa, e conforme você vai fazendo um monte de deploy, vai tendo um monte de replica set, então vai ser algum momento que você vai considerar utilizar outras visualizações, onde você vê número de pods, quanto de memória, quanto de CPU está utilizando e está bem, ou você pode entender somente ver o fluxo de todas as suas aplicações do serviço indo para um pod, ou você pode ter a lista de todos os objetos que estão rolando aqui, então isso aqui para você vai ser extremamente muito comum.

**[04:01]** Uma outra coisa assim que é extremamente importante, eu utilizo, isso aqui é para quem já tem conhecimento um pouquinho a mais do Kubernetes, se o seu desenvolvedor não tiver, mas basicamente você vai em appdiff, você consegue ver a diferença do que está no ar com o que está com você agora, entendeu? E se você for olhar aqui, deixa eu olhar, ele mostra, você está com essa imagem e deveria estar com essa, entendeu? Então você consegue realmente ver a diferença de um manifesto para o outro, mostrando que é exatamente a versão da imagem que está diferente, o resto é tudo igual, tá? Esse aí é um ponto assim que não tem jeito, são pontos importantes, legal?

**[04:51]** Próximo vídeo eu vou dar mais algumas dicas do Argo aqui para você também, um abraço.

---

← [Fazendo deploy com ArgoCD](../m02-na-pratica/f313-m02-a11-fazendo-deploy-com-argocd.md) · [Últimas dicas](../m02-na-pratica/f313-m02-a13-ultimas-dicas.md) →
