---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Quick start"
aula: 11
titulo: "Gotchas e policies"
duracao: "05:27"
status: transcrita
conteudo_id: 17399
video_id: "8947b7ba-85cf-4578-9b44-89c7c963f9f1"
temas: []
---

# Gotchas e policies

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Quick start](fc08-m02-quick-start.md)

← [Testabilidade](../m02-quick-start/fc08-m02-a10-testabilidade.md) · [Evolução](../m02-quick-start/fc08-m02-a12-evolucao.md) →

## Resumo da plataforma

### Git policy para agentes
Uma Git policy para agentes transforma regras de segurança em instruções explícitas de operação. O ponto central não é ensinar Git do zero, mas impedir que a IA aplique hábitos genéricos perigosos, como `force push`, `hard reset` ou alterações de configuração sem pedido explícito. Esse bloco também define o formato esperado de commit, como conventional commits, para reduzir ambiguidade na hora de registrar mudanças. Quando a política é clara, o agente deixa de improvisar em operações com alto impacto no histórico.

### Restrições de comandos destrutivos
Comandos destrutivos precisam de proibição nominal, não de bom senso presumido. Regras como nunca usar `force push` na `main` ou `master`, nunca pular hooks com `--no-verify` e só usar `amend` quando for realmente seguro reduzem risco operacional imediato. A justificativa é simples: o custo de um erro em Git costuma ser maior do que o custo de uma instrução extra no arquivo. Em projetos assistidos por IA, esse tipo de restrição funciona como contenção de dano.

### Hooks como complemento ou substituição
Nem toda proteção precisa ficar no arquivo de inicialização; parte dela pode ser automatizada com hooks. Hooks permitem interceptar ações antes ou durante a execução de comandos, bloqueando comportamentos indesejados sem depender apenas de instrução textual. Isso é especialmente útil para linting, validações e políticas que devem ser aplicadas sempre, mesmo quando o agente não consulta o contexto com atenção suficiente. A combinação correta é: o arquivo registra a regra crítica, e a automação reforça o cumprimento quando possível.

### Gotchas e pitfalls recorrentes
Gotchas são armadilhas específicas do projeto que a IA tende a repetir porque não são óbvias a partir da estrutura do repositório. Em vez de documentar teoria ampla, o arquivo deve registrar erros observados na prática e convertê-los em exemplos acionáveis de certo e errado. Esse padrão melhora o comportamento do agente porque ataca falhas reais, não hipóteses abstratas. Retomando a lógica das regras restritivas já estabelecidas, aqui a diferença é que o foco sai da proibição geral e entra na pegadinha concreta do código.

### Pegadinhas em React e formulários
Em interfaces React, alguns erros aparecem de forma recorrente e merecem virar instrução explícita. Casos como propagação de clique em links, uso incorreto de elementos interativos dentro de `Next.js Link`, override indevido de refs do `react-hook-form` e wrappers HTML que não preservam `onChange` são exemplos de falhas que quebram comportamento sem parecerem graves à primeira vista. Quando esses pontos entram no arquivo com exemplos curtos, o agente passa a reconhecer padrões locais em vez de aplicar soluções genéricas. O valor está em registrar exatamente o que já deu errado naquele projeto.

### Notas operacionais estáveis do projeto
Além de policies e gotchas, o arquivo pode carregar observações curtas que alteram a execução técnica do trabalho. Exemplos típicos são compatibilidade de tipos de banco, necessidade de rodar `alembic upgrade head` após atualizar mudanças com migrations e a possibilidade de desenvolver o front-end isoladamente com MSW mocks. Essas notas só merecem entrar quando são estáveis e realmente mudam a ação do agente. Se a informação muda o tempo todo, ela deve sair do contexto inicial e ir para outro lugar.

### Tamanho e critério de inclusão
O limite útil do arquivo não é um número fixo, mas a capacidade de permanecer denso, estável e acionável. Um arquivo com cerca de 287 linhas pode ser adequado se cada bloco reduzir erro ou ambiguidade real; crescer sem critério só aumenta custo de manutenção e ruído. A pergunta correta não é “o que mais cabe aqui?”, mas “o que é útil para o projeto e não muda toda hora?”. Esse critério separa contexto operacional de inventário frágil.

### Documento vivo orientado por feedback
Retomando o arquivo de inicialização já definido anteriormente, a evolução relevante aqui é tratá-lo como mecanismo de governança contínua. Sempre que a IA repete um erro perigoso no Git, quebra um padrão de formulário ou ignora uma particularidade operacional, a correção deve virar policy, gotcha ou automação complementar. Esse ciclo transforma falhas recorrentes em regras concretas e reduz a necessidade de intervenção manual futura. Um documento vivo não cresce por acumulação aleatória; ele melhora por refinamento guiado por erro observado.

## Transcrição

