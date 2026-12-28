---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 7
titulo: "Gerando Gráfico de Acompanhamento"
duracao: "04:38"
status: transcrita
conteudo_id: 18117
video_id: "e622cf07-6067-4ae1-a0bb-92f4b90307ab"
temas: []
---

# Gerando Gráfico de Acompanhamento

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [Script de Geração para Calcular Acoplamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a06-script-de-geracao-para-calcular-acoplamento.md) · [Aprofundando nos Detalhes](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a08-aprofundando-nos-detalhes.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior eu falei para vocês de acoplamento eferente, aferente, a gente viu esses números aqui e é muito bonito ver números, mas e no dia a dia? O que eu vou fazer agora aqui? Então eu preciso entender um pouco melhor, lembra que eu falei para vocês em relação à main sequence e etc, onde a gente tem uma linha... que, basicamente, quanto mais perto a gente estiver dela, mas a gente tem um equilíbrio ali entre acoplamento e abstração, né? Então, isso aí é muito útil pra gente ver. E eu tenho, e fiz um script aqui também, que pode, normalmente, também virar uma skill. E lembrando, né? Cada linguagem de programação, o script, na realidade, ele acaba sendo diferente, né? A não ser que você peça pra IA fazer isso de uma forma...

**[00:50]** sem ser determinística, ela vai conseguir fazer isso, mas vai gastar token pra caramba porque ela vai abrir todos os arquivos. Então eu recomendo que você faça isso de forma determinística, através de scripts. Você vai pedir pra IA gerar pra você o script pra ficar mais fácil e você pode ter uma skill que você pode pedir, olha, eu quero o gráfico de... de acoplamentos e eu quero que você compare a melhoria desse gráfico com o da semana passada de acordo com as mudanças que eu tive no Git. E aí a gente consegue ter a IA nos ajudando nesse processo, tá? Mas é muito claro que dependendo da linguagem é a forma de você verificar, tá? Não recomendo que você peça para a IA sair olhando tudo. Você pode, mas você vai gastar mais token e vai demorar mais.

**[01:38]** A gente tem formas de trabalhar com script determinístico para resolver. Então, eu estou trabalhando dessa forma. Se você já trabalha dessa forma, utilizando o próprio LLM, ela avalia e etc., vai funcionar também. Mas é importante que você saiba que, dependendo da história, trabalhar de forma determinística acaba sendo mais fácil. E você pode usar da IA para fazer essa geração de script. Esse script que você está vendo aqui, eu pedi para a IA gerar para mim. Beleza? Então, basicamente, foi isso. Bom, chega de conversa. Vamos olhar esse gráfico, tá? Eu vou passar uma introdução e depois a gente entra com ele um pouco mais a fundo ali pra gente, tá? Eu peguei esse gráfico e eu coloquei aqui no meu navegador pra ficar um pouquinho melhor, tá? Então, basicamente, tá? É um mapa de acoplamento dos nossos módulos.

**[02:28]** Cada ponto é um módulo do sistema. E daí, módulo... Vai depender muito de como você quer trabalhar. Ou se um módulo para você pode ser uma classe. Então, um módulo, componente, depende muito de como a semântica que você utiliza. E aqui, a gente combina, no final das contas, duas medidas. Num eixo, a gente tem, no eixo vertical, a gente tem, basicamente, a parte de abstração. Então, o A nosso, que é a abstração. Aqui vai para algo concreto e para cima algo mais abstrato. Então, basicamente assim, A gente vai nesse cara. Então, Esse eixo aqui, vertical, é sobre abstração.

**[03:16]** Já no caso, no eixo horizontal, a gente tem instabilidade, que a gente vai de estável para instável. Então, quanto mais estável a gente está desse lado, quanto mais instável a gente está desse lado aqui. Ou seja, a instabilidade vai do estável para o instável, a abstração vai do concreto para o abstrato. E se você olhar aqui no nosso gráfico, a gente tem essa linha que é gerada aqui para a gente. Essa linha é a famosa Main Sequence, que no final das contas é um gráfico plotado usando a fórmula de A mais I é igual a 1. Basicamente é isso. E esses pontos que a gente está vendo aqui, e eu vou trazer para vocês aqui no próximo vídeo com um pouco mais de calma, para esse vídeo não ficar gigante, é onde a gente tem aqui as nossas classes, os nossos componentes, e a gente começa a entender de onde está cada componente e o que a gente pode fazer no meio de tudo isso para...

**[04:18]** a gente melhorar o nosso sistema ou entender o nível de acoplamento que ele tem para criar um plano de refatoração, para a gente, inclusive, ter uma noção do que está acontecendo e, o mais interessante, colocar isso na prática tentando mudar essas bolinhas de lugar. Então, vamos fazer isso aí no próximo vídeo e entender um pouquinho melhor.

---

← [Script de Geração para Calcular Acoplamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a06-script-de-geracao-para-calcular-acoplamento.md) · [Aprofundando nos Detalhes](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a08-aprofundando-nos-detalhes.md) →
