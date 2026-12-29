---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Gerenciamento de Sincronização"
aula: 6
titulo: "Opções de Sincronização"
duracao: "11:21"
status: transcrita
conteudo_id: 1103
video_id: "2efb4ad5-6165-4e13-ad40-dc997973bef7"
temas: []
---

# Opções de Sincronização

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Gerenciamento de Sincronização](dp18-m04-gerenciamento-de-sincronizacao.md)

← [Ignorando Parâmetros](../m04-gerenciamento-de-sincronizacao/dp18-m04-a05-ignorando-parametros.md) · [Alterando o Reconciliation Loop](../m04-gerenciamento-de-sincronizacao/dp18-m04-a07-alterando-o-reconciliation-loop.md) →

## Transcrição

**[00:00]** Bom, a gente já viu aqui muita coisa em relação à sincronização da nossa application, dos nossos recursos no Argo CD. Mas agora eu quero falar com você sobre algumas opções de sincronização que vão ajudar a refinar e ajustar o comportamento ainda mais. Então eu separei aqui alguns para mostrar para você agora. Então, eu vou compartilhar aqui a minha tela. E o primeiro deles é a validação dos nossos resources, dos nossos recursos, dos nossos manifestos. Por padrão, o ArgoCD vai validar se o que está declarado no manifesto é válido, se os campos estão corretos, se eu tenho ali a indentação correta e tudo mais.

**[00:47]** Mas eu posso desabilitar isso. E para isso eu vou adicionar aqui o sync options, certo? E eu tenho a primeira opção que é o validate. que é o var e date dessa forma aqui quando eu coloco o vale de como falso ele não vai validar os meus manifestos é como se eu tivesse executando o cubicetel e apply passando lá flag validate falso quando eu coloco aqui na verdadeiro ele vai validar então eu recomendo sempre você validar. Então, eu recomendo sempre você validar, porque acaba que você verifica se realmente está bem formatado. Então, se a gente executar aqui, kubectl apply menos f app.yaml executando aqui, ele configura já colocando a validação.

**[01:41]** Um outro ponto aqui muito importante, que cara, a gente passou aqui por alguns problemas alguns erros na hora de criar a nossa aplicação na hora de criar os nossos recursos utilizando a application foi a criação de nem Space por padrão quando eu eu vou criar os meus resources e eu defino aqui que eu preciso utilizar aqui um namespace, eu defino aqui um namespace junto com o meu server no cluster Kubernetes, que vai ser o meu cluster Kubernetes, por padrão ele não cria a namespace, o ArgoCG não vai criar a namespace, mas eu posso vir aqui e colocar, create namespace, bota aqui como verdadeiro e ele vai fazer isso para mim, inclusive vamos fazer um teste, vou vir aqui, kubectl delete, vou botar aqui delete, "-f app.yaml", e eu vou botar aqui, delete, menos f, app.yaml, e eu vou fazer o seguinte, eu vou executar aqui o kubectl, delete, namespace, deixa eu pegar aqui, webcolor, opa, webcolor, vou colocar aqui, ele vai demorar um pouquinho, eu vou cortar quando ele terminar aqui, aqui, beleza, ele vai demorar um pouquinho, eu vou cortar quando ele terminar aqui.

**[03:06]** Aqui, beleza, ele deletou o meu namespace. Se eu vir aqui no Argo CD, beleza, só tem aqui o application-calls. E agora eu vou fazer o seguinte, kubectl apply-f app.yaml. vai menos f f.e amo quando a gente não definiu aqui o create namespace Opa o create namespace ele dava erro porque não tinha o namespace tudo mais eu tinha que criar na mão agora eu vou aplicar aqui ela criou e agora ela vai funcionar de. Ele vai criar o namespace para mim. Então isso aqui ajuda muito. Principalmente quando você está trabalhando com vários namespaces. Finalmente a gente viu como resolver esse problema.

**[03:54]** Definindo aqui o Sync Options. Uma outra opção aqui de sincronização que você precisa definir corretamente. Principalmente quando a gente está trabalhando com vários recursos nas nossas applications é o prune propagation policy o prune ele é o que? é a exclusão dos objetos que não são mais referenciados na nossa application aqui no Argo CD quando eu retiro eles lá do meu arquivo do meu manifesto lá no repositório Git. E eu posso definir como vai ser feita a exclusão, a política de exclusão desses objetos. E aí eu vou definir. Deixa eu até colocar aqui. Vou botar aqui.

