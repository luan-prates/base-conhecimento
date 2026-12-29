---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Blue-Green e Canary Deployments com Argo Rollouts"
aula: 3
titulo: "Blue-Green"
duracao: "12:23"
status: transcrita
conteudo_id: 1148
video_id: "1ddca18f-d8cb-479f-82fe-4773af8f66e5"
temas: []
---

# Blue-Green

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Blue-Green e Canary Deployments com Argo Rollouts](dp18-m10-blue-green-e-canary-deployments-com.md)

← [Instalação](../m10-blue-green-e-canary-deployments-com/dp18-m10-a02-instalacao.md) · [Rollouts Dashboard](../m10-blue-green-e-canary-deployments-com/dp18-m10-a04-rollouts-dashboard.md) →

## Transcrição

**[00:00]** Agora que vão começar aqui as diferenças. Eu vou definir aqui também, no mesmo nível do template, porque ele não pode estar dentro do pod, certo? Eu vou definir aqui o strategy, que é a estratégia de deploy, certo? E aí eu vou botar aqui o blue-green, certo? Dessa forma aqui. Dentro da estratégia de blue-Green, eu tenho que definir aqui, primeiro, o Active Service. Certo? E aí eu vou pegar aqui o mesmo nome do service que eu coloquei aqui para ser o Active Service. Eu vou definir também aqui o Preview Service. E aí aqui a mesma coisa. service e aí aqui a mesma coisa vai ser o meu service para acessar os novos pods da nova versão opa, aqui e agora tem um outro ponto eu posso definir aqui ele com o auto promotion enable certo? o que que é esse auto promotion enable quando eu coloco aqui como Enable. Certo? O que é esse Auto Promotion Enable?

**[01:07]** Quando eu coloco aqui como verdadeiro. O Auto Promotion. Ele entende. Que eu quero fazer a promoção. Dessa minha nova versão. Automaticamente. Ou seja. Está no ar. Está tudo funcionando. Ele vai lá. E vai fazer ali a troca. Vai fazer o change ali da versão. Eu normalmente não coloco ele assim, dessa forma, com o Auto Promotion habilitado. Então eu coloco aqui o falso. Mas caso você queira colocar, não tem problema. Eu gosto de testar, validar antes e para poder fazer ali a execução e realmente promover. Uma outra coisa que você pode fazer quando o Auto Promotion está habilitado é definir aqui o Auto Promotion Seconds.

**[01:53]** Ele dá um tempo aqui para fazer a auto promoção, para ele promover a minha nova versão. E um outro ponto também que você pode fazer é a regra de ready. Quanto tempo o meu pod tem que estar como ready para poder ser considerado estável. Você pode colocar aqui no min ready seconds. Então isso aqui já ajuda, porque aí Você pode colocar aqui no Min Ready Seconds. Então isso aqui já ajuda. Porque aí se está ali rodando. Aí tem 10 segundos. O pod quebrou. Deu algum problema. Ele ainda não estava em Ready. Então ele não passou esse tempo mínimo. Então você consegue garantir uma certa estabilidade.

**[02:40]** Aqui com o Min Ready Seconds. E aqui o Auto Promotion Seconds também, mas eu gosto de botar como falso aqui e por conta de ter essa segurança maior e conseguir garantir que está estabilizado aqui por padrão é zero certo? Aqui você pode colocar o tempo que você quiser, o padrão aqui também é zero e vai lá tá funcionando aí vai lá e troca e aqui eu também posso botar o scale down delay seconds que que é esse cara aqui esse scale down delay seconds ele define quanto tempo né eu vou dar Para deletar a minha versão Antiga, essa versão Aqui, a Blue A primeira versão, e aí eu posso Colocar aqui, sei lá, vai Vou botar aqui 60 segundos Certo? Fabrício, é só isso?

**[03:39]** É só isso, basicamente A estrutura aqui é a mesma Do deployment, claro que vai mudar Aqui o API version e o rollout, o kind. E aqui, no caso, tem essas alterações em relação à estratégia. E aí agora a gente pode ver aqui, kubectl apply-f blue-green, executo, e aí vamos ver ele aqui fazendo a criação. Criou tudo. Ok. Cube CTL. Get all. E aí a gente vai ver aqui. Tudo criado. Eu tenho aqui o meu pod. Criado aqui as quatro réplicas. Eu tenho aqui os meus surfaces. E eu tenho aqui o réplica set.

**[04:24]** Você vê que o répl replica 7 está criado. Ele não mostra aqui por padrão o rollout. Por quê? Porque ele é o rollout, não é o deployment. Então, eu posso vir aqui. Cube CTL. Get. Aí eu posso colocar tudo. Pode. Replica 7. Poderia ter colocado RS. Service. E aqui o rollout. Certo? E aí ele vai mostrar aqui para mim ele mostra aqui o rollout você vê que a informação é bem parecida na com o deployment e eu consigo aqui ver todo o resto aqui que o réptil cassete vai gerenciar e aqui eu tenho os meus load balancer e aí aqui ó eu tenho o web color active abrir aqui certo E aí aqui a gente vai ter acesso a aplicação aqui ó a minha aplicação Blue certo E aí se eu ver aqui agora no preview Vamos ver o que tem. Vamos lá. Executo.

