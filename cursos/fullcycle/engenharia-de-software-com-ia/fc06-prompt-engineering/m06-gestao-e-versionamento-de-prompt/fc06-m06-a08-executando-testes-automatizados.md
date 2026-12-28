---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Gestão e versionamento de prompt"
aula: 8
titulo: "Executando testes automatizados"
duracao: "08:52"
status: transcrita
conteudo_id: 16722
video_id: "38c22f48-8151-4123-94e8-584298412e2c"
temas: []
---

# Executando testes automatizados

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Gestão e versionamento de prompt](fc06-m06-gestao-e-versionamento-de-prompt.md)

← [Visão geral com prompt.yaml](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a07-visao-geral-com-prompt-yaml.md) · [Exemplo prático com Agent Code Reviewer](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a09-exemplo-pratico-com-agent-code-reviewer.md) →

## Resumo da plataforma

### PyTest como camada de segurança para prompts
Prompt de aplicação precisa entrar na rotina de testes do projeto porque ele também pode quebrar por erro estrutural. O uso de PyTest aqui não serve para medir qualidade semântica da resposta; serve para impedir falhas básicas de contrato antes que elas cheguem ao código em execução. Essa automação transforma o prompt em um artefato verificável, com feedback imediato quando alguém altera campos, caminhos ou variáveis. O ganho principal é reduzir erros bobos que, em produção, viram falha funcional.

### Validação automatizada de YAML e do registry
Retomando a estrutura já organizada com `registry.yml` e `prompt.yml`, o primeiro passo é carregar os arquivos YAML e validar sua sintaxe. Isso cobre tanto o `registry` quanto os arquivos individuais de prompt, porque qualquer erro de formatação já inviabiliza o restante do pipeline. A checagem existe para falhar cedo: se o YAML não é válido, não faz sentido seguir para renderização ou execução de casos de teste. Em projetos maiores, essa validação evita que uma alteração simples de indentação quebre o sistema silenciosamente.

### Verificação de caminhos declarados no registry
O `registry` pode estar sintaticamente correto e ainda assim apontar para um arquivo inexistente. Por isso, um teste separado confirma se cada caminho declarado realmente existe dentro da pasta de prompts. Essa verificação protege contra renomeações, movimentação de arquivos e referências desatualizadas, que são comuns quando o acervo cresce. O erro deixa de aparecer só em runtime e passa a ser detectado no momento do commit ou da CI.

### Checagem da estrutura mínima do prompt
Depois de carregar os prompts, o teste valida a presença dos campos obrigatórios, como `id`, `version`, `template` e `input variables`. A ideia não é reexplicar o contrato do `prompt.yml`, mas garantir que ele continue sendo respeitado em todas as versões do acervo. Quando um desses campos some, o prompt deixa de ser consumível de forma previsível pelo código e pelos testes. Essa checagem funciona como um schema mínimo implementado no próprio conjunto de testes.

### Consistência entre variáveis declaradas e variáveis usadas
Um dos erros mais frequentes em prompts estruturados é declarar uma variável no `input` e não usá-la no `template`, ou usar no `template` uma variável que não foi declarada. O teste compara esses dois lados do contrato para detectar nomes errados, placeholders esquecidos e diferenças de grafia que parecem pequenas, mas alteram o comportamento final. Em Python, isso aparece com clareza quando o template é tratado como `f-string` ou mecanismo equivalente de substituição. O objetivo é garantir que toda variável necessária exista e que nenhuma variável declarada esteja sobrando sem motivo.

### Renderização do template com inputs de teste
Retomando os casos declarativos em `prompt.tests.yml`, cada teste fornece um conjunto concreto de entradas para renderizar o `template`. O processo consiste em pegar o prompt escolhido, injetar os valores do caso de teste e montar a versão final que seria usada pela aplicação. Essa renderização é o equivalente prático da compilação estrutural do prompt: ela confirma que o template aceita os inputs esperados sem quebrar. Se faltar variável ou houver placeholder inválido, a falha aparece imediatamente.

### Asserções estruturais com `expectContains`
Depois de renderizar o prompt, o teste verifica se certos trechos esperados aparecem no resultado final usando algo como `expectContains`. Essa asserção não avalia se a resposta da LLM será boa; ela apenas confirma que a montagem do prompt preservou informações essenciais do cenário de teste. Se um valor de entrada deveria aparecer no texto final e não aparece, há um problema de parsing, substituição ou estrutura do template. É uma validação simples, mas muito eficaz para detectar regressões grosseiras.

