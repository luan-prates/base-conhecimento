---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Segurança"
aula: 4
titulo: "Codeowners"
duracao: "11:04"
status: transcrita
conteudo_id: 948
video_id: "62efd4a8-bf10-4c23-aaad-0667ea32db4b"
temas: []
---

# Codeowners

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Segurança](dp07-m14-seguranca.md)

← [Code Review](../m14-seguranca/dp07-m14-a03-code-review.md) · [Permissões do Workflow](../m14-seguranca/dp07-m14-a05-permissoes-do-workflow.md) →

## Transcrição

**[00:00]** Agora eu quero falar com você sobre um recurso muito importante aqui no GitHub, que é o CodeAuner. Com o CodeAuner você consegue definir regras de propriedade do código. Você consegue especificar quem é o proprietário de cada código daquele repositório. E aí você pode definir grupos de usuário ou um usuário ou mais usuários especificamente. E aí dessa forma, na hora de rolar o Code Review, toda vez que tem ali o pull request, só quem é proprietário daquele tipo de código vai poder fazer ali o pull request. E aí dessa forma você consegue fazer com que quem tem mais experiência naquela tecnologia ou naquela ferramenta é que vai aprovar mesmo no repositório onde você tem ali várias tecnologias diferentes e ferramentas diferentes sendo utilizadas.

**[00:51]** Deixa eu mostrar na prática isso aqui para você. Eu vou fazer o seguinte, aqui no caso, no projeto, eu coloquei mais um colaborador aqui, a gente já tinha aqui o Fabrício Veronese e eu botei também o Mavero Digital, é um outro usuário que eu tenho aqui que eu utilizo em alguns casos. E eu vou fazer agora o seguinte aqui, eu vou subir aqui um código, certo? Vou colocar aqui um código em Python, então vou criar aqui uma pasta, então vou criar aqui uma pasta src e eu vou colocar aqui um index.py certo e aqui só botar um print aqui só para dizer que não tem nada né só para não dizer que tá vazio é olá geral certo vou botar aqui e no caso aí deixa eu botar aqui a extensão do python beleza e? E aqui no caso, junto com esse cara aqui, eu vou botar também um index ponto HTML, opa, HTML, certo? E aí, mesma coisa, vou colocar aqui um H1, beleza? E botar aqui título certo botar esses dois arquivos aqui beleza e aqui eu fiz besteira porque eu deletei aqui essa nova essa branch certo então vou fazer o seguinte vou criar uma nova branch para isso barra novos arquivos certo ea gente vai trabalhar aqui com esses arquivos deixa eu botar aqui vamos lá deixa eu ver aqui

**[02:37]** naquela beleza tem aqui os dois arquivos e aí eu vou fazer aqui o comit certo beleza vamos lá tá aqui ó comit ok e a gente vai aceitar agora fazer aqui o pull request certo vou fazer aqui o pull request ok no caso aqui deixa eu já utilizar que o usuário é uma velha digital e aqui por request e aprovar esse carinho vamos lá beleza vou aprovar tudo beleza e já vem aqui comitê ok, deleto aqui essa branch.

**[03:28]** Agora, o que eu vou fazer? Eu tenho aqui os arquivos, os meus novos arquivos, deixa eu voltar aqui para o meu repositório, eu tenho aqui já os novos arquivos aqui na minha branch main, certo? O meu código em Python e também o meu HTML, certo? Está aqui os dois criados. Agora eu vou fazer o seguinte, eu vou criar aqui o CodeAuner, que vai especificar para quem pertence cada tipo de arquivo. No caso, eu vou separar aqui um Aun HTML e um owner aqui para o Python certo para criar o meu code owner eu posso colocar aqui no raiz mas é uma boa prática colocar aqui ó em ponto Code Owners. Aqui, Code Owners.

**[04:27]** Certo? E aí, esse arquivo, eu acabei botando como uma pasta. Então, deixa eu renomear aqui. Certo? Acabei botando como uma pasta, mas não tem problema. Eu deleto esse cara. Deixa eu deletar esse carinha. Mas aqui, eu vou, opa, vou criar aqui, é, givos .py pertencem ao Fabrício Veronese. Você vê que já até aparece aqui, já aparece aqui o usuário, eu posso selecionar aqui numa boa.

