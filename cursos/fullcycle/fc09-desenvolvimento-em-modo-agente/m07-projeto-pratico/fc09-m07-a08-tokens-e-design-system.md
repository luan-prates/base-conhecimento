---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Projeto prático"
aula: 8
titulo: "Tokens e Design System"
duracao: "03:51"
status: transcrita
conteudo_id: 17973
video_id: "583d85e3-25c9-456c-89a4-e6b6fde394cd"
temas: []
---

# Tokens e Design System

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Projeto prático](fc09-m07-projeto-pratico.md)

← [Guidelines de UI](../m07-projeto-pratico/fc09-m07-a07-guidelines-de-ui.md) · [Design System e AGENTS.md](../m07-projeto-pratico/fc09-m07-a09-design-system-e-agents-md.md) →

## Resumo da plataforma

### Referência visual como insumo operacional
Uma IA produz interfaces com mais consistência quando recebe referências visuais explícitas, em vez de depender apenas de descrições textuais vagas. Uma forma prática de fazer isso é importar uma versão anterior da aplicação em uma ferramenta de design e gerar variações das telas principais, como landing page, login, registro, biblioteca, upload, listagem, detalhes do vídeo e notificações. Essas telas passam a funcionar como alvo visual para implementação, reduzindo ambiguidade na geração do front-end.

### Design system como documentação executável
Retomando a ideia de documentação operacional já usada em `skill.md` e `AGENTS.md`, o design system cumpre aqui o papel de guiar decisões visuais da IA. Em vez de servir apenas para consulta humana, ele vira uma fonte estruturada de regras sobre aparência e composição de interface. Colocar esse arquivo dentro da pasta de documentação do projeto permite que o agente use a referência durante a construção de novas telas.

### Tokens de design
Tokens são a representação estruturada da identidade visual em elementos reutilizáveis, como cores, tons, fontes, estados, espaçamentos, botões e ícones. Eles existem para transformar decisões de design em parâmetros consistentes, legíveis e reaplicáveis pelo agente. Quando esses valores estão explícitos, a IA não precisa inferir estilos a cada tela e tende a produzir resultados mais uniformes.

### Componentização dos elementos visuais
Separar visualmente os componentes e seus detalhes ajuda a IA a entender como cada parte da interface deve se comportar. Isso inclui não só a aparência de botões e estados, mas também variações de layout, posições e elementos auxiliares como ícones. Quanto mais organizada estiver essa decomposição, maior a precisão do agente ao recombinar essas peças em novas páginas.

### Screenshots versus tokens
Screenshots também funcionam como referência, porque modelos multimodais conseguem comparar a imagem esperada com a interface gerada e iterar até chegar mais perto de um resultado pixel perfect. Ainda assim, tokens costumam ser preferíveis como base principal, porque são mais estruturados, mais fáceis de versionar e mais claros para orientar implementação repetível. A imagem ajuda na comparação visual; os tokens ajudam na execução consistente.

### Instruções de uso no `AGENTS.md`
As regras de operação do agente, já definidas anteriormente, devem incluir uma orientação explícita para o front-end: sempre que criar ou alterar telas, usar os tokens e consultar as páginas de referência. Essa instrução reduz liberdade excessiva na camada visual e alinha o comportamento do agente ao padrão do produto. O resultado é um fluxo em que documentação, design system e implementação trabalham como uma única fonte de verdade.

### Independência de ferramenta
Cloud Design, Figma ou qualquer outra ferramenta cumprem o mesmo papel se conseguirem gerar referências de tela e extrair tokens de forma utilizável. O valor não está na plataforma específica, mas na capacidade de transformar identidade visual em artefatos consumíveis pela IA. Em ambientes reais, esse insumo pode vir de um designer da equipe ou do próprio desenvolvedor, desde que o resultado final esteja estruturado e acessível.

## Transcrição

**[00:00]** Bom, pessoal, seguinte, tá? Aqui tá a interface que eu criei, entre aspas, tá? Eu tô utilizando o Cloud Design, tá? Que é uma ferramenta da própria Anthropic pra você fazer o design da sua aplicação. Basicamente, o que eu fiz foi, eu peguei a aplicação antiga que a gente fez, importei no Cloud Design e pedi pra ele gerar algumas opções de design pra mim. Ou seja, eu fiz isso de uma forma extremamente simples. Rápida, porque o nosso objetivo aqui não é ensinar front-end pra você, como você cria um design, mas basicamente o que eu queria é ter componentes visuais simples e fáceis pra que a IA conseguisse ler e seguir, tá? Então, eu pedi pra ela criar o componente nas principais páginas, então, basicamente, landing page, ela criou dessa forma.

**[00:52]** A tela de login dessa forma aqui. A parte de registro, né? Register dessa forma. A parte de biblioteca assim. A parte de upload dessa forma aqui. A parte de biblioteca com listagem dessa forma. Os detalhes do vídeo, assim como é que eles acabaram ficando. E aqui quando aparecem as notificações ali do lado, tá? Então, basicamente, essas aqui são as páginas que eu pedi para ela criar, para a nossa IA utilizar ali como referência visual. Então, isso aí é um ponto importante quando a gente está trabalhando com front-end. Eu não quero gastar, vamos dizer aqui, o nosso tempo inteiro falando sobre isso, mas somente para você saber que eu tenho um arquivo desse e eu vou colocar dentro da nossa pasta ali de design system, dentro das nossas documentações, para ela conseguir andar com isso.

**[01:49]** Outra coisa que eu fiz aqui também... foi pedir para ela gerar os tokens do projeto. Ou seja, com todas as cores, os tons, as fontes e etc. Então, basicamente, ele colocou os tokens, as cores, os status, como é que funcionam as posições, os botões. Então, se você perceber, ele trouxe todos esses componentes aqui separados para mim. De como que isso vai funcionar, tudo bonitinho, pra que eu consiga utilizar isso da melhor forma possível, em relação à parte dos ícones, os detalhes. Então, tudo isso aqui, tá? Ele trouxe aqui pra me ajudar ali no dia a dia, tá? Então, isso aí é um aspecto importante também que eu vou colocar ali como token, essa parte no Design System, pra ajudar pra ele ser muito assertivo.

**[02:43]** O que funciona muito com o IA também é você pegar os screenshots, ele consegue, ele é muito bom em pegar o screenshot, olhar como é que está aquela imagem e comparar aquilo que ele fez e ele ficar tentando arrumar até tentar deixar mais pixel perfect, tá? Mas eu prefiro muito mais ele conseguir trabalhar dessa forma aqui. Você já dá todos os tokens, você já deixa tudo bonitinho e daí ele consegue ler todos esses tipos de coisa e é obviamente... a gente vai colocar isso também no nosso agents.md, falando, olha, toda vez que você for mexer com front-end, for criar alguma tela e etc., utilize esses tokens e aqui estão os detalhes das outras páginas das implementações. Então isso aí é um ponto super importante e Você pode usar isso em qualquer plataforma. Eu fiz aqui usando o Cloud AI Design, mas você pode utilizar o Figma, a ferramenta que você quiser.

**[03:35]** Dentro da sua empresa, provavelmente você tem um designer lá muito bom, Esse cara vai te ajudar, ou se você é o designer, O importante é você conseguir extrair, Gerar todos os tokens, toda a identidade visual, Pra ficar muito mais consistente tudo que a IA vai desenvolver dali pra frente.

---

← [Guidelines de UI](../m07-projeto-pratico/fc09-m07-a07-guidelines-de-ui.md) · [Design System e AGENTS.md](../m07-projeto-pratico/fc09-m07-a09-design-system-e-agents-md.md) →
