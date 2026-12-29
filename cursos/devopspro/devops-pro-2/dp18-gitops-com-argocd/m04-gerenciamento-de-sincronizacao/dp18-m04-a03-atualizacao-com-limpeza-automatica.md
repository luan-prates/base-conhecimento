---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Gerenciamento de Sincronização"
aula: 3
titulo: "Atualização com Limpeza Automática"
duracao: "09:34"
status: transcrita
conteudo_id: 1100
video_id: "4f35e644-718d-4855-b262-6f936af3369d"
temas: []
---

# Atualização com Limpeza Automática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Gerenciamento de Sincronização](dp18-m04-gerenciamento-de-sincronizacao.md)

← [Habilitando Sincronização Automática](../m04-gerenciamento-de-sincronizacao/dp18-m04-a02-habilitando-sincronizacao-automatica.md) · [Self-Healing](../m04-gerenciamento-de-sincronizacao/dp18-m04-a04-self-healing.md) →

## Transcrição

**[00:00]** Bom, a gente conseguiu aqui fazer a sincronização automática da nossa application. Qualquer alteração que eu faça aqui no repositório vai funcionar de boa. Depois daqueles três minutos, ele vai verificar o estado no repositório e vai aplicar no nosso ambiente. Mas tem um detalhe muito importante. Vamos fazer aqui um exemplo simples. Eu vou criar aqui um novo recurso. Vou copiar aqui o Load Balancer. E vou colar aqui criando um segundo... Load Balancer não, né? Um segundo service do tipo Load Balancer. E vou aplicar aqui, certo? Vou fazer o commit change. E o que vai acontecer? Se eu deixar aqui os 3 minutos Ele vai aplicar Ou se eu clicar aqui no refresh Ele vai criar esse service para mim Beleza, então eu criei mais um recurso Aqui na minha application Mais um objeto no Kubernetes Que ele vai gerenciar Mas, putz Eu tenho dois services aqui Apontando aqui para os mesmos pods Pô, mas putz, eu tenho dois services aqui, apontando aqui para os mesmos pods, não é isso que eu quero, eu quero acessar ali o meu service, vou deletar um desses services, beleza, como é que eu faço para deletar esse service, para deletar esse segundo que eu criei, é só vir aqui e deletar aqui no meu manifesto?

**[01:26]** Sim. Em teoria. Se eu deletar aqui. O que vai acontecer? O ArgoCid vai entender que esse objeto não existe mais. E vai eliminar. Então vamos fazer aqui um refresh. Beleza. Ver o que vai acontecer. E aconteceu exatamente isso. Ele foi lá. Criou aqui. Tinha criado aqui o objeto. E agora, olha só. Ele viu que deve ser excluído o objeto, mas não excluiu. Ele sinalizou aqui que está um Out of Sync. Aqui está aparecendo uma lixeirinha para mim. E se eu clicar aqui em Service, ele diz Out of Sync. para mim e se eu clicar aqui em service ele diz ó out of sync esse recurso aí não existe mais na no repositório né no source da aplicação e ele precisa ser deletado só que por padrão o argo CD ele não deleta esses objetos que não tem mais referência né eu tenho que ver aqui e fazer a exclusão manualmente.

**[02:25]** Aqui eu venho em Delete, pego aqui o nome do recurso, dou um OK, e aí sim ele vai fazer a exclusão. Mas eu posso fazer aqui duas configurações bem interessantes em relação a isso eu posso habilitar aqui além da sincronização na sincronização automática eu posso habilitar vindo aqui ou na interface ou no manifesto eu posso habilitar aqui ó o prune ressource o que que é o prune ressource o prune ressource quando ele está habilitado, ele elimina por padrão esses objetos, esses recursos que não tem mais referência lá no meu repositório.

**[03:12]** Não preciso mais fazer essa exclusão manualmente. Ah, Fabrício, então eu devo deixar habilitado, não deixo habilitado, o que eu devo fazer? Olha, depende de como você gerencia os seus recursos. Você tem que entender aqui o seguinte, cada escolha tem uma perda. Se você habilitar aqui o prune, se você deixar esse cara habilitado, caso alguém delete um recurso aqui no seu repositório sem querer, por engano, ele vai ser eliminado e aí você vai ter que colocar ele novamente para ser criado, certo? Então você tem esse problema, se algo for alterado e perder a referência no repositório, o objeto vai ser eliminado, mas você tem a vantagem que você não vai ficar com nenhum lixo, entre aspas, de recurso no cluster Kubernetes.

