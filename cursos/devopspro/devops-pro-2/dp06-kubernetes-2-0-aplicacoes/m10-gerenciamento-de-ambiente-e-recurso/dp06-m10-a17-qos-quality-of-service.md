---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 17
titulo: "QoS - Quality of Service"
duracao: "07:17"
status: transcrita
conteudo_id: 742
video_id: "492253fe-e263-48fe-9ba2-397b50fd56c3"
temas: []
---

# QoS - Quality of Service

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Resources Request](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a16-resources-request.md) · [Limit Range - Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a18-limit-range-introducao.md) →

## Transcrição

**[00:00]** Bom, show de bola. Você entendeu então a importância do resource request para reservar o poder computacional para os seus pods e também o limit para limitar os recursos. Mas não é só isso. Combinar o resource request e o resource limit faz a gente definir para cada pod o QoS ou também chamado de Quality of Service. o QoS ou também chamado de Quality of Service é a importância de um pod dentro do meu nó para garantir que ele vai ser executado mesmo quando a gente entra lá no Node Pressure Eviction na onde quando eu começo a entrar naquele modo em que eu preciso despachar os meus pods. Você definindo o Quality of Service, você consegue definir a prioridade dessa exclusão. Eu tenho três tipos diferentes de Quality of Service.

**[00:55]** O primeiro é o garantido, o Guaranteed, é o meu inglês maravilhoso. E o que é o garantido? O garantido é o grau máximo de importância. Esse pod vai ser um dos últimos a serem eliminados no cluster Kubernetes. Quando você vai entrar nesse modo do seu nó, ele vai ser um dos pods que vão ter a prioridade máxima de execução e vão ser um dos últimos a serem eliminados. Deixa eu mostrar aqui para você agora, por exemplo, como é que está o nosso pod nesse momento, os nossos pods nesse exato momento. Se eu executar aqui, kubectl describe pod, se eu rodar aqui, deixa eu botar aqui mais pra cima o quality of service dele tá aqui, tá como bustable a gente vai falar sobre bustable depois, mas como é que eu faço pra fazer com que esse cara seja o garantido que ele tenha esse máximo de prioridade, pra você fazer com que o pod tenha esse esse qual chove service você precisa definir em todos os contêineres do seu pode o isso se request e o limite assim ó de forma equivalente eles dois precisam ter o mesmo valor então deixa eu até diminuir aqui o número de répteis voltar aqui pra um se eu fizer isso aqui ó executar o cubctl apply-f deployment eu vou alterar aqui e se eu olhar aqui get pod se eu pegar aqui agora o meu pod pode atual e verificar no describe, kubectl

**[02:45]** describe pode colocar aqui, o QoS, o quality of service dele é garantido, então dessa forma definindo os mesmos valores para request limit, eu faço com que ele tenha esse grau de importância máximo e ele vai ser um dos últimos a serem excluídos no caso de Node Pressure, certo? E eu tenho também, logo depois do Guaranteed, eu tenho também o Bustable. O Bustable ele tem um nível de importância médio, né? Ele não tem aí o mesmo nível de importância do Guaranteed, mas ele ainda é importante e ele vai ser eliminado só depois que eu tiver todos os best é forte na que é o grau mínimo e de importância quando todos eles foram eliminados aí vai começar aí o bus tabu pra fazer o que meu quarto a ser seja bus tabu para que eles tenham esse nível de importância, eu vou fazer o seguinte, eu tenho que definir pelo menos o request ou o limit aqui da minha aplicação, então o que eu vou fazer aqui, eu vou por exemplo colocar só o request, botar aqui só o request, se eu aplicar aqui ele vai ter esse quality of service e é claro se eu tiver o request limit diferente ele também vai mostrar pra mim esse nível de serviço então se eu vir aqui, kubectl describe pode colocar

**[04:25]** dessa forma, ele vai mostrar aqui pra mim, cadê tá como garantido ainda botei aqui o request vou botar aqui eles diferentes botar assim ó botar aqui ó como 4, ou melhor como 5, e aqui botar como 64 ele vai fazer isso, aqui ó, como 4 ou melhor como 5 e aqui botar como 64 ele vai fazer isso aqui ó vem aqui deixa eu botar aqui apply beleza get pod aqui ó, running opa kubectl running opa kubectl describe opa, describe pod colocar aqui cadê, cadê, cadê aqui ó, tá como bustable agora deixa eu botar aqui como o limit também é diferente ou melhor, só com o request aplico aqui cadeia não a pai beleza clube ctr get pode tá aqui ó o running é esse carinha aqui clube ctr describe pode coloca aqui DescribePod, coloco aqui. Vamos lá, ó, tá como bustable, certo?

**[05:46]** E eu tenho também o Bash é forte, que é ali o quite of service mínimo. Ou seja, se tiver algum problema de nó, o meu nó tiver com excesso de recurso, eles vão ser os primeiros a serem excluídos. E aí, pra fazer com que ele seja o best effort é só colocar aqui ó nenhum é a isso se definido só aplicar aqui beleza como ctr describe pod ele vai ficar aqui ó como o bustable não deixa eu ver aqui que eu peguei eu acho que eu não peguei correto apliquei aqui correto deixa eu ver ah não salvei aqui né faz certo que dá certo deixa eu aplicar shopping cá beleza agora que get pode beleza que eu tenho um ano e ela aqui o bctr describe pode agora vai estar como best é forte então você definir corretamente o seu resource request, o seu resource limit, não só vai trazer os benefícios em relação ao uso de recurso da sua aplicação e do Kubernetes, mas também vai definir o quality of service. Então, faça isso em todos os seus pods.

---

← [Resources Request](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a16-resources-request.md) · [Limit Range - Introdução](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a18-limit-range-introducao.md) →