### Falhas típicas e leitura do erro
Quando uma variável declarada deixa de ser usada, o teste falha porque o contrato entre metadados e template foi quebrado. Quando um valor esperado, como uma palavra específica do cenário, não aparece após a renderização, a falha indica que a substituição não ocorreu como deveria ou que o template foi alterado de forma incompatível. Esses erros são valiosos porque apontam problemas objetivos e reproduzíveis, sem depender de interpretação subjetiva. O resultado é um ciclo de correção rápido: alterar, rodar `pytest`, corrigir e validar novamente.

### Entrada dos testes de prompt na CI
Inserir esses testes na suíte automatizada do projeto institucionaliza a governança dos prompts desde o dia zero. A cada mudança, a esteira pode validar sintaxe, caminhos, campos obrigatórios, variáveis e renderização antes de aceitar o merge. Isso evita perder controle quando o número de prompts e versões começa a crescer. A ferramenta específica pode variar, mas a disciplina permanece: prompt sem teste estrutural vira dívida operacional.

## Transcrição

**[00:01]** Bom pessoal, no vídeo anterior a gente falou nesses formatos onde a gente pode ter o meu prompt.yml, o prompt.testes.yml e como é que funcionam nesse caso agora aqui esses testes, tá? Como eu falei pra vocês, prompt é software. E se ele é software, eu preciso garantir que minimamente testes, entre aspas, de unidade eles possam rodar aqui. Ou até mesmo testes utilizando um ALLM também possam ajudar. Mas a ideia aqui não é verificar a qualidade, mas sim garantir que o que eu estou falando para entrar e o que vai sair tenha uma consistência, porque senão a coisa pode dar ruim. Beleza? Inclusive, isso acaba validando o nosso registry e coisas desse tipo. Então, nesse nosso caso aqui, se você olhar, eu tenho uma pasta de testes aqui, que poderiam ser meus testes automatizados. E se você olhar aqui o meu teste.prompts, você vai perceber que nesse caso aqui, trabalhando com Python, eu estou usando o PyTest para realizar os meus testes, e você vai perceber que eu tenho algumas coisas interessantes. Uma das coisas é, ele vai fazer o carregamento aqui do meu YAML, ele vai verificar a sintaxe, do meu registry, para garantir que o meu registry também esteja ok, porque nesse caso eu estou trabalhando o registry como a YAML também. Outra coisa que eu vou fazer é testar para verificar se todos os meus arquivos que estão nos meus prompts têm um formato YAML válido, porque se estiver inválido, também já não vai passar ali para mim.

**[01:34]** Beleza? Outra coisa aqui é outro teste, outro caso de testes importantes, que é verificar se o arquivo que a gente está definindo lá no registry, ele realmente existe dentro da nossa pasta de prompts. Beleza? Então, isso aí é importante também para a gente saber. Outra coisa importante aqui também é que a gente consegue agora pegar todos esses nossos prompts e conseguir retornar. Por que eu preciso desse getAllPrompts aqui somente para você ver? Porque na hora que a gente começar a rodar os testes, eu vou poder fazer o seguinte, olha só que interessante, eu vou poder verificar a estrutura do meu prompt, Legal? Carregando esse cara. Nesse caso aqui, eu consigo verificar se ele tem id, se ele tem version, se ele tem template e se ele tem input verbos, que é basicamente o que eu coloquei aqui. Ele tem que ter esses caras aqui. Se ele não tiver, é porque vai dar ruim ali pra gente. Beleza? Então, estou garantindo que esses campos existem. Se estiverem faltando, ele vai retornar erro aqui pra gente.

**[02:47]** Outra coisa interessante aqui também é para verificar as consistências de variáveis aqui no final das contas. Ou seja, se as variáveis que eu tenho aqui no meu input do meu prompt, elas estão realmente batendo com as variáveis que estão sendo utilizadas no prompt. E acredite, galera, isso é mais comum do que você pode imaginar. Você... faltar a variável, você colocar o nome errado, todo esse tipo de coisa pode gerar uma catástrofe dentro do seu programa. E é uma catástrofe mesmo, porque é uma letra errada, o nome de uma variável errada, você pode estar imprimindo algo ou não imprimindo informação importante que a LLM vai utilizar. E lembrando que a LLM precisa de informação.