**[05:16]** Eu poderia colocar aqui também o usuário fsv-a colocar aqui poderia colocar também o mavero ou poderia criar um grupo e colocar aqui também, certo? no caso aqui eu não tenho grupo, mas poderia também, então aqui eu vou botar o html como o mavero digital, certo? então criei aqui dois usuários, e aqui no caso eu posso botar o README, o arquivo, ou melhor, aqui o arquivo .md, qualquer arquivo Markdown, eu posso colocar aqui, Então eu posso colocar aqui, Fabrício Veronese, aqui o Mavero Digital e aqui também o FSV Aula.

**[06:10]** Então vou deixar aqui só o Fabrício Veronese e o Mavero Digital. Certo? Então aqui no caso eu vou ter que subir esse cara também, certo? Deixa eu adicionar aqui, Code, code owners, certo, subo aqui, e aí, mesma, ah, ele pediu aqui para botar a minha branch, né, feature, é, code, e aí eu vou subir aqui, é, esse código, beleza, Já está aqui. E se eu olhar aqui agora o meu projeto, eu tenho aqui a branch criada, vou fazer aqui o pull request, certo? De novo. E aí, alguém tem que aprovar novamente.

**[06:58]** Eu vou botar aqui, agora, vai ser o Fabrício, que vai aprovar esse cara. Certo? E agora, ser o Fabrício que vai aprovar esse cara certo e agora eu vou começar a trabalhar com o Code Owner ativo aqui mas pra fazer isso depois de eu aprovar aqui além de ter o arquivo Code Owner dentro aqui do meu repositório eu tenho que fazer o seguinte eu tenho que voltar aqui no meu projeto e lá em seguranças aqui em settings né e vir aqui na segurança da branch editar aqui e agora eu vou botar aqui ó o require review from code owners ou seja eu tenho que especificar que somente quem for owner desse código vai poder aprovar certo então beleza deixa eu salvar aqui as alterações e agora eu vou fazer o seguinte eu vou ver aqui no meu código meu código aqui em python certo e vou alterar esse código Python deixa eu pegar aqui né e vou sei lá botar aqui um outro certo botar aqui nova linha e vou fazer aqui o commit. Beleza? Como eu fiz aqui o commit.

**[08:26]** E vou fazer aqui também o meu pull request. Na verdade ele já me fala aqui que eu tenho que fazer o pull request. Eu vou criar aqui o pull request. Ele vai vir aqui. Vai falar. Olha, tem que fazer aqui o review desse código. Mas olha só que interessante, só o Fabrício Veronese é que pode fazer esse Code Review. Por quê? Se a gente vir aqui em Code Owner, olha lá, Fabrício Veronese é o Code Owner de qualquer arquivo Python. Então, tem que ser eu aquiício o Fabrício Veronese vem aqui e aí eu consigo fazer a revisão de código vem aqui ó é de review beleza consigo aprovar e aí beleza e foi lá e foi feita aqui a junção agora se eu vir aqui de novo e alterar o html que vai acontecer é botar aqui com fabricio mesmo não tem problema bota aqui o dom comitentes aqui vai fazer a mesma coisa vai falar para criar uma branch e fazer o pull request, eu vou fazer aqui também, certo? Só que agora a aprovação aqui ó, está pendente de reviewers, quem é que pode fazer aqui o review?

**[09:58]** Só Maverick Digital, por quê? Porque Maverick Digital é que é a owner, que é proprietário aqui de arquivos HTML. E aí se eu vir aqui na conta Maverick Digital, eu posso vir aqui e aprovar ou não o pull request. Então quando a gente trabalha com o Code Owner, a gente consegue especificar quem vai fazer o review de um determinado código. E a escrita dele é semelhante ao Git e Gnostic. Você pode colocar aqui pastas, pode colocar subpastas, pode colocar extensões. Tudo isso vai funcionar desde que você coloque aqui depois o usuário ou o grupo de usuário que você quer que seja owner de uma pasta ou de um diretório.

**[10:48]** Trabalha com o Code Owner, principalmente quando você tem projetos muito grandes e profissionais específicos para cada tecnologia. Vai facilitar muito a revisão e a qualidade do seu código. Então, vai lá, implementa o Code Owner aí no seu repositório.

---

← [Code Review](../m14-seguranca/dp07-m14-a03-code-review.md) · [Permissões do Workflow](../m14-seguranca/dp07-m14-a05-permissoes-do-workflow.md) →