**[00:01]** Bom, pessoal, pode parecer bobeira, mas é bastante coisa e detalhes em relação a testes. Por isso que eu disse para você, são coisas básicas? São. É um arquivo simples? É. Todo mundo sabe que inicializa? Sabe. Mas, cara, assim, tomar um cuidado e olhar com carinho esse cara, dá um baita trabalho e toma tempo, tá? Então, toma tempo e é um documento realmente vivo e a gente vai falar um pouco mais sobre a evolução desse cara, tá? Outra coisa interessante aqui é Git Policy, tá? Aqui, commit, como é que é o commit? É conventional format. Daí, eu coloquei git commit menos any short description e a descrição detalhada, se tiver muitas alterações de arquivo. Coloquei um detalhe muito simples e aqui, nunca.

**[00:52]** Mude, dê um git config, nunca rode comandos destrutivos como force, push, hard reset, without explicit request, skip hooks, ou seja, não pode dar um skip nos hooks na hora de rodar os commits, use somente o amend, somente se realmente for safe, ou seja, caso possa dar um problema de conflito muito grande, provavelmente ele vai dar um merge, e também nunca dê um force, push no main, no master, ou coisas desse tipo. Por que eu coloquei isso aqui? Foram, basicamente, algumas regras de segurança, porque eu vi que a IA estava rodando alguns comandos meio perigosos no Git. E existem formas de resolver isso, inclusive, sem estar, por exemplo, no CloudMD. Você pode trabalhar com hooks, que na hora ou antes de chamar uma ferramenta, ela pode rodar esse hook e você consegue travar antes dela fazer aquele tipo de comando, tá? E a gente vai falar disso, inclusive. Então, muitas vezes, algumas coisas não precisam estar no Cloud MD, desde que você tenha maneiras de lidar de forma automatizada com isso. Por exemplo, você pode ver que eu não coloquei nada de linting aqui.

**[02:04]** Por quê? Porque existe outra forma de você garantir toda essa parte de LinkedIn sem ter que mexer nesse arquivo, porque aí ela não precisa ficar cuidando disso por conta de alguns hooks, por exemplo, tá? Aí depois a gente vai falar disso. E agora... Tem um outro ponto que é super importante que você olhe, que é o seguinte, como um react pitfalls. Então tudo que a gente fala pitfalls são aquelas pegadinhas, os gotchas que normalmente vão acontecendo. O que acontece, galera? Toda hora que nós estamos desenvolvendo, você começa a perceber que a IA está fazendo uma besteira em um determinado arquivo. Ou ela está fazendo aquele negócio errado sempre, né? E você quer dar uma direção que, para ela evitar fazer aquele problema, né? Então, faça da seguinte forma. Então, aqui tem um dos problemas. Clique a Propagation em Links. Interactive elements inside Next.js. Link must install Propagation. E aqui tem um exemplo desse cara aqui.

**[03:05]** Ah, react-hook-form-refs, você não pode fazer o override desse cara aqui. Então, está errado, aqui está certo, da forma como lá está. Ou seja, a custom on-change-handlers. Quando você está criando um componente para o wrapping-html, você tem que suportar o on-change e custom tal. Por que tem esse cara aqui? Porque durante o desenvolvimento do projeto, foi visto esses tipos de erro que estavam acontecendo. E aí, uma das formas de resolver isso, para acabar com esses tipos de problema, é o quê? Você simplesmente dá um exemplo para ele tomar cuidado. Basicamente, é isso aqui. E agora, embaixo, eu gosto sempre de colocar algumas notas que valem a pena... Aquela tipo assim, conhecimentos gerais que são importantes. Por exemplo, para os tipos de banco de dados, use esse cara aqui com esse tipo para compatibilidade. After pooling sempre roda o Docker exec, a Lambic upgrade head, after pooling changes with migration.

**[04:14]** E aqui front-end, ele can be developed independently using MSW mocks, ou seja, eu não preciso do back-end para rodar o front-end desse sistema, basta mudar uma variável de ambiente para true, onde ele não vai mais fazer a chamada do back-end, ou seja, e os mocks estão aqui dentro. Então, se você perceber, está com um arquivo de 287 linhas. A ideia é esse arquivo não ser muito maior do que isso. Tem muita gente que fala até 500 linhas. Mas vai variar bastante, tá? Agora, o grande... Acho que o maior ponto que eu quero que você compreenda nesse aspecto é o que você tá colocando aqui e que é útil pro projeto e que não fica mudando toda hora. Se você olhar aqui, massivamente, tudo que tem aqui não muda toda hora, tá? E se mudar o tempo inteiro é porque não deveria estar aqui, deveria estar essa parada em outro lugar. Agora, O que mais que você sempre tem que tomar cuidado e saber? Que esse documento ele é vivo. Então, a gente vai falar um pouquinho mais sobre evolução no próximo vídeo. Então, vamos nessa!

---

← [Testabilidade](../m02-quick-start/fc08-m02-a10-testabilidade.md) · [Evolução](../m02-quick-start/fc08-m02-a12-evolucao.md) →
