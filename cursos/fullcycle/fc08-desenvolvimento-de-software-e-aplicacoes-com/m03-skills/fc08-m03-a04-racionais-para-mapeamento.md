---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Skills"
aula: 4
titulo: "Racionais para mapeamento"
duracao: "08:28"
status: transcrita
conteudo_id: 17523
video_id: "5524acba-1d19-4a19-90e3-55ea9181d944"
temas: []
---

# Racionais para mapeamento

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Skills](fc08-m03-skills.md)

← [Mapeamento de Skills em um projeto](../m03-skills/fc08-m03-a03-mapeamento-de-skills-em-um-projeto.md) · [Racionais para Linguagens, Frameworks e Ferramentas](../m03-skills/fc08-m03-a05-racionais-para-linguagens-frameworks-e-ferramentas.md) →

## Resumo da plataforma

### Entendimento do tipo de projeto
O mapeamento de skills começa pela classificação do projeto. Retomando o critério inicial já estabelecido, a diferença agora é usar essa leitura para separar necessidades amplas de necessidades prescritivas: back-end, front-end, mobile, full-stack ou estruturas híbridas como Next.js exigem conjuntos distintos de orientação. Essa identificação não serve apenas para nomear a stack; ela delimita onde a IA precisa de repertório conceitual e onde precisa de regras explícitas. Um monorepo com áreas separadas, por exemplo, pode demandar skills diferentes para cada camada.

### Skills de habilidades amplas
Habilidades amplas são skills orientadas por conceitos, não por frameworks ou ferramentas específicas. Uma skill de `front-end design` não precisa ensinar React, Vue.js ou Tailwind; ela atua no nível de decisões de qualidade, como organização da interface, clareza visual e prevenção de conflitos de entendimento. O mesmo raciocínio vale para engenharia e arquitetura: a skill pode verificar boas práticas, uso de SOLID, aderência a uma arquitetura conhecida, padronização de nomes e presença de testes automatizados. Esse tipo de skill funciona como um filtro de qualidade que acompanha a execução, mesmo sem prescrever uma implementação única.

### Como habilidades amplas orientam a IA
Quando a IA recebe uma tarefa de desenvolvimento, uma skill ampla injeta critérios de avaliação e execução no processo. Em vez de apenas gerar código, ela passa a considerar perguntas estruturais sobre qualidade do software, consistência e manutenção. Isso aumenta a chance de a solução respeitar práticas desejáveis do domínio, especialmente em tarefas de back-end ou front-end nas quais a tecnologia pode variar, mas os princípios continuam válidos. O foco está em orientar decisões, não em impor uma convenção rígida.

### Guidelines como instruções afirmativas
Guidelines são uma categoria mais específica e prescritiva do que habilidades amplas. Enquanto a skill conceitual sugere, questiona e ajuda a analisar, a guideline define como algo deve ser feito para seguir uma convenção. Nomes como `Web Design Guidelines`, `Go Development Guidelines`, `Python Development Guidelines` e `Next.js Guidelines` indicam exatamente esse papel: transformar expectativa em regra operacional. Guidance, nesse contexto, é o efeito prático da guideline sobre o comportamento do agente.

### Diferença prática entre conceito e regra
A distinção central está no grau de liberdade. Boas práticas de front-end representam um direcionamento conceitual: a IA avalia opções e escolhe com base em princípios. Já uma guideline específica diz, de forma afirmativa, qual padrão seguir, reduzindo ambiguidade e aumentando previsibilidade. Essa diferença importa porque nem todo problema deve ser resolvido com abstração; em muitos casos, a IA precisa obedecer a convenções locais do projeto.

### Guidelines específicas do projeto
Projetos reais acumulam padrões de arquivo, convenções internas, restrições de legado e decisões históricas que não aparecem em skills genéricas. Em software legado, é comum haver partes modernizadas convivendo com trechos antigos, o que exige instruções explícitas para evitar decisões inconsistentes. Uma guideline específica do projeto registra essas regras e força a IA a respeitar o contexto real em vez de aplicar apenas boas práticas genéricas. Isso é especialmente útil quando a equipe já conhece os problemas recorrentes e quer impedir que eles se repitam.

