---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Gerenciamento de Ambientes"
aula: 3
titulo: "Acessando os ambientes no Workflow"
duracao: "11:19"
status: transcrita
conteudo_id: 935
video_id: "a351eed6-1459-4bc8-8849-094da345d02e"
temas: []
---

# Acessando os ambientes no Workflow

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Gerenciamento de Ambientes](dp07-m11-gerenciamento-de-ambientes.md)

← [Como criar environments](../m11-gerenciamento-de-ambientes/dp07-m11-a02-como-criar-environments.md) · [Proteção de Environments](../m11-gerenciamento-de-ambientes/dp07-m11-a04-protecao-de-environments.md) →

## Transcrição

**[00:00]** Bom, então agora que eu tenho criado aqui os environments, tenho criado aqui os meus ambientes, deixa eu entrar aqui de novo, tem aqui produção e homologação, como é que eu faço para fazer aqui o meu job e pegar os valores declarados lá dentro do meu environment? E isso, vou te falar que é mole, é molezinha. vou te falar que é mole, é molezinha. Só vir aqui no job, na declaração do seu job, adicionar aqui junto com o runZone, ou aqui embaixo, emul, tanto faz, mas declarar aqui o campo environment. Dessa forma, eu estou declarando qual o ambiente que eu estou trabalhando aqui nesse job. E é claro, eu tenho que colocar um ambiente que eu tenho aqui declarado, no caso aqui, homologação.

**[00:51]** E aí eu venho aqui, pá, dessa forma, e adiciono aqui, claro, vou fazer aqui um commit, adicionando o environment, environment, certo? adicionando o environment e aqui ele já vai pegar o valor corretamente poxa bicho, mas é tão simples quanto isso é tão simples quando isso é molezinha você vê que é um pequeno detalhe é um recurso relativamente simples no github e no github actions que faz você entregar um imenso valor, fazer uma otimização tremenda nas suas pipelines. Agora, se eu vir aqui, deploy fake, vir aqui, está lá, deploy no ambiente de homologação. Então, se eu vir aqui agora é produção vir aqui e subir também botar aqui proide não comit se eu vir aqui e botar aqui ó a action pra rodar ele vai funcionar aqui tranquilamente botar aqui a action fake meu deploy fake certo aqui ó beleza a produção inclusive eu posso fazer o seguinte eu posso criar um input posso pegar aqui eu posso botar o ambiente no environment de forma parametrizável pode ser aqui com o outro o despete pode ser com o foco ou pode ser com um ciclo seja lá o que for pode colocar aqui né e aí eu coloco aqui os meus é em putz bota aqui o ambiente

**[02:38]** ambiente o papo botar aqui o time é legal, no caso aqui do dispatch, né? Claro. Eu botar ele como choice, né? Porque aí eu vou colocar aqui as opções. E eu coloco homologação. E coloco aqui produção. Certo? Boto aqui. Adiciono. Vou botar aqui input. Dou comit e aí beleza agora vou ver aqui botar o cd fake agora vou vir aqui com input bota produção ele vai executar com o environment lá de produção. Aí vem aqui, ó.

**[03:27]** Vamos lá. Opa. Aqui, ó. Está mostrando aqui já, ó. Já vai executar. Aí está aqui, ó. Produção. Se eu vir aqui em Actions agora, botar homologação, ele também vai chavear para homologação. Então, dessa forma, bem bem simples declarando ali no job você vai declarar ali qual ambiente que você vai trabalhar só é importante o seguinte é esse esse environment ele precisa ser declarado no job você vai colocar aqui no seu job não é aqui no workflow é por job que você declara o ambiente tá isso é importante também é aqui no caso deixa eu ver aqui pra cd fake vamos lá aqui botou produção a a putz faz certo dá certo né não coloquei aqui né correto contexto aqui em puts ponto ambiente eu coloco aqui faz certo dá certo né input beleza vamos lá deixa eu botar até aqui ó faz certo né que dá certo dessa forma aqui beleza certo dessa forma aqui a beleza ok agora sim vai dar certo eu pegar aqui a de a vinha aqui é tão cd fake botar aqui ó homologação ele vai rodar aqui e executar a homologação e aqui é claro mudar aqui deix deixa eu executar ele aqui de novo certo, ó

