---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Prática"
aula: 4
titulo: "Comandos de Rollout (desfazer atualização)"
duracao: "02:41"
status: transcrita
conteudo_id: 17815
video_id: "c471db78-1e58-463f-981a-74031ed3c417"
temas: []
---

# Comandos de Rollout (desfazer atualização)

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Prática](f423-m03-pratica.md)

← [Atualização versão da aplicação no K8S](../m03-pratica/f423-m03-a03-atualizacao-versao-da-aplicacao-no-k8s.md) · [Probes](../m03-pratica/f423-m03-a05-probes.md) →

## Transcrição

**[00:00]** Vou mostrar outros comandos também importantes de rollout, só para entender. Então, estou aqui escutando aqui o nosso pods, só para a gente ver como está ali. Agora vou dar um cubo CTL. Então, cubo CTL. Rollout, esse comando que você vai utilizar ele bastante. Então, rollout. Eu consigo ver o status do nosso deployment. Qual que é o nome do nosso deployment? Sempre eu vou copiar aqui para ficar bem claro. É isso daqui. Kubernetes Deployment. Beleza? Então aqui eu consigo ver o status. Olha só, veja que já finalizou. Então se eu for fazer, imagina, tem casos que você tem uma aplicação que tem 100 pods, é comum. Dependendo do tipo de cenário. Então você tem uma aplicação com 100 pods. Então quando você faz esse processo de atualização, que foi o que a gente fez na aula passada, ele demora a atualizar todos os pods.

**[00:50]** Então aqui você consegue saber se finalizou ou não. Então ele te dá esse retorno. Então através do CLI você sabe, olha, finalizou ou não. Não precisa ficar só olhando por aqui. Porque se tiver muitos pods, às vezes é só olhar por aqui e fica até difícil entender o que aconteceu. Beleza? Outra coisa interessante também, outro comando interessante, é esse daqui, ó. Que a gente pode ver o histórico. Então, um rollout. Agora, ao invés de ver o status, eu quero ver o histórico. Então, histórico. Tá aqui. Ele mostra o histórico de autorização. Tá aqui as versões. Está a versão 1, a versão 2. Eu não coloquei nenhuma causa, então ele coloca o nome, mas... tem todo o histórico aqui de atualizações que teve. Então isso aqui serve até mesmo para uma, entre aspas, auditoria. Beleza? Agora pensa o seguinte, a gente acabou de subir essa atualização e por qualquer motivo deu algum erro.

**[01:40]** Falou, olha, essa nova versão que você lançou, isso acontece, tem algum bug. Passou pelos testes, mas tem um bug. Tem que voltar à versão urgente. O que a gente faz? Eu simplesmente venho aqui, kubectl, rollout, aqui ao invés de colocar status all star, eu simplesmente coloco um undo. e ele vai desfazer a nossa última atualização. Então undo, olha lá, ele vai fazer o rollback, então veja, está criando um novo pod aqui, criando um novo pod e matando o antigo. Criando um novo pod, mato o antigo. Criando um novo pod, mato o antigo. Deixa eu ver se aqui caiu. Não caiu. Um milagre. Você atualiza aqui, olha, caiu sim. Faço o nosso port forward, veja que voltou à nossa versão antiga. Então, para mim voltar à versão, simplesmente faço um undo, ctrl, rollout, e passo o nome do nosso deployment.

**[02:30]** Ele vai desfazer nossa última atualização. Então isso aqui você consegue voltar uma versão e desfazer um eventual bug que você subiu para a produção.

---

← [Atualização versão da aplicação no K8S](../m03-pratica/f423-m03-a03-atualizacao-versao-da-aplicacao-no-k8s.md) · [Probes](../m03-pratica/f423-m03-a05-probes.md) →
