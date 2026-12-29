---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Segurança"
aula: 3
titulo: "Code Review"
duracao: "10:25"
status: transcrita
conteudo_id: 947
video_id: "55c6aa8f-9a52-44e6-9aee-d10a04d0dc91"
temas: []
---

# Code Review

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Segurança](dp07-m14-seguranca.md)

← [Proteção de Branch](../m14-seguranca/dp07-m14-a02-protecao-de-branch.md) · [Codeowners](../m14-seguranca/dp07-m14-a04-codeowners.md) →

## Transcrição

**[00:00]** Bom, então agora a gente vai adicionar mais um recurso de segurança aqui na nossa branch, que é a obrigação de revisão de código, ou seja, fazer um code review de um pull request. Esse pull request vai ter que ser aprovado por alguém. E essa é uma excelente prática, principalmente quando você trabalha em equipe, porque você vai ter alguém revisando o seu código. Mas não é revisado, tá errado você é ruim não sabe o que está fazendo não é caro isso aqui pode ser melhorado por que você colocou isso aqui é isso vai fazendo uma troca de experiência e garantindo muito mais segurança no código que vai pra produção porque alguém vai estar revisando sempre aquele código então é uma boa prática você tem ali tech lead profissional mais sênior pleno revisando o código sempre que for fazer ali o merge e até agora a gente não deixou isso obrigatório mas a gente vai fazer isso agora então eu vou voltar aqui em settings e antes eu vou fazer o seguinte eu vou adicionar aqui um colaborador nesse projeto porque se você ver aqui é não tem ninguém que faz parte desse projeto aqui então por isso eu tenho eu estaria revisando o meu próprio código certo aqui então vou fazer o seguinte eu vou adicionar alguém aqui para revisar que no caso vai ser a minha conta pessoal, Fabrício Veronese, está aqui, eu vou adicionar esse usuário aqui, certo?

**[01:34]** E agora eu vou aceitar aqui, agora eu vou lá no meu e-mail, vou aceitar tudo e vou estar fazendo parte aqui desse projeto, espera aí, olhar aqui agora o meu usuário fabrício veronês ele é agora parte é colaborador desse projeto então agora eu vou fazer o seguinte se eu atualizar aqui eu já estou como colaborador beleza e agora eu vou fazer o seguinte eu vou ver aqui de novo em proteção de branch, certo? E vou vir aqui e editar a proteção. E agora eu vou adicionar aqui a necessidade de ter um revisor, de ter um review aqui aprovando o meu pull request.

**[02:22]** E eu posso colocar a quantidade de pessoas que vão aprovar, a quantidade mínima de pessoas que podem aprovar para ir fazer o merge depois na minha branch. No caso aqui eu vou botar 1, porque só tem aqui outro usuário, mas você pode colocar aqui quantos você quiser, certo? Aqui no máximo né 6 então você pode colocar por exemplo que seja necessário fazer dois code reviews duas pessoas diferentes fazendo a revisão do código então de novo isso é uma boa prática quando a gente está trabalhando aqui de forma colaborativa então coloco aqui beleza e agora eu vou salvar as alterações e agora eu vou fazer uma alteração aqui no código deixa eu ver aqui deixa eu abrir aqui o veste code web certo e vou adicionar aqui algo nesse projeto, deixa eu ver aqui, beleza, vou botar aqui um outro título, novo título, certo?

**[03:30]** E agora eu vou subir esse cara, certo? Ah, de novo, tem que botar aqui a branch, novo título, certo, beleza, faz certo, dá certo, né, alterei aqui, agora eu vou lá no readme, vamos lá, beleza, botar aqui o novo título ok e agora eu vou subir aqui esse código novo título opa aqui com um m aqui ó novo título e aí eu dou um commit e um push então agora eu tenho aqui na uma nova branch e eu vou criar aqui um pull request se eu vir aqui adicionando um novo título e aí eu posso ter o template do pull request tudo aqui né como a gente já viu antes então vou botar aqui a prova aí por favor não coloque isso né mas aqui no caso exemplo tá tudo certo vou criar aqui o pull request beleza e aí ele vai ó entrar aqui agora de uma forma diferente eu preciso ter aqui uma revisão no código eu preciso alguém revisando aqui esse código, fazendo aqui o Code Review, certo?

