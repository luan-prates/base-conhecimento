---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "Deploy no Azure AKS"
aula: 1
titulo: "Introdução"
duracao: "03:09"
status: transcrita
conteudo_id: 14991
video_id: "dd62b3b2-964d-4e71-8c49-0007d1d9bb5d"
temas: []
---

# Introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [Deploy no Azure AKS](f314-m06-deploy-no-azure-aks.md)

← [Network Security Groups](../m05-azure/f314-m05-a06-network-security-groups.md) · [Overview sobre o AKS](../m06-deploy-no-azure-aks/f314-m06-a02-overview-sobre-o-aks.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma sessão aqui do nosso curso. E nessa sessão o nosso objetivo é fazermos o deployment da nossa aplicação no Azure. Iremos subir o microserviço do administrador, do catálogo de vídeos e todas as suas dependências, banco de dados, Key Cloak, o Revit MQ, a Elastic Stack que nós utilizamos para a parte de observabilidade. Iremos ali no final também subir o nosso front-end, tá bom? Então tudo aquilo que nós desenvolvemos nós teremos ali no Azure, beleza? Bom, nós iremos seguir uma linha muito próxima, muito semelhante àquela que nós seguimos para a AWS, tá bom? Porém, será muito mais objetivo, porque nós já criamos todos os manifestos, eu já mostrei para vocês como nós utilizamos os Operators do Keycloak, os Operators do RabbitMQ, do Elastic, da Elastic Stack, de uma forma geral.

**[00:45]** Então, essa parte não faz sentido eu repetir. Caso você esteja aqui simplesmente para assistir as aulas relacionadas a Azure, caso o seu interesse seja somente Azure, não seja AWS, eu ainda se recomendo que você volte ali nos módulos anteriores relacionados a AWS, assista a partir da parte em que eu apresento o diagrama da solução. Tem uma aula ali, você vai conseguir encontrar ela muito facilmente, que é a aula diagrama da solução. A partir dali, eu começo a criar os manifestos Kubernetes para os nossos objetos. Então, eu vou criar ali um manifesto para o nosso banco de dados, para o ReptMQ e assim por diante. Essa parte, ela é independente de Cloud Provider, tá? Nós temos algumas coisas específicas, tá? Mas que são bem pontuais, como a parte de Storage Class, Ingress, que são específicas da AWS, nós teremos que adaptar para Azure. Porém, os demais manifestos, basicamente, nós não precisaremos alterá-los, tá bom? Nós iremos também depois de fazer esse ajuste no história de Clássico fazer o ajuste ali no Ingress nós iremos ajustar também o nosso projeto terra forma porque e sim nós precisamos alterar principalmente o módulo de cluster tá onde nós subir subimos o nosso cluster nós teremos agora que utilizar o provider do é especificamente a parte em que nós subimos os manifestos também permanecem iguais e depois nós iremos alterar também o nosso workflow de CICD lá no GitHub Actions tá bom então novamente eu faço um disclaimer assim como eu fiz para AWS que o nosso objetivo não é de tornar um expert em Cloud Provider não é te ensinar sobre Azure tá? A ideia aqui é que você já tenha um conhecimento prévio de Azure,

**[02:27]** você já conheça um pouco desse Cloud Provider e você não fica totalmente perdido, tá? Porque o nosso objetivo é subir a aplicação. Dado que você já conhece aí todos os outros aspectos de Kubernetes, caso você já conheça a aplicação, tenha desenvolvido a aplicação, no nosso exemplo nós estamos utilizando a aplicação em .NET, mas você consegue adaptar também para subir a sua própria aplicação na sua própria linguagem, a própria imagem que você gerou, tá bom? Caso não seja .NET, então fique à vontade para fazer os ajustes e é dessa forma de fato que você irá aprender. Beleza? Então eu espero que você este

---

← [Network Security Groups](../m05-azure/f314-m05-a06-network-security-groups.md) · [Overview sobre o AKS](../m06-deploy-no-azure-aks/f314-m06-a02-overview-sobre-o-aks.md) →
