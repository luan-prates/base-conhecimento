---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Gerenciamento de Ambientes"
aula: 2
titulo: "Como criar environments"
duracao: "06:32"
status: transcrita
conteudo_id: 934
video_id: "55b4f9f5-b220-474c-bb1c-3f6c9c498856"
temas: []
---

# Como criar environments

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Gerenciamento de Ambientes](dp07-m11-gerenciamento-de-ambientes.md)

← [Introdução](../m11-gerenciamento-de-ambientes/dp07-m11-a01-introducao.md) · [Acessando os ambientes no Workflow](../m11-gerenciamento-de-ambientes/dp07-m11-a03-acessando-os-ambientes-no-workflow.md) →

## Transcrição

**[00:00]** Bom, você deve ter visto aqui no vídeo anterior que quando eu executei aqui o nosso workflow com esse job aqui de fake deploy, eu consegui pegar a variável lá de ambiente de homologação, onde eu peguei lá a variável que eu declarei, deixa eu abrir aqui no meu editor web, no meu ambiente de deploy, consegui pegar ali o parâmetro e simulei o nosso deploy fake. Caso eu quisesse trabalhar com um cenário igual esse aqui, com homolog, produção e por aí vai, eu teria que, basicamente, ter vários jobs, um job para cada ambiente, e os valores, os parâmetros do meu ambiente, eu poderia pegar aqui do variablesables, do Vars, mas eu teria que criar aqui vários ambientes.

**[00:50]** Ambiente Deploy Homologue, Ambiente Deploy Produção, várias variáveis diferentes. E isso não é eficiente, porque cada ambiente que eu queira criar, cada deploy que eu queira criar, cada deploy que eu queira fazer aqui em um ambiente diferente, eu teria que mudar aqui o nome da variável e teria que alterar aqui direto na pipeline, para pegar os valores de forma correta. E fora que eu não tenho nenhuma proteção dos meus ambientes, eu não tenho uma declaração explícita dos meus ambientes. Então, essa não é a melhor forma de fazer deploy utilizando o GitHub e o GitHub Actions para vários ambientes. Mas, o GitHub Actions, ou o GitHub, enfim, ele tem aqui um recurso no repositório que é feito justamente para isso, que é o conceito de environment.

**[01:48]** No environment, você consegue declarar quantidades ilimitadas de ambientes, onde você consegue criar aqui vários ambientes com parâmetros e regras de deploy diferentes aqui ó, in settings, environments, você tem aqui ó justamente a declaração de ambientes de environment e você pode vir aqui ó e criar o seu próprio environment e cada environment vão ter as suas variáveis e também os seus secrets. Então você consegue colocar também dados sensíveis em cada environment e quando você for declarar aqui na sua pipeline você vai utilizar sempre aqui a mesma chave. Então vamos fazer isso aqui na prática. A gente vai fazer aqui que fica muito melhor de visualizar e aí a gente vai alterar depois aqui o nosso workflow e ver como vai funcionar.

**[02:45]** Então primeiro vamos criar aqui os nossos environments. Eu vou vir aqui, de novo, settings, aqui environments e vou criar o novo environment. Aqui no caso eu vou criar dois ambientes, homologação e de produção. Eu vou colocar aqui homologação, certo? eu vou colocar aqui homologação certo e eu gosto de trabalhar sempre sem acento porque eu tenho que declarar esse nome depois como você vai ver comigo então vou configurar aqui ó homologação e olha só que legal e monta que um um painel com várias opções de proteção que a gente vai ver depois aqui mais sobre isso. E aqui embaixo, eu consigo definir o meu environment secrets, ou seja, meus dados sensíveis e aqui o meu environment variables, onde eu consigo também colocar variáveis. Então, eu vou fazer aqui a mesma coisa que eu fiz aqui. Vou botar ambiente deploy, vou adicionar aqui como uma variable certo e vou botar aqui homologação certo vou adicionar aqui beleza e aqui por enquanto não vou fazer mais nada eu vou só vir aqui e vou criar agora produção. Depois a gente vai voltar aqui e ver mais detalhes.

**[04:06]** Então, configuro aqui o meu environment, vou botar aqui a minha variable também, aqui ambiente depor, e vou botar aqui produção, certo? E adiciono aqui também, beleza? E um outro ponto também importante para a gente trabalhar da maneira certa aqui com a nossa pipeline, eu vou vir aqui também no Secret Variables do meu repositório e vou apagar aqui a Variable que eu tinha criado lá. Aqui, cadê? O ambiente de deploy que está aqui no Repository Variables. que está aqui no Repository Variables. Olha só que legal. Você vê que logo que eu entro aqui no gerenciamento de Secrets e Variables, ele mostra também aqui em cima para mim o Environment Variables.

**[04:58]** Ele mostra aqui os Secrets e as Variables. E aqui embaixo ele mostra para mim o Rep repository variables. A gente até tinha visto isso quando estava trabalhando com as variáveis e os secrets aqui antes no repositório, nos capítulos anteriores. Só que a gente não tinha visto, adicionando aqui realmente as variáveis, que a gente não estava trabalhando com o environment. Então agora eu vou vir aqui, vou deletar o ambiente de deploy, vou colocar aqui minha senha, minha senha aqui salva, beleza. Vou confirmar, ele vai deletar. E agora, se eu executar aqui a minha automação, o meu workflow, olha só o que vai acontecer. Eu vou executar de novo, vamos ver aqui a execução nosso cd fake vamos ver o que vai acontecer ele vai executar vamos lá wait for runner beleza se eu vir aqui olha só cara ele sumiu não está mais aparecendo lá o deploy em homologação claro Claro, por quê? Porque eu acabei de deletar essa variável do repositório.

**[06:07]** Então, simulando aqui um ambiente de deploy, esse cara não teria credencial de acesso para o ambiente para poder fazer o deploy. Então, agora a gente vai configurar aqui o uso do meu environment, do meu ambiente, aqui no job, no meu workflow. Vamos fazer isso agora no próximo vídeo.

---

← [Introdução](../m11-gerenciamento-de-ambientes/dp07-m11-a01-introducao.md) · [Acessando os ambientes no Workflow](../m11-gerenciamento-de-ambientes/dp07-m11-a03-acessando-os-ambientes-no-workflow.md) →
