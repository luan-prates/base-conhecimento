---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Gerenciamento de Ambientes"
aula: 1
titulo: "Introdução"
duracao: "06:32"
status: transcrita
conteudo_id: 933
video_id: "750a2571-0336-4d9a-bec4-b24849d29fc2"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Gerenciamento de Ambientes](dp07-m11-gerenciamento-de-ambientes.md)

← [Refatorando o Workflow](../m10-como-reaproveitar-workflows-na-pratica/dp07-m10-a02-refatorando-o-workflow.md) · [Como criar environments](../m11-gerenciamento-de-ambientes/dp07-m11-a02-como-criar-environments.md) →

## Conteúdo

Pipeline Inicial

```yaml
name: CD Fake
on:
    workflow_dispatch:
jobs:
    deploy-fake:
        runs-on: ubuntu-latest
        steps:
            - name: Fake de deploy em ambiente
              run: echo "Deploy no ambiente de ${{ vars.AMBIENTE_DEPLOY }}"
```

## Transcrição

**[00:00]** Fala aí, beleza? Seja bem-vindo, seja bem-vinda a mais esse capítulo aqui no nosso curso de GitHub Actions. Esse capítulo aqui tem como objetivo te falar mais sobre o gerenciamento de ambientes no GitHub e no GitHub Actions. Por quê? O que que acontece? Por que que é importante você saber como gerenciar corretamente o ambiente? No fluxo de entrega de uma aplicação, na hora que a gente constrói a nossa pipeline de CI e de CD, e aqui eu vou falar especificamente sobre a pipeline de CD, porque a gente está falando de deploy, eu não vou simplesmente pegar a minha nova release criada na pipeline de CI e colocar para rodar no ambiente de teste e está tudo certo. E muito menos vou colocar direto em produção, o fluxo não funciona dessa forma, funciona mais ou menos dessa forma aqui. Quando eu vou fazer o meu processo de entrega, criar a minha automação para fazer o deploy na minha pipeline, primeiro eu vou colocar para rodar no ambiente de homolog, ou de teste, ou de desenvolvimento, não, mas de teste, homolog, por aí vai, para validar como é que está o comportamento dessa nova versão.

**[01:13]** Depois eu vou ter uma sequência de testes, pode ser um teste funcional automatizado, teste de segurança, e por aí vai também. Vou ter ali a minha equipe de QA fazendo teste manual. Pode ser que alguns fluxos de negócio faça sentido ter um teste manual. Depois eu posso ter uma validação para garantir que realmente essa nova versão está funcionando da maneira esperada que ela pode ir para a produção. E aí depois no final esse cara vai para a produção então fluxo de entrega contínua não é simplesmente colocar em um ambiente tem todas essas etapas e você tem que lidar com vários ambientes diferentes eu estou colocando aqui homologue produção mas pode ter teste homologue stage produção pode ter quantos você quiser e o profissional que sabe criar esse fluxo corretamente, eu posso te falar que poucos sabem fazer dessa forma realmente, vai fazer você se diferenciar no mercado.

**[02:13]** Então aqui, nesse capítulo, o objetivo é você entender os conceitos para você aplicar esse tipo de automação aqui. Então você vai aprender como gerenciar corretamente o ambiente no GitHub Action e também como proteger esses ambientes da maneira correta então vamos começar aqui é criando o nosso repositório de exemplo de novo você tá trabalhando aí já com repositório pronto você montou o seu os seusórios faz tudo não tem problema você pode utilizar como base ele e seguir aqui a aula mas eu gosto de criar aqui um repositório do zero então vou criar aqui um novo repositório na minha conta fsv aula e eu vou criar aqui repo ambiente certo dessa forma tá aqui disponível vou deixar ele, já vou botar aqui o README e vou criar esse repositório. Certo?

**[03:12]** Aqui, no caso, eu já vou criar uma pipeline também. Então, vou criar aqui a minha action, vou botar aqui setup workflow yourself. Já vou colar aqui a pipeline inicial o nosso workflow inicial com um job que você vê que ele tá aqui workflow fake ele é um workflow dispatch então eu vou liberar ele aqui manualmente porque no caso aqui eu tô simulando né eu tô fazendo um processo de cd fake ele tá rodando aqui no Ubuntu latest e eu simplesmente botei aqui fake de deploy ambiente, aí está aqui deploy no ambiente de, aí eu botei aqui o nome do ambiente pegando a variável que eu vou colocar aqui no meu repositório. É nada mais nada menos do que um processo de continuous delivery, continuous deployment fake.

**[04:04]** Novamente, é para simular esse processo aqui. Então, o que a gente vai fazer aqui? Vou salvar, vou fazer um commit, certo? Ele vai dar ali um erro e não vai funcionar de cara, porque eu ainda não declarei a variável. Se eu executar aqui agora, ele vai estar lá vazio. Então, eu vou vir aqui em Settings também. Deixa eu vir aqui em Sequence e Variables. Certo? Vou botar aqui Variables. No caso aqui, Repository Variables. E eu vou colocar aqui o nome. Ambiente, Ambiente, Underscore, Deploy. Certo? é ambiente ambiente underscore deploy certo e aqui eu vou botar como o primeiro ambiente é homolog opa vou botar aqui homologação vou botar sem acento tá homologação e aí eu adiciono a variável. Se eu agora vir aqui e executar, ele vai aparecer aqui no CD fake, vou rodar, vamos lá, vamos ver aqui a execução, opa, ah beleza, ele vai mostrar aqui, e aí eu estou simulando um deploy no ambiente de homolog, tudo aquilo que eu coloquei ali, o simples echo vai ser o deploy no Kubernetes ou em outro ambiente, eu estou entregando ali uma aplicação, deploy no ambiente de homologação, certo?

**[05:34]** Então essa aqui vai ser a estrutura inicial das aulas aqui do capítulo, novamente, se você já tem aí o ambiente criado e quer só adicionar, pode adicionar. Mas eu recomendo que você crie um repositório do absoluto zero, assim como eu estou fazendo aqui. Eu estou, no caso, utilizando a variable, o var, porque se eu colocar o secret, ele não vai aparecer. Eu não quero colocar o curl para o webhook pra gerar mais complexidade, então eu deixei aqui dessa forma pelo var mesmo. Mas, no caso, se você quiser trabalhar com dados sensíveis, fazer o deploy ali no seu ambiente, você vai utilizar aqui no caso o secret, certo? Bom, com tudo isso aqui já preparado, as instruções iniciais feitas, vamos agora para as nossas aulas e ver como fazer para gerenciar múltiplos ambientes no GitHub Actions.

---

← [Refatorando o Workflow](../m10-como-reaproveitar-workflows-na-pratica/dp07-m10-a02-refatorando-o-workflow.md) · [Como criar environments](../m11-gerenciamento-de-ambientes/dp07-m11-a02-como-criar-environments.md) →
