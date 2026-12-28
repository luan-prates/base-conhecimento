---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Skills"
aula: 19
titulo: "Skill como comando e formatos de invocação"
duracao: "06:26"
status: transcrita
conteudo_id: 17547
video_id: "bf245b70-a19c-4363-b55d-6fde44abdd61"
temas: []
---

# Skill como comando e formatos de invocação

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Skills](fc08-m03-skills.md)

← [Utilizando nossa Skill](../m03-skills/fc08-m03-a18-utilizando-nossa-skill.md) · [Entendendo contexto da Skill de Next.js](../m03-skills/fc08-m03-a20-entendendo-contexto-da-skill-de-next-js.md) →

## Resumo da plataforma

### Skill como comando
Uma skill pode ser invocada não apenas por trigger semântico, mas também como slash command. No Cloud Code, isso transforma a skill em uma interface explícita de execução: em vez de esperar o modelo decidir usá-la, o usuário chama diretamente pelo nome. Essa convergência reduz a separação entre “comando” e “skill”, porque a mesma definição passa a servir tanto para automação contextual quanto para execução manual. Na prática, comandos tendem a virar skills reutilizáveis, enquanto comandos isolados ficam mais úteis apenas para casos muito específicos.

### Invocação manual versus invocação pelo modelo
Retomando o front matter já definido anteriormente, ele continua orientando a ativação automática pelo modelo. A diferença aqui é que a mesma skill pode ter dois caminhos de entrada: o modelo pode carregá-la durante a conversa, ou o usuário pode chamá-la explicitamente com `/nome-da-skill`. Essa distinção importa porque cada modo de invocação atende um objetivo diferente: automação contextual no primeiro caso, controle operacional direto no segundo. Escolher entre os dois não muda o conteúdo da skill, mas muda quem tem permissão para iniciá-la.

### `user invocable`
A opção `user invocable` controla se a skill pode aparecer e ser executada como slash command. Quando essa opção é desabilitada, a skill deixa de estar disponível para chamada direta pelo usuário, mesmo que continue existindo e possa ser usada internamente pelo sistema. Isso é útil quando a skill foi projetada para ser acionada apenas no fluxo automático do modelo, sem exposição como comando público. O efeito prático é restringir o acesso manual e evitar uso indevido ou execução fora do contexto esperado.

### `Disable Model Invocation`
`Disable Model Invocation` faz o inverso: impede que o modelo carregue a skill automaticamente durante a conversa. Nesse cenário, a skill continua podendo ser usada manualmente, desde que a invocação pelo usuário esteja habilitada. Essa configuração é adequada quando a skill deve funcionar como ferramenta explícita, acionada sob decisão humana, e não como parte da autonomia do modelo. O resultado é uma separação clara entre automação e comando manual.

### Combinação das permissões de invocação
As duas opções podem ser combinadas para definir exatamente quem pode iniciar a skill. Se `user invocable` estiver desabilitado, o usuário não chama por slash command; se `Disable Model Invocation` estiver ativo, o modelo não chama automaticamente. Isso cria uma matriz simples de controle: somente o modelo, somente o usuário, ambos ou nenhum, dependendo da configuração. Em ambientes com múltiplos usuários e skills sensíveis, esse controle evita exposição desnecessária e ajuda a impor o fluxo correto de uso.

### Argumentos em slash commands
Quando a skill é executada como comando, ela pode receber argumentos, funcionando de forma parecida com parâmetros de linha de comando. Esses valores permitem especializar a execução sem alterar a definição da skill, por exemplo informando caminhos, nomes ou opções de operação. A passagem de argumentos torna a skill mais operacional e previsível, porque o comportamento pode ser ajustado por entrada explícita do usuário. Isso aproxima o uso de skills do modelo mental já conhecido de CLIs e scripts.

### Ordem posicional dos argumentos
Os argumentos podem ser interpretados por posição. Se o usuário passar `A B C`, o índice `0` corresponde a `A`, o índice `1` a `B` e o índice `2` a `C`. Esse mapeamento posicional é simples, mas exige consistência entre a forma de chamar o comando e a forma como a skill consome esses valores. Quando a ordem é bem definida, os argumentos passam a funcionar como variáveis de entrada para a execução.

### `argument hint` e `type hint`
`argument hint` e `type hint` servem para explicitar como os argumentos devem ser fornecidos. Eles não mudam a lógica da skill, mas melhoram a usabilidade ao orientar o preenchimento e facilitar sugestões da interface. Em ferramentas como o Cloud Code, isso reduz ambiguidade na chamada do comando e ajuda o usuário a fornecer entradas no formato esperado. O ganho principal é ergonomia operacional, não mudança semântica da skill.

## Transcrição

