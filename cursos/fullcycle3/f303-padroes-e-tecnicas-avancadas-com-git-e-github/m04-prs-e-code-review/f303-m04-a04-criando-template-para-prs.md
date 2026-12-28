---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Padrões e técnicas avançadas com Git e Github"
modulo: "PRs e Code Review"
aula: 4
titulo: "Criando template para PRs"
duracao: "08:18"
status: transcrita
conteudo_id: 6765
video_id: "09043394-d398-4fd8-83d1-bbf48bfaa283"
temas: []
---

# Criando template para PRs

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Padrões e técnicas avançadas com Git e Github](../f303-padroes-e-tecnicas-avancadas-com-git-e-github.md) › [PRs e Code Review](f303-m04-prs-e-code-review.md)

← [Criando nossa primeira PR](../m04-prs-e-code-review/f303-m04-a03-criando-nossa-primeira-pr.md) · [Iniciando com Code Review](../m04-prs-e-code-review/f303-m04-a05-iniciando-com-code-review.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que a gente já deu uma passadinha aí por cima do que é uma pull request, você deve ter percebido que toda vez que a gente cria uma pull request, a gente pode colocar um detalhamento dessa pull request. Agora, o grande ponto é o seguinte, muita gente trabalha no dia a dia com pull request, mas deixa esse detalhamento muito a desejar, principalmente porque fica muito, um escopo muito aberto ali para quem está criando a pull request. E é por causa disso que a gente consegue trabalhar utilizando templates para pull request. Então, todas as vezes que nós criarmos uma nova pull request, nós vamos, por exemplo, conseguir já trazer um template montado para que a pessoa que esteja criando a pull request consiga seguir algumas guidelines, preencher algumas coisas aí pra gente. Eu peguei um exemplo aqui de um template, que é nesse site aqui, depois eu deixo o link aqui com vocês, mas a grande parada aqui é que ele tem um exemplo de uma pull request, e se você entrar no repositório dele, se você perceber, para a gente criar um template para uma pull request, nós vamos criar um arquivo chamado de pull-request-template.md, dentro de uma pasta .github Existem outras pastas que funcionam também, se você quer uma pasta .barradox, por exemplo, ou até

**[01:40]** mesmo uma pasta .template, essa me deve funcionar, não tenho certeza. E aqui é como ficou o markdown da pull request. Então aqui, por favor, adicione o sumário, o resumo do que essa pull request faz, a motivação, como que você testou, o processo 1, o processo 2 de teste, você já pode até inclusive utilizar a parte de checkbox, se você quiser trabalhar. E aqui tem um checklist que você pode recomendar que a pessoa que está criando um pull request, selecione baseado no que ela fez para criar a pull request, ou seja, eu segui as guidelines do meu projeto, eu fiz uma self-review, eu comentei o meu código, eu mudei na documentação, etc. Então galera, isso aqui vai depender de você, do seu projeto, de como a sua equipe trabalha. O importante é você ter um modelo de template e alterar esse modelo para facilitar a sua vida no seu dia a dia.

**[02:52]** Então vamos criar um modelo somente para você ver, eu vou pegar um modelo baseado nesse site aqui, então vou clicar em raw, vou copiar, agora eu vou chegar agora aqui, eu vou adicionar uma nova feature, então vou colocar aqui githcheckout-b feature-pr, e aqui eu vou criar uma pasta chamada .github e dentro da pasta .github eu vou criar um arquivo chamado pullrequesttemplate.md. Funciona com letra minúscula também, tá? E aqui eu vou colar aquele exemplo de pull request que eu peguei lá naquele site, vou salvar aqui, vou dar um git add ponto, vou colocar aqui github commit-m add pull request template.

**[03:59]** Aqui pra mim, opa, aqui pra mim, e agora que eu fiz isso, o que vai acontecer? Eu vou dar um git push-origin-feature-pr Maravilha, cria essa feature, vou voltar aqui, por enquanto, obviamente esse template não vai funcionar, porque não existe o template nesse momento, então vou comparar, vou criar a minha pull request, vou dar um merge nela. Maravilha? Vou deletar o branch aqui, e agora, se você percebeu, tem uma pasta chamada .github com o meu template aqui dentro. Agora que eu já tenho o meu template aqui dentro, o que que nós vamos fazer aqui no final das contas vai ser o seguinte, nós vamos criar a nossa próxima pull request e ela deve vir com esse nosso template. Então vamos lá, eu vou chegar agora aqui em git checkout develop, vou dar um git branch-d feature-pr git pull-origin-develop feature-pr, agora eu vou criar a nossa primeira PR de verdade. Feature, vou chamar

**[05:48]** essa feature de feature supercontact, por exemplo, vou editar meu arquivo de contato, vou mudar ele aqui para supercontact, vou salvar, vou dar um git add .git commit-m, e eu vou colocar assim, add supercontact, o meu agente está desligado, ah não, até que não está. Agora vou dar um git push origin-feature supercontact aqui pra mim, subir esse meu camarada, e agora que o bicho vai pegar. Já apareceu aqui pra mim, caso eu queira criar a minha pull request e agora eu vou comparar, e olha só que maneiro galera, ele já aparece aqui pra mim, aquele template, e baseado nesse template eu já posso falar, ah isso aqui eu criei esse método de teste, eu fiz esses checkouts aqui, eu acho que é o x mesmo que a gente coloca, eu vou dar um create pull request, não é o x, eu acho que é o asterisco no meio, e aqui inclusive quem vai revisar essa parada pode até, por exemplo, marcar esses caras aqui, o que foi testado, o que não foi testado, e tudo mais. Então isso aqui acaba virando uma guideline para que todo mundo que vai criar uma nova PR tenha certinho aqui a

**[07:33]** descrição, seguir um template para facilitar a vida, inclusive para comunicar essa parada. Não sei porque eu coloquei x realmente galera, bom, mas ok, essa que é a nossa ideia principal quando nós estamos trabalhando aqui com templates de pull request, então a partir de agora suas pull request não vão ficar mais voando, você cria um template, a pessoa preenche esse template para poder submeter aí uma pull request pra você. Maravilha? Então essa que era a nossa ideia, um grande abraço e até o nosso próximo vídeo.

---

← [Criando nossa primeira PR](../m04-prs-e-code-review/f303-m04-a03-criando-nossa-primeira-pr.md) · [Iniciando com Code Review](../m04-prs-e-code-review/f303-m04-a05-iniciando-com-code-review.md) →
