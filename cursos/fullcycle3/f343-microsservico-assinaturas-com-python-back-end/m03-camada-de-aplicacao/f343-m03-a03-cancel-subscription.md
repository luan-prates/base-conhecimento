---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Python (Back-end)"
modulo: "Camada de Aplicação"
aula: 3
titulo: "Cancel Subscription"
duracao: "04:46"
status: transcrita
conteudo_id: 15770
video_id: "727132fa-cbd8-4c37-b60c-6899cc0b9026"
temas: []
---

# Cancel Subscription

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Python (Back-end)](../f343-microsservico-assinaturas-com-python-back-end.md) › [Camada de Aplicação](f343-m03-camada-de-aplicacao.md)

← [Create User Account](../m03-camada-de-aplicacao/f343-m03-a02-create-user-account.md) · [Subscribe to Plan](../m03-camada-de-aplicacao/f343-m03-a04-subscribe-to-plan.md) →

## Transcrição

**[00:00]** Pessoal, vamos para mais um caso de uso aqui, muito simples, tá? Inclusive, eu já deixei todos eles aqui com nomezinho, para você ter uma ideia do que a gente vai trabalhar nas próximas aulas. E é o nosso Cancel Subscription, tá bom? Muito, muito simples mesmo. Então, vamos criar aqui. Class Cancel Subscription. Cancel Subscription. Mais difícil de escrever do que parece, tá bom? Use Case. Então, o que o Cancel Subscription mais difícil de escrever do que parece, tá bom? Use case. Então, o que o cancel subscription vai fazer? Ele basicamente vai buscar a nossa subscription, e eu acho que o Copilot está se adiantando aqui um pouquinho, mas ele basicamente vai buscar a subscription no banco. Se não encontrar, vai dar um erro falando, olha, não posso cancelar uma subscription que não existe, ou só uma subscription not found error, alguma coisa assim. E se encontrar, ele vai chamar o subscription.cancel, que a gente já implementou.

**[00:51]** Então, olha, é muito, muito simples, como sempre, ó. Def init. Não é o que eu quero. Init. Vai ter que ter o subscription repository, como sempre. E eu não estou adicionando antepagem agora, tá bom? Só porque eu não quero me preocupar muito com isso no momento. Esse alfa eu vou chamar só de repo, tá bom? Subscription repository, aqui eu vou chamar só de repository. Geralmente quando só tem um repository, eu prefiro chamar só de repository. Enfim, nome da encalatura fica a sua decisão. E aqui o execute está sugerindo que a gente utilize esse modelo, mas eu prefiro ser consistente e ter um input que vai ser o cancelSubscriptionInput. Ele retorna um cancelSubscriptionOutput. Então eu prefiro sempre ser consistente e a gente vai simplesmente fazer igual self.repo.find o getSubscription, findById como você achar melhor input.

**[01:50]** Nós vamos chamar de getById e depois futuramente a gente pode ter outros repositórios também vão ter o getById e a gente consegue definir uma interface comum entre eles. Inclusive é um dos motivos pelos quais às vezes eu prefiro não sair criando interface antes eu primeiro entender um pouco os meus casos de uso Entender mais ou menos o que eles estão usando ou não Para ver depois a abstração que a gente pode criar em cima deles O pessoal chama isso de Early Abstraction Quando você cedo demais começa a querer criar abstração para tudo Vou ter essa interface, vou ter isso, vou ter aquilo E no final de contas você termina vendo que na verdade não tem tantas interseções entre as coisas que estão sendo utilizadas, tá bom? Então, vou deixar por enquanto sem a tipagem, sem a interface, mas eu acredito que um getById é algo bem comum em qualquer repositório.

**[02:35]** Então, input.subscriptionId, né? Que é o ID da assinatura que eu estou querendo cancelar. E como sempre, e not subscription, raise subscription not found error, aí você pode colocar uma mensagem aqui, a sua escolha, não foi não foi possível cancelar porque isso aconteceu e o subscription not find error eu vou ter que criar, né? Em exceptions, class, class, subscription not found error, errada de exception, e dá um pass aqui. Beleza. Vou importar. Maravilha. E caso encontre, subscription.cancel, que vai fazer uma mutação na nossa subscription. Vamos lá ver o método cancel.

**[03:31]** Olha só. self.status igual a subscription status ponto cancel, beleza? Então, acabei de alterar o status dela para cancelada e por fim a gente salva a nossa subscription. Inclusive, esse caso de uso aqui é tão simples que eu acredito que a gente nem precise de um retorno, tá bom? Tem gente que gosta de criar aquele non-outputs,-use case output, esqueci o nome disso, eu acho um exagero, eu prefiro, exagero não, né? Eu acho que tem tem momentos pra isso, mas dada a simplicidade desse sistema, eu acho que aqui seria um pouco de exagero e a gente só precisa criar o nosso cancel, subscription, input, queda de base model e aqui vai ter subscription ID, subscription, às vezes se mistura o copilot com o autocomplete da IDE e nenhum dos dois acerta, ou eles se misturam e vem tudo errado. Import base model do Pydentic, base model, e com isso a gente tem o nosso cancel subscription, perfeito. E eu deixo para vocês inclusive agora, chega eu tô aqui digitando demais, eu deixo para vocês o dever de casa de escrever um teste para esse cara aqui, tá bom?

**[04:28]** Vai ser um teste super simples, parecido com os outros que a gente fez. Então, vai lá só para não ficar só assistindo, assistindo, assistindo. Acho que é bom você colocar a mão na massa, ou faz o checkout do código, ou então, simplesmente escreve aí, pode pegar só esse caso de uso aqui e escreve o teste para ele.

---

← [Create User Account](../m03-camada-de-aplicacao/f343-m03-a02-create-user-account.md) · [Subscribe to Plan](../m03-camada-de-aplicacao/f343-m03-a04-subscribe-to-plan.md) →