**[05:26]** homologação, produção lembrando o seguinte, né, ele tá pegando aqui, ele tá botando homologação em produção mas ele não tá pegando o nome do environment ele tá pegando lá o valor que eu coloquei na variável aqui, ambiente deploy e de novo, eu só coloquei aqui o vars porque eu tô trabalhando aqui mostrando pra você aqui um comando echo. Se eu colocar simplesmente secret, ele vai esconder o valor. Mas você pode colocar secret, você pode colocar variable sem problema nenhum. Certo? Aqui, você vê que agora foi produção certinho. E aí, para ficar rebuscado, legal aqui o nosso ambiente simulando o que eu vou fazer no ambiente de produção, eu posso fazer o seguinte, num ambiente produtivo aqui de automação, eu poderia colocar aqui, por exemplo, homologação, dessa forma, e aí ele vai fazer o deploy em homologação e aí é claro eu vou vir aqui criar um job de teste Opa pegar aqui ó teste fake certo e aí eu poderia deixa eu pegar aqui copiar aqui ó colocar aqui dessa forma runs on Ubuntu aí no caso caso environment eu vou botar homologação vou pegar as credenciais de homologação e aqui eu poderia executar uma action, botando aqui fake de teste em ambiente e aí eu coloco aqui, teste no ambiente de deploy pegando aqui a variável também.

**[07:08]** E no final, sendo feito aqui com sucesso, eu posso pegar aqui, deploy fake. E aí no caso aqui, vou até alterar, vou botar aqui hom o blog botar que teste fake homologa o botafilho não botar uma hora não poderia fazer em outros ambientes e aqui produção e aí aqui eu vou mudar pra produção dessa forma aqui e aí você começa a entender o como eu posso na estruturar aqui a minha pipeline o meu workflow e aí olha só como é que fica legal aqui o processo no caso aqui vai pegar a produção é claro que aqui eu também tenho que alterar e botar o nidis que depende do deploy fake homolog certo e esse cara aqui embaixo ele vai depender do teste fake dessa forma aqui olha só a estrutura que eu faço de entrega agora vem aqui vamos lá deploy botar aqui profissa deploy profissa vem aqui agora vamos fazer aqui o teste vem aqui agora vamos fazer aqui o teste cd fake run workflow vamos ver aqui cd fake e agora a gente vai ver

**[08:53]** eu tenho o deploy homolog o teste depois o deploy produção igualzinho tá aqui deploy homolog teste qa depois produção e, deixa eu executar. Vem aqui, teste. Beleza. Aí se eu vir aqui, deploy fake, ele vai lá e mostra. Deploy no ambiente de homologação. Teste fake, ele está lá. Teste no ambiente de homologação. E aí pode ser teste funcional, teste de segurança e por aí vai. Depois eu boto aqui teste fake produção e aí faz o deploy no ambiente de produção. Então eu consigo criar todas essas etapas para garantir que em produção eu vou fazer todos os testes, todas as validações necessárias para fazer o deploy é claro que aqui é um fake é um cenário bem simples mas você pode colocar diversos jobs aqui de teste você pode criar várias outras rotinas antes aqui para garantir aqui o deploy no final e é claro, pensando aqui em reaproveitamento, eu copiei e colei esses dois. O ideal é que você criasse um workflow separado e chamasse esse job, no caso, um workflow reaproveitável, onde você só passa os parâmetros de ambiente. Tudo isso é possível você fazer.

**[10:22]** Inclusive, é um cenário perfeito para você exercitar esse conhecimento criar um workflow reaproveitável aqui para fazer o deploy criar um workflow reaproveitável para fazer os testes e fazer essa estrutura aqui gerenciando diversos ambientes certo então tão simples quanto isso esse carinha aqui ele é um detalhe relativamente simples mas que faz enorme diferença na hora de fazer o deploy e o gerenciamento de múltiplos ambientes aqui no GitHub Actions ok bom legal então você agora já entendeu como configurar o environment como pegar as variáveis no environment, como declarar aqui no seu workflow. Mas agora, vamos tratar um pouco mais da proteção desses ambientes.

**[11:11]** Fazer com que... fazer aqui o deploy no ambiente de produção não seja tão simples assim. Vamos fazer isso no próximo vídeo.

---

← [Como criar environments](../m11-gerenciamento-de-ambientes/dp07-m11-a02-como-criar-environments.md) · [Proteção de Environments](../m11-gerenciamento-de-ambientes/dp07-m11-a04-protecao-de-environments.md) →