**[04:45]** Prune. Propagation Policy. Certo? E aí eu tenho três opções que eu posso colocar aqui. Eu tenho o foreground. Onde ele vai primeiro excluir os recursos filhos. Para depois excluir os pais, ou seja, ele vai começar pelo elemento lá da ponta, pelo recurso lá da ponta, e vai excluir até chegar no pai. Esse processo é mais lento, mas garante que todas as dependências, tudo que faz parte daquele objeto que não deveria mais existir vai ser realmente eliminado. Então eu posso colocar aqui foreground, certo?

**[05:34]** Deixa eu botar, faltou um N aqui, foreground. E aí eu salvo aqui. Deixa eu até executar aqui para a gente ver ele sendo aplicado. executar aqui para a gente ver ele sendo aplicado, beleza Beleza. eu posso ter também aqui uma outra opção que é o background significa o que? que o recurso pai ele vai ser excluído imediatamente, os recursos filhos vão ser excluídos depois é rápido, é a forma mais rápida de excluir os objetos, mas você pode ter problema ali na hora de excluir os seus recursos. Então, vou executar aqui, olha lá, beleza, configura, é uma opção válida. E eu posso colocar aqui também, né, o órfão. O órfão, ele não vai excluir os objetos filhos, ou seja, eu vou ter que excluir manualmente. Então quando você estiver trabalhando com o Prune, com a exclusão, utilizando aqui o Prune igual a verdadeiro, é importante você colocar aqui também o Prune Propagation Policy, certo?

**[06:40]** Normalmente eu utilizo o Fog Ground para garantir que tudo realmente vai ser excluído demora mais mas é a forma mais eficiente certo então normalmente utilizo esse ok eu tenho também aqui a opção na eu posso colocar aqui né o prune last não O que acontece aqui? Quando eu estou trabalhando com o meu prune automaticamente, quando eu coloco aqui o prune last, significa que os meus objetos, que não são mais referenciados aqui na minha application, eles só vão ser sincronizados depois que tudo é criado, depois de consolidar tudo.

**[07:30]** É a última coisa que eu vou fazer. Por isso, para o Unilast. Então, se eu colocar aqui verdadeiro, ele só vai começar a excluir depois que tudo for sincronizado. Quando eu coloco aqui como falso, ele já vai fazer aqui o processo logo de cara. Então está muito relacionado a objetos que vão ser substituídos. Então se você tiver ali um objeto que está sendo criado para depois eliminar o objeto que está ali sendo executado de forma corrente faz sentido você colocar aqui o prunilest para você não ter um downtime de recurso talvez, então dependendo do objeto e do que você está criando naquele momento faz sentido você colocar o prune a exclusão dos objetos órfãos depois ou antes da sincronização.

**[08:28]** Tem um outro cara que eu vou falar aqui para vocês, mas acaba que não faz tanta... Na prática não se utiliza tanto assim, que é o Respect Ignore Difference. Certo? Esse carinha aqui. O que esse cara aqui vai fazer? Ignore Difference, certo? Esse carinha aqui. O que esse cara aqui vai fazer? Quando eu coloco o Respect Ignore Difference, ele vai respeitar justamente o que a gente fez aqui na aula anterior. O Ignore Difference, ou seja, ele vai verificar aqui o ignore difference. Os campos que devem ser ignorados. E vai respeitar essas regras. Caso eu coloque aqui. Como false. Ele não vai respeitar essas regras.

**[09:16]** Então por que eu falei. Que ele não é tão utilizado. Porque cara. Se eu quero que ele respeite o ignore difference. Eu coloco. Se não quiser, cara, eu vou lá e tiro. Mas você pode utilizar, Sync, Only. O que esse cara aqui vai fazer? Quando você coloca ele como verdadeiro, os recursos, os objetos que vão ser aplicados, que vão ser alterados, são somente os que estão em Out of Sync.

**[10:06]** Ou seja, se eu tiver vários objetos e ele só vai consolidar, só vai aplicar as alterações no que estão realmente fora de sincronização. E quando você coloca aqui o falso, ele dá um Apply ali em tudo. Certo? Então, se você quiser otimizar a velocidade de alteração, você pode colocar aqui o apply out sync only como verdadeiro, vai ser muito mais rápido ali a alteração do seu estado, o apply do seu manifesto no Argo CD. Eu normalmente coloco aqui como falso para que ele aplique realmente tudo e ele consolide o estado do meu ambiente. você deve pensar na hora de trabalhar aqui com a sua application principalmente quando você tá trabalhando aqui com a forma automatizada você habilitou ali a sincronização automática certo então paga um pouquinho teste aqui as variações e ver como vai se comportar no seu ambiente

---

← [Ignorando Parâmetros](../m04-gerenciamento-de-sincronizacao/dp18-m04-a05-ignorando-parametros.md) · [Alterando o Reconciliation Loop](../m04-gerenciamento-de-sincronizacao/dp18-m04-a07-alterando-o-reconciliation-loop.md) →
