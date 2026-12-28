---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Pipelines, GitOps e ArgoCD"
modulo: "Entendendo GitOps"
aula: 2
titulo: "Benefícios"
duracao: "09:22"
status: transcrita
conteudo_id: 18957
video_id: "6fb14737-c6a4-4330-b05f-324fa673f410"
temas: []
---

# Benefícios

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Pipelines, GitOps e ArgoCD](../f425-pipelines-gitops-e-argocd.md) › [Entendendo GitOps](f425-m05-entendendo-gitops.md)

← [Introdução](../m05-entendendo-gitops/f425-m05-a01-introducao.md) · [Como Funciona?](../m05-entendendo-gitops/f425-m05-a03-como-funciona.md) →

## Transcrição

**[00:00]** Bom, agora que a gente já entendeu o que é o GitOps, né? Agora, por que a gente vai usar o GitOps? O GitOps, dentro da nossa pipeline de CI/CD, ele vai centralizar o Git com uma fonte única da verdade, como a gente já falou, tanto da infraestrutura como dos aplicativos. Mas aí você pode se perguntar, mas a nossa pipeline já não estava preparada para isso? Sim, ela já... tinha a etapa lá de Continuous Deployment que a gente começou a fazer agora. Só que qual que é a diferença, né? Quando a gente utiliza o GitOps e não utiliza o Continuous Delivery comum. Bom, a diferença é que o GitOps é uma evolução do Continuous Delivery.

**[00:49]** Ele não substitui, mas ele é uma forma mais moderna para a gente gerenciar o nosso deployment. Ele é baseado, sim, tem o mesmo propósito de garantir a nossa entrega do código, garantir o Continuous Delivery, a entrega do nosso código, só que a diferença básica entre o Continuous Delivery tradicional e o GitOps é que na nossa pipeline CI/CD tradicional, ele empurra o código. Ou seja, quando a gente vai passando por cada etapa, ele pega o código e a obrigação dele é enviar o código para o servidor. Bom, e qual que é a diferença entre os dois? Bom, no CI/CD tradicional, a nossa responsabilidade dentro da nossa pipeline, a gente está sempre pegando o código e enviando para frente.

**[01:44]** Da forma que a gente fez com o nosso... É parecido. da forma como a gente fez o nosso envio da nossa imagem para o Docker Hub. Ou seja, a gente tem a responsabilidade de configurar os acessos, ter acesso no servidor para a gente poder fazer o deploy. Ou seja, tudo que a gente faz aqui no nosso repositório, a gente tem a responsabilidade de pegar e atualizar no servidor. Porém, se acontece alguma alteração dentro do servidor, o nosso repositório fica... ou seja, ele não enxerga que houve uma alteração direta em produção. Isso acaba tornando o nosso repositório obsoleto. E já com o GitOps, o que a gente faz? Ele que é responsável por recuperar a versão do código que a gente quer utilizar.

**[02:35]** Ou seja, aqui na nossa imagem, a gente tem o nosso Git, aí tem um agente, que eu vou colocar aqui para ficar, ilustrar melhor, onde ele fica aqui monitorando, como está o nosso ambiente. Ou seja, toda alteração que acontece aqui no ambiente produtivo, ele utiliza o Git como a nossa fonte da verdade. Ou seja, ele tem a responsabilidade de ir lá no Git e verificar se está tudo nos conformes. Ou seja, se teve alguma alteração diretamente feita no ambiente de produção, ou seja, se a aplicação foi atualizada, se... Por algum motivo foi preciso alterar o número das tasks, aumentar a memória.

**[03:21]** Bom, quando a gente identificar que teve essa alteração, ele vai verificar dentro do Git se essa alteração que está dentro do servidor é a mesma que está no Git. Caso não seja, ele pega essa alteração e sobrescreve aqui dentro do nosso servidor. Garantindo assim, dentro do nosso servidor, dentro do nosso cluster, que sempre o código vai estar versionado e com as alterações que foram feitas no ambiente Git. Bom, e o que isso garante para a gente? Isso garante que as atualizações sempre vão estar refletindo aquilo que está dentro do nosso Git. Ou seja, toda alteração precisa necessariamente passar pelo Git.