**[05:25]** E olha lá. Ele fica ali processando. E tem aqui a minha aplicação. Por que ele tem aqui a minha aplicação? Porque é a única aplicação que eu tenho. Eu só tenho essa versão nesse momento. Então ele vai mostrar aqui os dois. Então agora a gente vai fazer o seguinte. Vamos trocar aqui a versão da aplicação. Vamos pegar aqui e vamos botar o green. Certo? E aí, ok. Vamos agora aplicar aqui de novo. Eu vou trocar a versão. Ele vai configurar. E aí vamos ver o que vai acontecer aqui. Get pod, replica set replica set service rollout eu executo e olha só que interessante ele tem aqui agora oito pós lembra que eu falei que eu consumo mais recurso porque cara agora eu tenho aqui ao invés de quatro podes eu tenho oito que eu tenho da versão antiga e tenho da versão nova eu Eu tenho aqui os dois replicas sets ativos.

**[06:26]** Você lembra que no deployment ele vai fazendo ali a transição. E aí chega um momento que um fica desativado. Aqui o service não mudou. E aqui eu tenho o desired. O que são oito. Porque eu tenho aqui as duas versões. Os atualizados que são quatro. E disponíveis quatro. Se a gente vir aqui agora, vamos atualizar aqui a aplicação, o service active, que é o que está ativo, é aqui o blue, e está mostrando aqui a página com fundo azul, porque eu ainda não fiz o chaveamento. Se eu vir aqui agora, lá ele tá com o Green então qualquer teste qualquer validação que eu queira fazer eu vou fazer aqui na nossa nova versão quando eu quiser testar o que tá atualmente eu vou vir aqui certo tem como também eu visualizar aqui as informações utilizando o plugin do kubectl então aqui o kubectl argo é rollout get rollout web color executa aqui ó e ele vai me dar todas as informações deixa eu limpar aqui ficar melhor certo aqui ó ele vai me mostrando todas as informações deixa eu limpar aqui ficar melhor certo aqui ó ele vai me mostrando todas as informações em bota aqui ó o nome webcolor nem me Space o status está pausado porque eu ainda não fiz ali a troca a mensagem aqui a o strategy as imagens que estão sendo utilizadas, inclusive ele mostra aqui, ó, o stable, qual que tá ativo, e aqui o preview, certo?

**[08:08]** E eu tenho aqui também as réplicas que estão nesse momento, e aqui ele me mostra, né, o status de cada uma dessas réplicas dos meus pods, a revisão 2 e a revisão 1, certo? Então, tanto que aqui o que tá verde, na verdade, é a imagem azul e o que está verde é a nova versão, o que está com fundo verde. Beleza? Então, eu consigo visualizar dessa forma. Agora, como é que eu faço para fazer o chaveamento? Se eu colocar aqui o Auto Promotion Enable, ele já teria feito. Seria automático. Ele ia lá e ia fazer sem problema nenhum. Mas aqui eu coloquei para eu fazer todo esse processo.

**[08:54]** E como é que eu vou fazer? Utilizando aqui o kubectl, argo, rollout, promote, web, color. Ou seja, eu estou falando, promove aí essa versão pode atualizar e aí eu vou fazer o seguinte eu vou botar aqui na o comando o watch onde a gente usando aqui o cubi CTR Argo é rolaute get rolaute web cola e aí a gente vai ver todo o processo acontecendo eu executo a lá e promoveu E aí, se eu vir aqui, olha lá, ele vai começar a fazer o processo, olha lá.

**[09:46]** Ele vai fazer o chaveamento. Então, aqui, olha, ele já chaveou, certo? E a gente vai ver aqui agora que aqui vai estar verde, certo? E aqui também vai estar verde. Por quê? Porque já é a nova versão, olha lá. Já foi imediato, né? E aqui, em algum momento, eu botei aqui um tempo para daqui qual foi o tempo que eu coloquei foi 60 segundos daqui a 60 segundos ele vai começar aqui a sair na versão antiga vai sair daqui na ele vai estar aqui com um timer contando. Está aqui, delay 18 segundos. Se a gente for olhando aqui, delay está em 8. Quando chegar aqui em 0, aí ele vai começar a matar. No caso, eu botei 60, mas pode ser mais, pode ser menos.

**[10:40]** Agora ele desativou aqui. E aí se eu olhar aqui agora, Cube CTL, GetPod get pode a lá eu só tenho aqui os quatro pode então é dessa forma que eu trabalho com o rollout para fazer aqui o buruinho agora se eu quiser fazer um rouback eu posso posso posso vir aqui ó cubctl Argo rollout andu webcaller webcaller e aí eu executo vamos ver o que que vai acontecer botar aqui ó get rollout webcaller Olha lá ele tá agora fazendo aqui o rollback. Só que aí, mesma coisa. Ele vai fazer aqui.

**[11:26]** Beleza. Se a gente olhar aqui. Olha lá. Ainda está com verde. Se eu olhar aqui. Aqui, olha. Ele trocou aqui para a minha página de teste. E se eu olhar aqui agora. Sim, ele foi para o delay aqui. 11 segundos. Provavelmente, quando eu rodar aqui de novo. Ele, olha lá. 11 segundos, provavelmente quando eu rodar aqui de novo, ele já foi, e aí eu estou com a versão agora 3, que na verdade é a versão anterior, então é dessa forma que eu trabalho aqui com o Argo Rollout, para utilizar aqui a estratégia de Bullring Deployment, lembrando, aqui eu tenho a vantagem de que eu consigo chavear muito rápido, você vê que assim que eu dei o promote ele chaveou, mas eu tenho aqui um alto consumo de recurso computacional, porque eu tô criando na verdade um outro ambiente, né? Eu tô criando ali os novos recursos para também rodar a minha nova versão da aplicação.

---

← [Instalação](../m10-blue-green-e-canary-deployments-com/dp18-m10-a02-instalacao.md) · [Rollouts Dashboard](../m10-blue-green-e-canary-deployments-com/dp18-m10-a04-rollouts-dashboard.md) →
