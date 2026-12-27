---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Introdução"
aula: 9
titulo: "Ferramentas que vamos utilizar durante o curso"
duracao: "05:05"
status: transcrita
conteudo_id: 17385
video_id: "2b2a7fda-b6ac-42cb-8913-94a3b0c82894"
temas: []
---

# Ferramentas que vamos utilizar durante o curso

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Introdução](fc08-m01-introducao.md)

← [Ferramentas e IDEs](../m01-introducao/fc08-m01-a08-ferramentas-e-ides.md) · [Dinâmica da disciplina](../m01-introducao/fc08-m01-a10-dinamica-da-disciplina.md) →

## Resumo da plataforma

### Stack didático adotado
A base operacional escolhida combina Cursor e Cloud Code CLI. O Cursor entra como ambiente principal para interação com o código, debugging, chats rápidos e uso pontual do Agent Manager; o Cloud Code CLI entra como ferramenta principal para execuções mais orientadas por terminal e para partes específicas do fluxo. Essa escolha reduz a ambiguidade do curso, porque fixa uma referência concreta para demonstrações sem transformar a ferramenta em dependência conceitual. O objetivo é dar ao aluno um caminho estável de acompanhamento e, ao mesmo tempo, preservar a transferibilidade do método.

### Papel de cada ferramenta no fluxo
O Cursor cobre a camada de trabalho mais próxima do código-fonte: inspeção, edição, depuração e interações rápidas. Já o Cloud Code CLI será usado nas partes em que o fluxo depende mais de comandos, agentes e instruções operacionais específicas da interface de linha de comando. Retomando os workflows já discutidos, a divisão aqui não é teórica, mas instrumental: uma ferramenta serve melhor à supervisão e outra à execução estruturada. Essa separação ajuda a entender por que o curso usa uma combinação, e não uma única plataforma para tudo.

### Ferramentas complementares e demonstrações pontuais
OpenAI Codex, Google Antigravity, interface web e uso pelo celular aparecem como apoio, não como base principal. Eles entram para mostrar conceitos, comparar abordagens e evidenciar que o workflow não depende de uma marca única. Quando uma demonstração usar essas opções, o foco deve ser observar o padrão operacional reaparecendo em outra superfície. Isso reforça a ideia de convergência entre ferramentas já apresentada anteriormente.

### Convergência e portabilidade do workflow
A maior parte do que será implementado continua portável entre ferramentas porque workflows, prompts, agentes e skills tendem a reaparecer com nomes ou interfaces diferentes. Isso significa que o aluno não precisa contratar exatamente o mesmo stack para acompanhar o raciocínio técnico. Se uma plataforma suportar capacidades equivalentes, o fluxo pode ser reproduzido com adaptações pequenas de comando, interface ou sintaxe. A competência central continua sendo reconhecer a estrutura do processo, não memorizar botões.

### O que pode ser específico do Cloud Code
Alguns recursos, instruções de prompt e comportamentos operacionais usados nas demonstrações são específicos do Cloud Code no momento atual. Isso afeta principalmente a forma de invocar agentes, organizar certos workflows e aproveitar funcionalidades que ainda não chegaram com o mesmo nível de maturidade em outros CLIs. A consequência prática é simples: a ideia permanece transferível, mas a implementação literal pode mudar fora do Cloud Code. Quando isso acontecer, a adaptação deve preservar a intenção do fluxo, não a sintaxe exata.

### Como acompanhar com outra ferramenta
Acompanhar com outra IDE, CLI ou ambiente continua viável desde que você abstraia cada demonstração em três camadas: objetivo, mecanismo e comando concreto. Primeiro identifique o que a execução quer alcançar; depois observe qual capacidade da ferramenta está sendo usada; por fim, traduza isso para o comando ou interface equivalente no seu ambiente. Se a sua ferramenta não suportar exatamente o mesmo modo de operação do Cloud Code, a solução é reimplementar o passo com os recursos disponíveis, mantendo o mesmo resultado esperado. Esse raciocínio evita recomeçar do zero sempre que a interface muda.

### Custo e expectativa de setup
Grande parte dessas ferramentas é paga, mas isso não impede o acompanhamento do conteúdo. A escolha pedagógica do stack serve para padronizar as demonstrações, não para impor uma contratação obrigatória. O ponto decisivo é conseguir seguir os conceitos e reconhecer quais partes são universais e quais dependem de uma feature específica da ferramenta usada. Isso reduz ansiedade de setup, porque o aluno não precisa reproduzir exatamente o mesmo ambiente para aprender o processo.

### Critério de aprendizagem esperado
O resultado esperado não é sair operando meia dúzia de comandos decorados de uma ferramenta específica. O ganho real está em conseguir adaptar o workflow à empresa, ao domínio e à metodologia em que o desenvolvimento acontece. Retomando os pilares já estabelecidos, a ferramenta é apenas a superfície; o valor profissional está em entender a lógica por trás da delegação, da revisão e da execução. Quando o conceito está claro, trocar de plataforma vira ajuste operacional, não ruptura de aprendizado.

## Transcrição

