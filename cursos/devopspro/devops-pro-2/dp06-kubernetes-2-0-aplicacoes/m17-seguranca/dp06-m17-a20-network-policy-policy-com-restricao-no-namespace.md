---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 20
titulo: "Network Policy - Policy com restrição no namespace"
duracao: "08:06"
status: transcrita
conteudo_id: 871
video_id: "e99e77d9-f852-4874-a6f9-f70b34e61c44"
temas: []
---

# Network Policy - Policy com restrição no namespace

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [Network Policy - Policy Simples](../m17-seguranca/dp06-m17-a19-network-policy-policy-simples.md) · [Pesquisa de satisfação](../m18-pesquisa-de-satisfacao/dp06-m18-a01-pesquisa-de-satisfacao.md) →

## Transcrição

**[00:00]** Agora vamos trabalhar com um cenário aqui mais complexo. Se eu pegar aqui, deixa eu voltar aqui no nosso ambiente. Se eu pegar aqui, o mesmo Ubuntu curl aqui que eu estou utilizando, o mesmo pod que eu utilizei antes para acessar o Nginx. Se eu pegar aqui e executar o HTTP, opa, o curl aqui, deixa eu limpar aqui melhor. aqui, deixa eu limpar aqui melhor. Se eu executar aqui o call http://web.web-color.svc.cluster.local eu consigo acessar aqueles pods que estão sendo executados lá no meu namespace webcolor.

**[00:47]** Deixa eu até mostrar aqui, webcolor. Eu acabo conseguindo acessar eles por quê? Porque as regras de rede, quando eu tenho aqui a criação dos meus pods, a criação do meu ambiente, eu não tenho bloqueio a nível de rede em relação aos de nenhum space então por exemplo aqui eu acessar que esse serve web eu consigo acessar numa boa utilizando aqui né o domínio completo eu vou conseguir acessar a gente inclusive já fez aqui em aulas anteriores quando estava falando lá sobre serviço então eu agora eu quero bloquear isso aqui também é eu posso fazer isso utilizando aqui uma outra regra tá e aí eu vou criar aqui um web color policy diferente deixa eu deletar aqui o que eu acabei de fazer kub, Network Policy, que eu não vou utilizar agora o Nginx, eu vou fazer aqui baseado em Namespace.

**[01:51]** Então agora, ó, eu vou vir aqui e vou fazer aqui a criação de outra regra. Eu vou botar aqui, ó, baseado no Web, né, que é a nossa aplicação web colo só que agora eu vou botar o namespace web colo na que a gente vai pegar aqui o namespace um deixa eu botar aqui o namespace web colo e aqui eu vou seguir na o padrão app web que tá aqui no meu pode na web web e vou manter aqui a regra de ingress, certo? Mas tem um ponto aqui muito importante. Eu vou fazer agora diferente. Eu vou aplicar esse cara no meu namespace, certo?

**[02:37]** E vou aplicar aqui, ó, kubectl apply menos f network policy, né? Se eu vir aqui, ele vai funcionar, né? Se eu ou melhor, se eu vir aqui agora, ele não vai funcionar, lá, ele bloqueia, só que esse cara, eles estão agora em namespace separado, esse cara aqui, ele só vai funcionar se eu tiver no mesmo namespace, então se eu vir aqui, dá um ctrl c, dá um c, ele, e executar de novo, não vai funcionar, a não ser que eu faça o seguinte, eu execute aqui o mesmo comando, só agora né o namespace web traço cola executa aqui ele vai criar de novo e aí eu posso pegar aqui o mesmo comando executar aqui a ele funciona mas por Fabrício e se eu quiser dar o permissionamento né para ele acessar em outro namespace eu posso ter uma aplicação que tem um microserviço que tá sendo feita por uma equipe mas eu tenho que acessar de outro namespace porque esses microserviços precisam se comunicar é aí que entra na a seleção também baseado em namespace deixa eu sair desse cara e aí eu vou fazer o seguinte eu vou criar aqui um outro namespace eu vou criar aqui o namespace é com clou E aí deixa eu colocar aqui certo e aqui no meu namespace clou eu vou fazer o seguinte eu vou adicionar aqui também labels porque como eu tenho que trabalhar interagindo

**[04:25]** objetos a partir de labels o meu namespace ele tem que ter aqui labels também então bota aqui um env true certo e aí eu posso começar a fazer uma brincadeira diferente eu posso fazer aqui a liberação baseada no meu pod selector e também no namespace ou nos dois juntos combinados dessa forma aqui ó deixa eu pegar aqui e agora eu vou fazer o seguinte vou executar aqui o kubectl apply menos f deployment para ele criar aqui o namespace e agora eu vou executar aqui o mesmo cara, o mesmo pod, só que agora ao invés do webcola, eu vou executar aqui no call, executo, ele vai criar aqui, beleza?

**[05:12]** E aí, se eu executar aqui o http, ou melhor, o call, né? http://web.web-cola.svc.cluster.local Se eu executar aqui, ele vai se manter bloqueado. Então, o que eu vou fazer aqui? Eu vou limpar aqui. E agora, eu vou executar aqui uma alteração no meu network policy onde eu vou liberar baseado no match labels e também no namespace selector e aí aqui mesma coisa boto match labels e aí eu coloco aqui o env igual a cull e aí agora esse cara vai funcionar por quê? Porque eu alterei a regra para ele fazer baseado no match labels do pod e também do namespace então como ele agora tá no namespace cull e também tem a label ele vai funcionar então se eu vir aqui, funciona. Eu posso fazer aqui também, baseado no namespace.

**[06:27]** Apenas na seleção do namespace. Se eu vir aqui, deixa eu comentar aqui, e colocar um namespace selector. Dessa forma aqui. Ele também funciona. Eu posso inclusive, sair aqui, executar de novo, tirando aqui, essa label, certo? Executando aqui, ele vai criar. E se eu pegar aqui o comando de novo, ele vai lá e funciona. Ué, não funcionou. Deixa eu ver por quê. Estou aqui no call, beleza. Deixa eu ver aqui. Eu apliquei esse cara? Pode ser que eu não tenha aplicado, né? Provavelmente eu não apliquei. Deixa eu pegar aqui eu apliquei esse cara pode ser que eu não tenha aplicado né provavelmente eu não apliquei vou pegar aqui não apliquei né aí não funciona mas se eu aplicar lá ele vai lá e funciona então as regras de Ingress e de Egress eu posso fazer baseado na seleção do pod junto com a seleção do namespace ou assim separado. Você tem que ver que são seleções diferentes.

**[07:27]** Esse cara aqui, isso aqui é diferente certo? disso aqui. Quando eu coloco essa regra aqui eu estou falando que o pod ele precisa ter a label e estar nesse namespace. Quando eu coloco só o namespace ele precisa só estar no namespace e não precisa ter a label e estar nesse namespace. Quando eu coloco só o namespace, ele precisa só estar no namespace e não precisa ter aqui a label no pod. Ou eu posso ter também simplesmente aqui o podselector e aí aqui ele precisa estar no mesmo namespace. Existem essas regras aqui que são totalmente diferentes.

---

← [Network Policy - Policy Simples](../m17-seguranca/dp06-m17-a19-network-policy-policy-simples.md) · [Pesquisa de satisfação](../m18-pesquisa-de-satisfacao/dp06-m18-a01-pesquisa-de-satisfacao.md) →
