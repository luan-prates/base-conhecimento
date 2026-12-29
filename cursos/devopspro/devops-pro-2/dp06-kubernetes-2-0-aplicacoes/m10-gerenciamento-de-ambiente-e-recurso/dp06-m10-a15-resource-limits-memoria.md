---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 15
titulo: "Resource Limits - Memória"
duracao: "10:31"
status: transcrita
conteudo_id: 741
video_id: "24bda6d5-32f0-4478-bc6c-6d777738845c"
temas: []
---

# Resource Limits - Memória

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Resource Limits - CPU](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a14-resource-limits-cpu.md) · [Resources Request](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a16-resources-request.md) →

## Transcrição

**[00:00]** Vamos agora simular o que acontece quando eu aumento o consumo de memória e como é que faz para limitar e o que acontece também quando eu limito a memória com o Resource Limit, certo? Então vamos lá, deixa eu vir aqui, eu tenho aqui a minha aplicação e eu vou fazer o seguinte, eu estou aqui rodando o Kubectl Top Pod e o Top Note que nem eu tava fazendo no vídeo anterior utilizando aqui o Watch. Agora nesse momento eu tô consumindo aqui ó, uma mini CPU certo e 60 MB mais ou menos de memória RAM. Eu vou fazer agora o seguinte, eu vou vir aqui e vou aumentar o consumo de memória. Aqui eu não estouro o consumo de memória da minha aplicação simplesmente coloco ele para consumir aqui mais ou menos 1 GB de ram então vou executar aqui ele já vai fazer aqui a alteração a solicitação de consumo e aqui tá em 60 megas ele vai aumentar lá ó para 1062 mais ou menos que é aí o consumo de memória que eu defini, mais 1 GB de RAM.

**[01:08]** Ele aumenta um pouquinho em CPU também, mas é por conta do aumento de memória. O consumo aqui que aumenta mesmo é a memória, certo? E aqui, se eu olhar, aqui, ó, eu também aumentei o consumo de memória aqui do meu nó. Deixa eu dar uma olhada aqui, mas provavelmente é aqui que eu tô rodando o meu a minha aplicação deixa eu abrir aqui mais um terminal executar aqui ó cubctl get pods menos o wide tá aqui ó exatamente OSD7U aqui ó a lá ele tá com alto consumo de memória aqui no meu Node E, novamente, eu não posso deixar ficar estourando ali o consumo de memória desenfreado Eu tenho que limitar isso no meu pod para ter mais segurança no meu ambiente Aqui ele já baixou Aqui daqui a pouco ele vai baixar também E vai voltar ali ao consumo normal né aqui no caso deixa eu aumentar aqui pra ver se ele já estava com consumo alto ea gente dá uma olhada a lá deixa eu ver aqui ele está aqui em 60 vamos ver aqui vamos lá cadê cadê cadê vamos lá troca meu amigo vamos lá cadê, cadê, cadê vamos lá, troca meu amigo, vamos lá deixa eu ver aqui vou rodar aqui de novo o consumo olha lá, já começou a aumentar 424 se a gente for aqui no node, olha lá, já foi aumentando aqui, está aumentando para 44 e por aí vai certo, então vai aumentando aqui o consumo de memória, que bateu 1.371, tá aqui, ó, 1.484, tá aqui em 47%, então é exatamente isso que tá acontecendo.

**[03:09]** só que ao invés de só CPU eu vou adicionar aqui memory certo e aí eu defino aqui quanto de memória a aplicação não meu container ele vai ter disponível e no limite de consumo eu vou colocar aqui vai bota aqui 512 megas certo e aí eu vou colocar aqui como é mim eu poderia colocar megas giga terra não importa eu posso definir dessa forma aqui certo e aí eu vou salvar e agora eu vou vir aqui né vou abrir aqui no diretório vou executar pubctl apply menosf deployment ele vai fazer aqui de novo depois da aplicação na vai alterar aqui na o pode que vai estar em execução aqui no caso ainda tô com pode antigo mas se eu executar aqui ó cubectl get pods tá aqui ó ele já tá trocando já tá aqui em 15 segundos se eu olhar aqui a la já trocou daqui a pouco ele vai ficar só com um que o outro tá sendo encerrado ao xftcx é isso aqui que é o pode da vez na que tá ali com a limitação de recurso eu posso inclusive pegar aqui e dá uma olhada executa aqui ó cubctl describe describe pod coloca aqui e ele vai mostrar para mim a lá limite tá em 500 mil cpus e aqui agora é 512 megas certo então limitei memória também agora vamos fazer aqui o teste da nossa aplicação vamos ver aqui certo deixou um refresh e eu vou fazer o seguinte eu vou aumentar que o consumo