**[03:36]** Beleza? Então, a gente tem essa opção. Inclusive, ele traz aqui para a gente se existe alguma variável que não está sendo utilizada ali para a gente. E aqui também a gente verifica se essa variável que a gente está utilizando, nesse caso fString, porque ela vai, nesse caso aqui de Python, ela vai ser substituída dessa forma aqui. Então, basicamente, é mais uma forma de você conseguir trabalhar. Quando eu testo isso aqui, a gente vai ter algumas coisas interessantes, que é o quê? Verificar os caminhos, Eu também vou pegar o caso de teste agora, e agora a gente entra num outro momento, certo? Porque até agora a gente estava analisando o que está aqui.

**[04:29]** Agora, a gente entra para analisar e para ele rodar os meus casos de teste no meu prompt. E o que, nesse caso, são os meus casos de teste aqui nesse meu ponto? Ele vai pegar o caso de teste, qual é o prompt, quais são as informações do prompt e qual é o nome do meu caso de teste aqui. E, baseado nisso, o que ele vai fazer? Ele vai pegar as variáveis eu preciso, beleza? E vai prover essas variáveis, ou seja, no final das contas, ele vai fazer a verificação se essas variáveis existem. E agora, de forma geral, o que ele vai fazer? Ele vai fazer a substituição dessas variáveis dentro do próprio prompt, ou seja, ele vai renderizar esse prompt com essas variáveis ali.

**[05:24]** E uma vez que ele faz a renderização desse prompt, ele vai conseguir verificar se existe o resultado que a gente estava querendo. Nessa parada aqui que é o meu expectContains. Então, basicamente, o que eu estou colocando aqui, no final das contas, é uma forma de eu testar para garantir que as variáveis existem, que elas estão sendo parciadas dentro do meu prompt, que nesse caso é o meu template, E se, depois de parciada essas variáveis, se elas estão, né, essas variáveis ou outras palavras, se elas estão entrando como output nos meus casos de teste aqui pra mim, tá? Então, isso aí pra mim é um dos pontos mais importantes porque, no final das contas, o que eu tô falando em compilar meu prompt é pegar input baseado em um caso de teste, jogar esse input e verificar, uma vez que eu faço o parsing desse meu prompt, o que vai acontecer no final das contas, ele vai verificar se tem as informações que eu queria no final do dia. E dessa forma, eu consigo garantir que... Consigo garantir não, vamos dizer assim, eu consigo minimizar erros bobos que eu posso ter para trabalhar com os meus prompts.

**[06:48]** garantindo sempre aqui pra você o seguinte, galera, a importância, que eu não preciso nem ficar falando pra vocês, de a gente ter prompts que estão rodando, tá? Então, nesse nosso caso aqui, o que eu vou fazer? Eu vou rodar um Python, Python não, eu vou... eu vou, eu posso rodar aqui um PyTest direto, testes, teste.prompts, e aqui, ó, ele executou os meus testes aqui pra mim. Basicamente, é isso que acabou de acontecer. Agora, vamos imaginar que eu chegue nesse meu prompt aqui, tá? E eu vou remover a linguagem, um campo de linguagem aqui pra mim. Vou salvar, vou executar... E aqui, ele já trouxe um erro aqui pra mim. Ou seja, eu falei que tinha uma variável de input e eu não utilizei essa variável. Então, desde esses detalhes até garantir que os meus casos de testes estejam. Vamos imaginar que eu estou querendo que tenha aqui a palavra Wesley.

**[07:50]** E quando eu rodar meu prompt, meu caso aqui, a gente vai ter esse problema, porque tá faltando problemas, tá faltando... tá dando erro aqui pra mim por conta dessas mudanças que eu acabei fazendo. Beleza? Então, isso aqui, galera, só de entrar na sua suíte de testes automatizados, já vai te dar uma super paz de espírito pra garantir que os prompts que você declarou estão realmente estruturados. Uma coisa que eu quero garantir para você, se você não tomar cuidado da forma de como você traqueia, organiza, testa os seus prompts no início de um projeto, na hora que você começar a ter bastante desses prompts, bastante mudanças, e o seu projeto for crescendo, você vai perder o controle do seu projeto. Então, tente organizar isso já no dia zero, como um padrão.

**[08:39]** Independente se você for trabalhar dessa forma como eu coloquei, se você vai trabalhar com banco de dados, não interessa. O ponto importante aqui é que você tenha uma prática clara de como isso vai ser trabalhado e gerenciado.

---

← [Visão geral com prompt.yaml](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a07-visao-geral-com-prompt-yaml.md) · [Exemplo prático com Agent Code Reviewer](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a09-exemplo-pratico-com-agent-code-reviewer.md) →