### Combinação entre skill ampla e guideline
As duas categorias não competem; elas se complementam. A skill ampla oferece repertório conceitual para avaliar qualidade, enquanto a guideline restringe a execução às convenções exigidas pelo projeto. Em termos práticos, a IA pode usar princípios gerais de front-end ou back-end e, ao mesmo tempo, obedecer ao padrão de nomes, à organização de arquivos e às exceções impostas pelo legado. O mapeamento fica mais preciso quando essas duas camadas são separadas conscientemente.

## Transcrição

**[00:01]** Bom pessoal, então vamos lá, racional para a gente fazer um mapeamento. E o que é esse racional? Eu só estou querendo, na realidade, trazer para você uma forma de você encontrar uma linha de raciocínio para você conseguir exercitar sua mente e falar, são dessas skills que eu estou precisando para aquele meu projeto. Então, a primeira coisa que normalmente você vai fazer é definir e entender o seu projeto. É um projeto back-end, front-end? É um projeto mobile? É um projeto full-stack? Ou seja, é um projeto que tem... Vou dar um exemplo bobo, uma pasta back-end, que tem todos os arquivos de back-end, uma pasta ali de front-end, que tem tudo no front-end, um monohapple ali, por exemplo, ou, além disso, você pode ter projetos back-end e front-end, sei lá, um next.js, por exemplo, que tem toda a parte do front-end, mas o next.js tem um back-end também ali por trás dele.

**[00:58]** Somente de você entender esse tipo de coisa, você já começa a mirar quais são skills que podem ser mais gerais com aspectos focados em back-end, front-end ou full stack. A gente vai chegar lá nessas skills, eu vou mostrar sites, eu vou dar exemplos de skills, mas somente para você pensar e gerar uma separação aí na sua mente. Uma vez que você analisou isso, a gente tem que pensar, existem skills que têm habilidades amplas, com habilidades conceituais. O que isso significa? Significa que isso não é específico necessariamente, de um framework. Não é específico de algo de execução de uma determinada ferramenta. Ou seja, são habilidades que fazem com que você, de uma forma alto nível, tenha um conhecimento interessante para você conseguir executar determinado tipo de tarefa. Por exemplo, front-end design. Isso aqui é uma skill, tá?

**[02:08]** Agora, quando eu estou falando de front-end design, não necessariamente aqui eu estou falando em React, em Vue.js, eu estou falando num componente X, eu estou falando de, sei lá, Tailwind ou qualquer coisa desse tipo. O que eu estou querendo dizer aqui é que provavelmente um skill desse tipo vai trazer boas práticas para você trabalhar com front-end. E quais podem ser essas práticas? Cara, você sempre vai ter que pensar duas vezes na hora que você vai criar os elementos na tela. Tente não gerar conflito de pensamentos na hora que você vai trabalhar assim e assim assado. Quando você tem que criar alguma coisa, pense antes. Será que vale a pena fazer dessa forma? Ou você acha que vale seguir boas práticas assim e assim? Se você olhar, são habilidades mais de alto nível. Então, sei lá, uma habilidade de alto nível de um engenheiro de software, de um arquiteto de software. Cara, eu não vou ficar pensando em detalhes, às vezes, de implementação, mas eu vou pensar, o software segue boas práticas? Ele está utilizando o solid?

