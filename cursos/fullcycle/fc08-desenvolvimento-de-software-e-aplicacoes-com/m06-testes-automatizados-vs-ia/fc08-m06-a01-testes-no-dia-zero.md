---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Testes automatizados vs IA"
aula: 1
titulo: "Testes no dia ZERO"
duracao: "02:12"
status: transcrita
conteudo_id: 17574
video_id: "6facafb5-2788-449b-a0c9-ff0548f1fa77"
temas: []
---

# Testes no dia ZERO

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Testes automatizados vs IA](fc08-m06-testes-automatizados-vs-ia.md)

← [Navegando pela Skill](../m05-projetos-green-field/fc08-m05-a07-navegando-pela-skill.md) · [Falsa sensação de segurança](../m06-testes-automatizados-vs-ia/fc08-m06-a02-falsa-sensacao-de-seguranca.md) →

## Resumo da plataforma

### Testes no dia zero
Testes no dia zero significam iniciar o projeto com a infraestrutura mínima de testes já pronta para uso, em vez de deixar essa decisão para depois. O ganho inicial não está em ter muitos testes imediatamente, mas em criar as condições para que os testes certos possam existir desde o começo. Quando a IA entra no fluxo de desenvolvimento sem esse preparo, ela passa a gerar testes sem referência clara de escopo, convenção ou prioridade. Isso produz volume, mas não necessariamente qualidade.

### Framework de testes como contrato operacional
Um framework de testes operacional funciona como um contrato que delimita como os testes devem ser criados e executados no projeto. Esse contrato inclui o ambiente disponível, o estilo esperado de teste e o grau de detalhamento aceitável, mesmo quando essas regras ainda não estão formalizadas em um documento extenso. Sem esse ponto de partida, a IA preenche as lacunas com suposições próprias. O resultado tende a oscilar entre testes demais, testes de menos ou testes desalinhados com a estratégia real da equipe.

### Instruções claras para a IA
A IA gera testes úteis quando recebe contexto suficiente para decidir o que testar, como estruturar os casos e em quais situações aprofundar a cobertura. Dizer apenas “crie testes” delega uma decisão estratégica que deveria ter sido tomada antes pela equipe. Por isso, instruções claras precisam explicitar intenção, limites e critérios, não apenas a tarefa. Quanto menor a ambiguidade, menor a chance de a IA produzir uma suíte extensa e pouco valiosa.

### Granularidade de testes
Granularidade é o nível de detalhe com que os testes são escritos e distribuídos pela aplicação. Se a orientação for granular demais, a IA pode explodir a quantidade de casos e gerar centenas ou milhares de testes de baixo valor incremental. Se a orientação for ampla demais, ela pode produzir poucos testes e deixar comportamentos críticos sem cobertura. Dosar granularidade é decidir quanto detalhe faz sentido para o risco e para o custo de manutenção do projeto.

### Estratégia contextual de testes
Não existe uma única estratégia correta de testes para todas as empresas, porque o rigor necessário depende do domínio, do risco e da estrutura da organização. Um sistema simples pode aceitar uma abordagem mais enxuta, enquanto um banco exige critérios muito mais rígidos de validação. A presença de equipe de QA, o tipo de produto e o momento do projeto também alteram essa estratégia. A IA só consegue colaborar bem quando essa variação contextual é traduzida em orientação explícita.

### Risco de falsa segurança
Uma suíte grande de testes gerada rapidamente pode transmitir a impressão de cobertura sólida sem realmente proteger o sistema. Esse é o risco de falsa segurança: confiar no volume dos testes em vez de avaliar se eles verificam comportamentos relevantes. O exemplo de pedir testes de front-end e receber dois mil casos ilustra esse problema, porque quantidade não equivale a criticidade nem a boa seleção de cenários. Receber apenas 10 testes também pode ser insuficiente, se os critérios de escolha não estiverem definidos.

### Definir critérios antes de gerar testes
Antes de pedir que a IA escreva testes, é necessário definir critérios sobre o que merece cobertura, quando testar e qual nível de rigidez o projeto exige. Esses critérios variam entre empresas e até entre desenvolvedores, porque refletem contexto técnico e organizacional. Retomando o cenário de um projeto começando do zero, a diferença entre ter ou não esses critérios muda completamente a utilidade dos testes gerados. O valor inicial está menos em automatizar tudo e mais em orientar corretamente a automação.

## Transcrição

**[00:01]** Bom, pessoal, no nosso capítulo anterior a gente falou de quando nós começamos um projeto do zero, mas uma das coisas que a gente acaba enfrentando no dia a dia também são testes automatizados. Agora, o ponto importante é Se você trabalha com desenvolvimento, eu estou partindo do princípio que você trabalha com testes automatizados. E se você trabalha com testes automatizados, você deve saber que, no dia zero, você precisa estar ali, vamos dizer, com o seu framework de teste operacional. O que eu estou querendo dizer? Eu estou querendo dizer que, no dia zero, quando você começar a desenvolver com a IA, a IA tem que estar preparada para criar testes para você. O grande problema é que muita gente negligencia Essa parte, por quê? Porque ela já pensa que a IA é muito boa para criar testes. E ela é, mas desde que ela saiba o quê, como, quando, em quais situações, etc., criar os nossos testes. E eu estou dizendo isso porque eu já caí em muitas e muitas pegadinhas.

**[01:05]** Eu já criei e já fiz muitos testes de que deixa eu não informar nada pra IA sobre testes, ou deixa eu colocar isso parcial, ou deixa eu ser mais granular ou menos granular. Então, eu cheguei em momentos onde eu pedi pra IA criar alguns testes de front-end e ela criou dois mil testes. Ou chegou momentos onde ela criou 10 testes. Então, como que eu consigo dosar isso? Então, é importante lembrar que cada empresa tem uma forma de testar software. Cada empresa tem um nível de rigidez para testar software. Provavelmente, uma empresa que está fazendo projetos mais simples não vão ter um nível ali tão forte de como um banco. vai trabalhar com testes de software e etc. Também tem o que testar, quando testar, o que fazer. Muitas vezes a gente tem empresas que têm equipe de QA, então depende muito, tá? O fato é que quando nós vamos trabalhar com testes de software, aí ela tem que estar preparada e instruída para isso, e isso vai depender de empresa para empresa, desenvolvedor para desenvolvedor, e isso que eu quero trazer os pontos de atenção para que você consiga estar preparado para isso. Então, vamos nessa.

---

← [Navegando pela Skill](../m05-projetos-green-field/fc08-m05-a07-navegando-pela-skill.md) · [Falsa sensação de segurança](../m06-testes-automatizados-vs-ia/fc08-m06-a02-falsa-sensacao-de-seguranca.md) →