**[04:08]** Então, o que você deve fazer? Cara, depende de como vocês estão gerenciando os seus recursos. Eu, Fabrício, deixo o prune habilitado, mas eu sei que existe esse risco. Então, é importante você ter um gerenciamento aqui de pull request, validação do código, pipeline para fazer essa automação, para alterar o seu repositório. É importante você ter essa segurança. Então você pode habilitar aqui, deixa eu deixar ele desabilitado, ou você pode habilitar aqui ó no sim que pode se a gente pode colocar aqui ó o prune igual a verdadeiro certo seu ver aqui e atualizar e ele vai configurar E aí beleza ela ele já habilitou aqui também então agora se eu pegar aqui e adicionar opa, adicionar aqui fazendo certo, botando aqui para editar primeiro mas se eu vir aqui embaixo colocar aqui fazer um commit ele vai criar aqui ah, não alterei aqui o nome, faz certo que dá certo botar aqui o nome 2, vou fazer aqui o commit, e aí aqui eu faço o refresh, ele vai criar o recurso, e agora se eu deletar aqui, ele vai, deixa eu colocar aqui, aqui ele vai né deixa eu colocar aqui ele vai também agora deletar o objeto direto lá ele vem aqui no refresh ele dá um out of sync e deixa eu ver aqui ele tá ainda no processo de exclusão. Vamos lá.

**[06:07]** Ele ainda está no processo de sincronização. Beleza, atualizei. Ele excluiu automaticamente. Então, quando eu habilito o prune, ele vai excluir automaticamente o objeto que não tem referência. Se eu deixar o prune desabilitado, eu vou ter que ir manualmente fazer a sincronização. Ele vai ficar como out of sync aqui e eu vou ter que fazer a atualização a exclusão manualmente eu, como eu disse gosto de deixar habilitado para ter certeza que os recursos estão sendo excluídos, mas você corre esse risco também, e aí tem um outro recurso aqui que eu quero te mostrar que esse eu não uso muito não tá mas você pode querer utilizar e tá tudo certo se você quiser fazer. Imagina o seguinte, eu coloquei aqui a configuração para ele visualizar aqui esse repositório, o repositório no GitHub, e esse diretório.

**[07:07]** Então, qualquer recurso, qualquer manifesto que tiver aqui nesse diretório, ele vai fazer aqui a criação desses recursos. Ele vai pegar o manifesto e vai aplicar. Mas e se eu não tiver nada? Se eu não tiver nenhum manifesto aqui nesse diretório. Por padrão, o Argo CD não permite, caso não tenha nada, ele excluir os recursos. Ele não permite recursos vazios, mas você pode alterar isso vindo aqui tá na configuração do sync policy e colocar aqui ó allow empty certo colocar aqui ó allow empty igual a verdadeiro e aí aplicar aqui você vai ver que se eu vir aqui agora nesse diretório deixa eu abrir aqui no meu editor deixa ele ter deixa ele abrir aqui se eu vir aqui agora e vou botar aqui, ó, vazio. Se eu alterar aqui, se eu fizer aqui o commit e mandar um refresh aqui, olha só, ele vê que não tem mais nada e ele começa a deletar lá, ó, os meus objetos. Como eu disse, eu não utilizo muito esse recurso porque, cara,

**[08:47]** não faz tanto sentido, né? Permitir aqui vazio. Normalmente, você não vai ter ali um diretório com uma application vazia, sem nada. Mas, de novo, depende. Cada caso é um caso. O importante é você entender que dá pra você utilizar esse recurso. Então, se eu vir aqui, tirar o comentário, botar aqui populando novamente, certo? Se eu vir aqui e mandar fazer o commit e o push, refresh, ele vai lá e cria tudo de novo para mim. Então, de novo, não tem certo, não tem errado. O importante aqui é você entender esse recurso a mais.

---

← [Habilitando Sincronização Automática](../m04-gerenciamento-de-sincronizacao/dp18-m04-a02-habilitando-sincronizacao-automatica.md) · [Self-Healing](../m04-gerenciamento-de-sincronizacao/dp18-m04-a04-self-healing.md) →