**[03:19]** Ele está seguindo uma estrutura ou algum tipo de arquitetura conhecido? Ele tem conceitos de clean code? Ele está utilizando padronização no nome dos arquivos? Esse projeto tem testes automatizados? Então, são todas perguntas que uma skill pode fazer ou a gente fazer. E, baseado nisso, o que vai acontecer? Na hora que ele for desenvolver um software, ele vai falar, cara, eu tenho uma skill aqui de uma habilidade ampla que vai me ajudar a analisar um projeto de boas práticas. Então, muitas vezes, eu preciso de boas práticas para desenvolvimento back-end. O que significa? Na hora que eu falar preciso desenvolver um software back-end assim, assim, assado, essa skill vai ser ativada e vai pegar todos esses aspectos importantes de desenvolvimento para colocar ali em prática. Então, isso aqui são habilidades amplas, ou seja, ela não tem necessariamente a ver com uma tecnologia, mas ela traz conceitos por trás que vão ajudar nesses tipos de aspectos. E depois a gente vai ver algumas dessas Skills, somente para ficar um pouco melhor para que você consiga ver.

**[04:32]** E um outro ponto interessante é Guidelines. Então, são outras categorizações que a gente pode pensar em relação à Skills. Por que eu estou dizendo de Guidelines aqui, galera? Porque uma habilidade ampla aqui, ela pode falar, você é assim, você é sado, você vai criticar isso dessa forma, a análise que você vai fazer vai ser mais conceitual, vai ser isso, vai ser aquilo. Agora, quando a gente está falando em Guidelines, A gente está falando muito, inclusive, de algo chamado de, e você vai cada vez ouvir mais IA falar isso e outras pessoas, de Guidance. O que é Guidance, na realidade? É quando você guia para algo ser feito, certo? Ou seja, se você tem uma guideline, é porque, usando essa guideline, você vai ter uma guidance para você fazer alguma coisa. Então, quando eu tenho, sei lá, um Web Design Guidelines, eu tenho um Go Development Guidelines, um Python Development Guidelines, um Next.js Guidelines e etc., o que isso acaba significando? Ali no meu ponto importante, que é, quais são pontos aqui que eu tenho que seguir na hora que eu vou trabalhar. Ou seja, quais são as regras que eu tenho que utilizar para eu seguir um tipo de convenção. Então, isso são guidelines. Elas vão trazer não só boas práticas, mas ela vai trabalhar de uma forma mais afirmativa

**[06:13]** de como você deve fazer, ou seja, uma habilidade ampla eu posso questionar, tá, e dar dicas e dar formas ou sugestões de como eu consigo analisar e desenvolver um software utilizando capacidades ali de front-end e tudo mais, ou seja, podem ter algumas guidelines ali, podem ter, não tem problema nenhum, tá, mas existem casos específicos que a guideline é muito forte, ou seja, ela não é algo tão amplo, ou seja, eu tenho uma guideline ali específica para aquele tipo de aspecto. Então, isso aí é muito importante para facilitar, inclusive, a IA conseguir seguir exatamente aquilo que você está mandando. E, nesse aspecto, o que eu já digo para você? A sua por exemplo, o projeto que você está trabalhando, provavelmente os padrões de arquivo, os problemas legados do seu software, os problemas que você já passou no seu software, as convenções que você utiliza no seu software, ou acontece muito em software legado de uma parte do software está sendo modernizada e a outra parte do software está em um formato diferente. Então, quando você cria uma guideline específica para o seu projeto, Nessa skill, você vai falar para a I.A. ser guiada dessas duas formas que existem, ou seja, você consegue forçar, de forma geral, a I.A. a utilizar essas guidelines para ela tomar as decisões na hora que ela está fazendo algo. Então, uma coisa é algo conceitual, boas práticas de front-end, outra coisa é

**[08:05]** O front-end, agora, você vai fazer dessa forma. É algo mais afirmativo, tá? Então, quando a gente está falando de guidelines, é o que vai guiar, dar a guidance ali pro agente de A, beleza? E o que eu vou fazer agora? Eu vou parar esse vídeo e a gente vai dar uma olhada nos últimos pontos ali de baixo pra gente seguir.

---

← [Mapeamento de Skills em um projeto](../m03-skills/fc08-m03-a03-mapeamento-de-skills-em-um-projeto.md) · [Racionais para Linguagens, Frameworks e Ferramentas](../m03-skills/fc08-m03-a05-racionais-para-linguagens-frameworks-e-ferramentas.md) →