**[00:01]** Bom, pessoal, eu falei agora aqui um pouco de ferramentas para vocês, mas eu imagino que você deva ter ficado aí se perguntando, ok, mas qual ferramenta, o que a gente vai usar no curso, tá? Pessoal, obviamente que eu tenho que escolher alguma coisa para utilizar. Tem um milhão de opções, como vocês viram, mas eu defini aqui que o que eu vou utilizar no curso vai ser o seguinte. Eu vou utilizar o cursor para interagir com o código, muito fazer debugging, chats rápidos e também mexer um pouco naquele agent manager que ele tem. Eu vou trabalhar também com o Cloud Code, o CLI, junto com o Cursor, tá? E também, depois eu vou mostrar para vocês a parte web, a parte do celular que eu estava tirando sarro aí de vocês. Também, eventualmente, vou mexer com o OpenAI com o Codecs, também com o Google Antigravity, que é um projeto legal, mas eu quero mais para mostrar alguns conceitos deles para vocês.

**[01:05]** E galera, eu não quero escrever nada em pedra aqui. Então, sempre quando tiver outra opção ou qualquer coisa que faça sentido ali eu mostrar, eu vou abrir e não tem aí. Mas, de forma geral, o ponto principal que a gente mais vai trabalhar durante esse curso, tá? É trabalhar com Cursor e trabalhar com Cloud Code CLI. Esses vão ser os dois principais caras que a gente vai utilizar aí no meio de toda essa história. Fechou? Agora, Eu acredito que todos vocês possam imaginar, mas grande parte de todas essas ferramentas são pagas. Você não tem obrigação nenhuma de fazer a contratação para acompanhar o curso. Agora, como eu disse para vocês desde o início, essas ferramentas estão convergindo para caramba para ir para o mesmo caminho. Então, hoje, muito do que eu consigo fazer no Cursor, eu consigo fazer quer dizer, no Cursor, muita coisa eu consigo fazer no VSCode, muita coisa eu consigo fazer no Google Antigravity, muita coisa que eu faço no Cloud Code CLI eu consigo fazer no CLI do Codex, tá?

**[02:14]** O Cloud Code, claramente, hoje em dia, ele está mais à frente de todos os CLIs, pelo menos no momento que eu estou gravando esse vídeo, ele está mais à frente, ele tem recursos mais bacanas, pelo menos na minha opinião, nesse momento. Agora, a gente vê... Muita gente vindo forte, o Google com o Gemini CLI, está vindo muito forte também. A OpenAI também com o Codecs, os caras melhorando muito. O Cursor também tem CLI. Então, está muita gente correndo. Então, é o seguinte... Essas ferramentas estão convergindo, tá? E muito do que a gente vai implementar, incluindo os workflows, eles vão ser baseados em prompts, em comandos, em agentes, skills, que grande parte dessas ideias elas já suportam, tá? Ou seja, muito do que você vai ver aqui, do que você vai fazer, você vai ser capaz de fazer isso, mesmo que você não esteja exatamente no cursor ou no Cloud Code.

**[03:14]** Agora, tem um ponto que é importante eu falar. Vai ter alguns recursos e algumas instruções específicas nos prompts, etc., que hoje são específicas do Cloud Code, tá? Mas é interessante que, normalmente, o que vira específico do Cloud Code, em seguida, acaba virando específico também do Codecs e dos outros, porque todo mundo acaba tentando manter sempre o mesmo padrão, tá? Mas, de forma geral, alguns agentes, workflows e coisas que a gente vai fazer, eu vou fazer utilizando o Cloud Code. Então, tem algumas coisas que vão ser mais específicas dele. Nada que, não necessariamente, você não consiga se adaptar na sua, ou se a sua IDE, a sua ferramenta, não suportar a forma de como o Cloud Code trabalha, você vai ter que implementar ou fazer de uma forma um pouquinho diferente, tá? Mas, o mais importante de tudo, na realidade, é você conseguir entender a ideia que está por trás. Porque quando você entendeu a ideia, aí a forma de implementar...

**[04:17]** acaba sendo cada vez mais simples, tá? O importante é o conceito e é o que eu digo aqui para vocês. Eu não quero que vocês saiam daqui com um marketplace do Cloud Code que eu fiz para vocês saírem da meia dúzia de comandos e desenvolver software. Eu quero que vocês sejam os caras capazes de fazerem isso para conseguir adaptar isso para a empresa que vocês trabalham, o domínio que vocês trabalham, a metodologia que vocês trabalham, no dia a dia ali que vocês trabalham, tá? Mas, de forma geral, Obviamente, eu tenho que ter uma escolha, eu escolhi essas ferramentas, são as que eu mais uso no dia-a-dia, que eu tenho experiência, que eu consegui já fazer bastante coisa e eu acredito que eu vou conseguir contribuir bastante aí para vocês. E é basicamente isso em relação a essa parte de ferramentas, galera. Vamos nessa!

---

← [Ferramentas e IDEs](../m01-introducao/fc08-m01-a08-ferramentas-e-ides.md) · [Dinâmica da disciplina](../m01-introducao/fc08-m01-a10-dinamica-da-disciplina.md) →