**[05:07]** E aí ele diz aqui, o Merge está bloqueado. Eu não posso fazer aqui o Merge direto, porque agora eu preciso de aprovação. Inclusive, você pode fazer o seguinte, junto com o Code Review, alguém revisando o código você pode criar uma pipeline você pode criar um workflow que faça a verificação aqui também verificando qualidade de código vulnerabilidade e tudo mais é só você criar um evento de pull request você colocar uma trigger lá de pull request no seu workflow ele vai disparar aqui e se passar ele entra aqui também como um review automático vamos dizer assim é no caso aqui eu não vou colocar mas eu vou vir aqui na minha conta pessoal se eu vir aqui atualizar aqui ó ele vai me mostrar que eu tenho aqui ó um pull request em aberto. Aí tem aqui, adicionando um novo título.

**[06:06]** Eu posso olhar aqui, fazer o review aqui do código. E aí eu posso ver aqui, ver os comentes. Eu posso ver aqui o que foi alterado. E aí eu posso fazer aqui o review, colocando aqui, sei lá, melhora, isso aí, colocando aqui. E aí, eu coloco aqui um comentário, eu posso solicitar aqui que seja feita alteração, e aí a pessoa vai ter que alterar. Eu posso simplesmente botar um comentário ou botar aqui um approve. No caso aqui, eu vou botar request change, aí eu dou um submit aqui e aí está aqui como solicitado uma alteração. Se eu voltar aqui no meu usuário, ele já mostra que melhora isso aí, Brad. Eu vou lá, vou fazer aqui a alteração, né? Deixa eu botar aqui, ó, novo título melhorado.

**[07:09]** E aí eu venho, faço essa alteração. Melhoria. Certo? Adiciono aqui. E aí não preciso fazer o pull request de novo, porque ele já adiciona aqui, ó, tem dois commits. E já foi feita a alteração, certo? E agora eu posso voltar aqui, né, na minha conta pessoal e novamente dar uma olhada. Olha lá, ó, beleza, deixa eu atualizar aqui, beleza, ó, foi feita aqui a alteração, e aí eu posso ver aqui as alterações o novo título melhorado no caso aqui eu posso ver aqui aprovar direto beleza enviar aqui e aí tá aprovado aqui o porquê quais já aparece aqui ó foi aprovado e aí pode ser feita aqui o merge sem problema nenhum. E aí, beleza?

**[08:06]** Confirmar aqui. E aí, show de bola. Foi feito aqui todo o processo. Então isso me dá muito mais segurança quando eu estou trabalhando com várias pessoas na minha equipe. E o Code Review vai trazer mais qualidade para o meu código e até aprendizado para minha equipe porque toda vez que você é é prova ou solicita uma alteração num pull request não é botar o dedo na cara e falar tá tudo errado sei que por não sacar nada por tapa na cara e tal nada disso é simplesmente orientação olha o melhor esse código aqui você pode melhorar trazendo essa abordagem, você pode colocar um link, uma referência ali no comentário, isso vai fazer com que os profissionais da sua equipe evoluam mais e você consegue fazer essa troca de conhecimento com muito mais eficiência, e é claro, fazendo com que o projeto seja entregue cada vez melhor.

**[09:06]** Agora, tem um ponto muito importante. Aqui a gente trabalhou com Code Review, colocando aqui, fazendo com que a gente consiga fazer a revisão de código, aprovação e tudo mais, mas quando a gente está trabalhando em um projeto, a gente sempre tem aquele profissional que tem mais conhecimento de front-end, de HTML, JavaScript, CSS, enfim, o outro que tem mais conhecimento em back-end, e faz sentido fazer com que certos arquivos, certas partes do projeto, sejam aprovadas por pessoas específicas ou membros específicos da minha equipe.

**[09:53]** E da forma que a gente fez aqui, isso não funciona. Qualquer um pode vir aqui e fazer a aprovação de um código. Então, agora eu quero mostrar para você um outro recurso que vai fazer com que você traga mais segurança ainda, não só na revisão do código, proteção de branch, mas também a propriedade de certos códigos, de certos trechos de código do projeto. No próximo vídeo, então, a gente vai falar sobre CodeAuner.

---

← [Proteção de Branch](../m14-seguranca/dp07-m14-a02-protecao-de-branch.md) · [Codeowners](../m14-seguranca/dp07-m14-a04-codeowners.md) →