**[04:06]** Se não, qualquer alteração manual, qualquer modificação que tenha sido feita no ambiente produtivo, ele volta para o estado original da última versão do Git. E aqui, quais são as principais diferenças que a gente tem quando a gente fala de Continuous Delivery e do GitOps? Bom, as principais diferenças são, no Continuous Delivery, a responsabilidade é da pipeline enviar os comandos para o ambiente de produção, ou seja, ele que fica responsável de ter as credenciais de acesso, ele precisa saber qual é o serviço, o que tem no servidor. Isso daqui, quando a gente entra no caso de ter alterações no ambiente produtivo sem passar diretamente pela pipeline, sem passar pelo repositório Git, acaba deixando o nosso código desatualizado, ou seja, ele fica um pouco defasado. E já no GitOps é diferente, é o ambiente produtivo que puxa essas mudanças, ou seja, ele fica monitorando lá o nosso Git.

**[05:12]** Quando tem alguma atualização ali, ele pega aquela atualização e joga no nosso ambiente de produção. Da mesma forma, se tem alguma modificação no ambiente produtivo que diverge da nossa fonte única, do Git, ele vai e atualiza para manter a consistência entre os ambientes. O outro ponto é que a pipeline precisa de acesso total à produção, ela precisa de credenciais, ou seja, a gente precisa dar um poder maior para a nossa pipeline. Já no GitOps, a pipeline não precisa do acesso à produção, porque é o ambiente produtivo que está olhando para o Git. Então, ele já tem os acessos, ele tem as permissões para fazer o deploy, ou seja, quando tem lá um novo pacotinho pronto, ele pega e faz aqui a atualização. Bom, as mudanças...

**[06:00]** Outro ponto que a gente já falou é que as mudanças no Continuous Delivery tradicional... Quando são feitas direto no servidor, a gente acaba ficando desatualizado. Ou seja, a nossa aplicação fica desatualizada. O nosso repositório Git fica desatualizado. Já pelo GitOps, as mudanças manuais são desfeitas automaticamente. Isso traz para a gente mais segurança e garante também a governança do nosso ambiente. E o último ponto é que o estado atual depende da execução dos scripts. Ou seja, se qualquer etapa, qualquer alteração passou fora... da nossa pipeline, o nosso repositório corre o risco de ficar defasado. Já pela abordagem do GitOps, essa ferramenta que a gente vai utilizar, ela garante as mudanças que aconteceram de forma manual sejam desfeitas.

**[06:48]** E o nosso repositório Git permaneça sendo a única fonte da verdade. Bom, e quais são os nossos benefícios que a gente tem dentro do GitOps? Bom, a primeira etapa que a gente tem é a segurança e auditoria. Ou seja, da parte de segurança, se a nossa pipeline por algum motivo for invadida, as credenciais de produção não vão estar lá registradas. Ou seja, mesmo que a gente sofra um vazamento de informações através do nosso Git, mesmo que a gente sofra alguma falha de segurança e vaze algumas informações do nosso Git, as credenciais vão estar seguras. Por quê? Porque elas não vão estar mais no nosso repositório de pipeline.

**[07:35]** Essas informações vão estar no nosso servidor, no nosso cluster, que tem as informações da nossa aplicação e também fica monitorando o nosso Git. Bom, e nessa etapa de auditoria, a gente garante a rastreabilidade das alterações. Então, a gente sabe o que foi modificado. O porquê foi modificado, a gente também vê o que foi deletado, o que foi retirado e o que foi adicionado dentro do nosso código e dentro das nossas configurações do servidor. Outro ponto importante também é o fim do Drift. O Drift é aquela alteração que é feita manual no cluster de produção e as alterações que a gente tem no nosso código do Git.

**[08:21]** Ou seja, como o GitHub e com as ferramentas que gerenciam o GitHub, a gente garante que o ambiente está sempre equalizado e que as mudanças manuais sempre vão ser revertidas voltando ao estado original da nossa aplicação. Isso aumenta a nossa produtividade porque a gente consegue acelerar o nosso Continuous Deployment e elimina também a parte manual repetitiva. Bom, e outro benefício também, é o rollback simplificado, porque a gente consegue sempre voltar ao commit anterior. Ou seja, se uma versão subiu e não performou, ou teve algum problema ou bug, por qualquer motivo que seja, a gente tem um histórico e consegue reverter de uma forma simples através de um revert.

**[09:15]** Bom, agora são os exemplos práticos do manifesto declarativo.

---

← [Introdução](../m05-entendendo-gitops/f425-m05-a01-introducao.md) · [Como Funciona?](../m05-entendendo-gitops/f425-m05-a03-como-funciona.md) →