**[04:51]** de novo e vamos ficar aqui de olho ele está ali ó com consumo em 37 lembrando que eu botei 512 na de de rã e ele vai para um giga olha só que interessante e eu erro ali ó falando ó matrix server não tá ali pegando nenhum dado nenhuma informação se a gente olhar aqui no nosso pod executar aqui kubectl get pods a gente vai ver que pô pera aí meu pod ele teve um restart. Vamos ver o que aconteceu. Cube CTR, Describe Pod. Coloco aqui o nome do meu pod. E vamos ver aqui o que aconteceu. Ele vai mostrar aqui. Cadê? Cadê? Aqui em Status.

**[05:37]** Cadê? Eu tenho aqui os meus eventos. Deixa eu só diminuir aqui. Vamos fazer o seguinte. Para ficar melhor. Eu vou colocar dessa forma aqui E vou botar um output Vou botar aqui describe.txt Para ficar melhor a gente ver Aqui Describe.txt Se a gente olhar aqui Olha só que interessante Ele mostra aqui As informações As condições, o que aconteceu. Coloca aqui o evento. Aqui, no caso, ele não está me mostrando nada. Mas, se eu executar aqui, ó, kubectl get pod, colocar aqui o pod, menos o, e emul, certo?

**[06:24]** Verificar aqui ele vai me mostrar deixa eu botar aqui o output, aí eu vou botar aqui o describe.eml pra ficar melhor beleza, aqui ó describe.eml, aqui no describe.eml, quando eu pego aqui a especificação do meu pod eu tenho aqui ó status né aí tá dizendo aqui o pod começou beleza foi executado certo e aqui ó olha só que interessante ele começa a me mostrar aqui ó o que que aconteceu com o meu container lembrando que ele foi restartado agora há pouco ele mostra aqui ó que o meu container o meu processo simulador do caos ele foi eliminado na com status code 137 e por qual razão o mmkid ou seja out of memory killed e se eu pegar aqui esse exit code 137 e procurar aqui no Google, vou procurar aqui, application exit code 137, ele vai mostrar que esse status 137 ele é retornado quando o container excede a quantidade de memória limitada pelo pod.

**[07:50]** Ou seja, quando eu executo a limitação de CPU, quando eu coloco aqui o resource limit de CPU, com uma quantidade de processamento, com uma reserva de CPU para o meu container, ele vai limitar e vai estrangular o recurso de CPU. Ou seja, o pod vai continuar sendo executado, o processo vai ser executado, mas ele vai simplesmente fazer a limitação e não vai eliminar a minha aplicação caso ele esteja ali excedendo. No caso de memória, quando excede a memória, aí ele não faz esse estrangulamento, ele não vai limitar simplesmente o recurso.

**[08:38]** Se passar a quantidade de memória que eu aloquei aqui como limite, ele simplesmente restarta o meu processo. E aí, a minha aplicação, ela vai ser restartada, tanto que aqui, ó, tá, né, de novo rodando. Se eu vir aqui, ó, kubectl, get pod, tá lá, ó, eu tenho um restart. Se eu rodar aqui de novo o simulador do caos, executar aqui o estresse de memória, em algum momento ele vai dar um restart da mesma forma. Deixa ele ficar aqui monitorando. Beleza, lá foi. Se eu executar aqui de novo o get pod, ele mostra e ele me dá agora o status. Ele teve um out of memory killed.

**[09:28]** E aí ele vai ser restartado a lá restartou é bom que aqui eu consegui mostrar é exatamente eu botar aqui de novo a gente conseguiu ver exatamente o status kubectl get pod aqui eu vou botar o get para a gente ver, e aí eu executo, beleza, e me dá de novo o out of memory, então toda vez que ele exceder a memória, ele não vai ser estrangulado, ele vai ser realmente restartado, vou restartar aqui a minha aplicação, e claro que ele ficou infinitamente vai entrar em crash loopback e aí eu vou ter que fazer aqui alguma ação para resolver mas a gente vai ver mais sobre os status do pod daqui a pouquinho mas fica com isso em mente toda vez que eu estouro aqui a memória limitada no meu container, ele na verdade vai restartar aqui o meu container por conta do out of memory.

---

← [Resource Limits - CPU](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a14-resource-limits-cpu.md) · [Resources Request](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a16-resources-request.md) →