**[00:01]** Bom, pessoal, seguinte, nós criamos essa nossa skill agora, certo? Mas o grande ponto no meio de toda essa história é o seguinte, se você perceber, a skill, como que ela foi chamada aqui? Eu escrevi o que eu queria, o Claudio, ele percebeu ele viu o Front Matter daqui e falou, bom, baseado em tudo que eu tenho, acho que esse cara vai me ajudar, e ele começou a trabalhar em cima disso, tá? Mas o que acontece no meio dessa história toda? Hoje em dia, eu posso fazer também um caminho um pouco ao contrário, tá? Que é o seguinte, eu posso, deixa eu limpar essa seção aqui, eu posso chegar nesse caso, estou falando especificamente do Cloud Code, não é um curso de Cloud Code, mas é importante você entenda que há a possibilidade também de você fazer isso, porque se você pensar bem, tudo acaba sendo prompt, tá? Que é o seguinte, se eu digitar um barra aqui e digitar agora aqui, ó, como que é o nome da nossa skill? É critical.

**[01:06]** Critical Review, você vai ver que essa minha skill virou um slash command dentro do meu Cloud Code. Ou seja, ela é uma skill, mas, ao mesmo tempo, ela é um comando. Então, o que eu tenho para dizer é que o comando de ontem é a skill de hoje. Eu acredito que, eventualmente, ao longo do tempo, sei lá, a gente vai parar de criar commands para os nossos comandos virarem skills, ou quando comandos forem coisas extremamente específicas, de forma geral. Mas, de forma geral, as nossas skills, elas podem ser executadas como comandos agora, aqui dessa forma, tá? E elas também podem receber argumentos. Então, eu posso passar argumentos e, como se eu estivesse passando parâmetros aqui para ela, e aí, baseado nesses parâmetros, eu sei como que isso pode acontecer, tá? Então, esse aí é um ponto importante.

**[02:11]** Um outro ponto aqui importante é o seguinte, quando nós estamos aqui na skill, especificamente aqui no Cloud Code, eu tenho uma opção de user invocable. O que isso significa? Às vezes, eu quero criar uma skill que somente o cloud pode chamar Ou seja, eu estou conversando e ele chama a skill. Quando eu coloco dessa forma, significa que eu não vou mais poder chamar ela diretamente pelo slash command. Deixa eu tentar fechar aqui. Vou abrir uma nova sessão somente aqui para você ver. Se eu colocar agora critical, está vendo que ela não aparece mais? Por quê? Porque eu bloqueei a chamada dessa skill por comando. Então, isso aí acaba facilitando quando eu quero evitar que um monte de gente saia chamando as minhas skills que não devem ser chamadas diretamente por um slash command. Ela tem que ser usada ali direto pelo modelo. Então, essa é uma opção.

**[03:25]** Tem uma outra opção aqui também, que é Model... Como é que é? Deixa eu lembrar... E a opção, na realidade, é Disable Model Invocation. O que isso significa? Que o modelo não pode carregar MinSkill. Entendeu? Então, é um pouco ao contrário do usuário carregar skill. Quando eu falo que o usuário não pode carregar skill, significa que ele não vai mais poder fazer aquela chamada, ou seja, diretamente com o slash command. Agora, quando eu desabilito o model invocation, significa que quando eu estiver escrevendo ali, o meu modelo não vai poder chamar a minha skill automaticamente, como aconteceu agora há pouco. Aí, no caso, ela poderia ser chamada apenas pelo camarada aqui, pelo critical, somente pelo comando. E se eu coloco user, invoca bom ou não, aí o usuário não vai poder chamar. Ele está atualizando em tempo real aqui para a gente. Então, essas são algumas outras opções que você pode ter. Isso aqui eu estou falando especificamente de parâmetros adicionais em relação a que você pode utilizar ali no Cloud Code. Como? Se o usuário pode invocar, muitas vezes isso pode funcionar como um comando. E, se isso pode funcionar como um comando, Isso significa que, quando eu coloco o Critical Review, eu posso passar argumentos. E aí, se eu for passar argumentos, eu posso usar isso aqui como arguments e falar, olha, utiliza os arguments usando a pasta dessa forma. Ou, se eu estou aqui, eu posso partir do princípio. Se eu colocar A, B e C, significa que aqui dentro vai ser

**[05:32]** O zero vai ser o A, o 1 vai ser B, o 2 vai ser C, porque ele vai seguindo essa ordem aqui dos argumentos, e isso aqui acabam virando ali variáveis. Eu também posso colocar aqui um type hint, um argument hint, para falar exatamente como é que eu estou imaginando aqui. E daí ele já acaba querendo facilitar a minha vida aqui, o meu cursor querido da vida aqui colocando. Mas eu acho que o ponto principal, isso aqui é detalhe de implementação de Cloud Code da vida, Mas o importante é que você entenda a ideia de Skills, tá? E a gente criou a nossa Skill aí em conjunto. Próximo vídeo eu vou mostrar uma outra Skill que eu criei, a gente não criou junto, mas eu quero que você veja e a gente brinque com ela em conjunto, tá bom? Então vamos nessa!

---

← [Utilizando nossa Skill](../m03-skills/fc08-m03-a18-utilizando-nossa-skill.md) · [Entendendo contexto da Skill de Next.js](../m03-skills/fc08-m03-a20-entendendo-contexto-da-skill-de-next-js.md) →
