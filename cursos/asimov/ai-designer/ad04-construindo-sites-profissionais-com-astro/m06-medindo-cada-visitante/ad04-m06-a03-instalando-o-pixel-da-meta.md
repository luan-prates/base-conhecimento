---
tipo: aula
curso: "AI Designer"
disciplina: "Construindo sites profissionais com Astro"
modulo: "Medindo cada visitante"
aula: 3
titulo: "Instalando o pixel da Meta"
duracao: "04:43"
status: transcrita
conteudo_id: 78012
video_id: "41c16697-161b-4af8-ace3-574a6c32ad92"
temas: []
---

# Instalando o pixel da Meta

[AI Designer](../../00-ai-designer.md) › [Construindo sites profissionais com Astro](../ad04-construindo-sites-profissionais-com-astro.md) › [Medindo cada visitante](ad04-m06-medindo-cada-visitante.md)

← [Instalando a tag do Google Analytics](../m06-medindo-cada-visitante/ad04-m06-a02-instalando-a-tag-do-google-analytics.md) · [Conferindo se está tudo funcionando de verdade](../m06-medindo-cada-visitante/ad04-m06-a04-conferindo-se-esta-tudo-funcionando-de-verdade.md) →

Material: <https://arttools2.com.br/material>

## Transcrição

**[00:00]** Beleza, agora que o Google Tag Manager já está configurado, a gente já tem a nossa central. E com isso, a gente vai conectar a nossa primeira ferramenta, o Google Analytics. Então, a primeira coisa que a gente vai fazer vai ser conectar aqui onde diz Projeto Caneta e é onde tem o nosso domínio personalizado. Clica ali e seleciona Analytics. Aqui a gente não tem nenhuma conta no Analytics, então vamos criar. Get Started. Então, aqui é só a gente clicar nesse botão de Start. Então, aqui a mesma coisa que a gente precisa fazer é criar uma conta. Vamos colocar Projeto Caneta, Analytics. Pode deixar assim mesmo e clica em Next. Aqui a gente vai colocar o nome da nossa propriedade, que no nosso caso é Projeto Caneta. E aqui a gente pode colocar Brasil. Pode colocar Real. Clica em Next. Aqui tu vai selecionar a categoria do teu projeto. No nosso caso, eu vou colocar qualquer coisa aqui, só pra gente poder passar. E eu vou colocar aqui em Outros.

**[00:45]** E o tamanho da tua empresa. No nosso caso, Small. E a gente pula pra próxima etapa. Quais são os nossos objetivos? Aqui você vai selecionar o objetivo de vocês. Seja pra gerar lead, verificar o engajamento dos usuários ou entender somente o que as pessoas estão fazendo no teu site. Então eu vou selecionar essa aqui, que é justamente pra entender como que tá o nosso usuário. O que ele tá fazendo dentro do nosso site. Create. Aqui é só confirmar mesmo. E pronto. Agora a gente vai selecionar a nossa plataforma, que no caso é web. É só a gente colocar o link do nosso site, que no nosso caso é www.artools2.com.br. E aqui a gente pode colocar Projeto Caneta. E eu vou colocar só uma tag aqui de ArtTools, só pra eu entender a diferença. E é só criar e continuar. Pronto, agora a gente pode clicar aqui no nosso projeto. E aqui a gente pode configurar a nossa tag, que no caso já tá conectado.

**[01:33]** Então o que a gente vai precisar fazer pra configurar o Google Analytics corretamente é clicar em Get Tagging Instructions. Clica aqui e clica novamente no Projeto Caneta. Abriu mais uma janela com mais um código. A gente vai copiar isso aqui e vai jogar na nossa IA. Configure corretamente agora para funcionar com o Google Analytics. E joga ali aquele código todo que tinha na outra página. Pronto, a IA já colocou ali a nossa tag do Google Analytics. E agora o que a gente vai fazer? Os três comandinhos básicos que a gente já aprendeu. O primeiro deles é git add. Pra garantir que todo e qualquer novo arquivo suba lá pro GitHub. git commit menos am e o nome da mudança, que no nosso caso é ajustando tag manager. E git push, pra garantir que vai subir pro GitHub e vai atualizar o nosso site.

**[02:21]** Pronto, o nosso projeto já foi atualizado ali na VSL. Agora se a gente vier aqui em Home, a gente já consegue ver que tem uma pessoa acessando o nosso site. Que é justamente o nosso site rodando aqui em background. Se eu der a reload, a gente vai conseguir ver aqui que o número não mudou. Mas eu vou acessar pelo celular e vamos ver se muda. Pronto, eu acessei aqui pelo celular. E agora a gente já consegue ver que mudou pra dois. Ou seja, o nosso Google Tag Manager e o Analytics está funcionando. Se não aparecer imediatamente, não tem problema. O Google Tag Manager com o Google Analytics pode levar até 48 horas pra começar a funcionar. E caso mesmo assim não funcione, tenta reinstalar novamente que eu te garanto que vai funcionar. Aqui por exemplo, a gente já consegue ver que tem alguém em São Luís lá no Maranhão acessando o nosso site. Mas enfim, aqui a gente vai conseguir ver também quais páginas estão sendo mais acessadas.

**[03:08]** Como por exemplo, a página principal. Mas também tem gente acessando a página específica de alguma caneta. E também é possível verificar se tem alguém clicando em alguma coisa no teu site. Que é o que eu vou fazer agora. Pode colocar uma medição quando alguém clicar no botão de avise-me na tela de detalhes de alguma caneta. E aí aqui a gente pode jogar a página que eu quero colocar essa medição. Dá Enter e a Inteligência Artificial já vai saber o que tem que fazer. Agora que a terminou, a gente vai rodar aqueles três comandinhos de novo pra poder testar. git add ponto, pra garantir que tudo suba. git commit menos am e o nome da alteração, medindo o botão de avise-me. E git push pra garantir que vai atualizar. Agora o nosso site já tá atualizado e a gente precisa verificar se tá funcionando ou não.

**[03:54]** Bom, então basta a gente navegar aqui pelo site. Eu vou escolher a caneta Obsidian Matte Black. E eu vou clicar aqui em avise-me. Eu vou digitar qualquer coisa aqui. E cadastrar a notificação. Isso aqui não tá funcional ainda. E agora vamos voltar ali pro Analytics. Vamos ver se mudou alguma coisa. Então aqui a gente tá vendo que alguém clicou em avise-me. E aqui a gente tem outras métricas. Como por exemplo, o Product Name. Se a gente clicar aqui, a gente vai ver que é Obsidian Matte Black que foi justamente a caneta que eu cliquei. Então agora tu consegue medir o que as pessoas estão acessando no teu site e aonde elas estão clicando. E isso é muito útil, principalmente quando for fazer anúncio no Google Ads. Na próxima aula, a gente vai adicionar o Pixel da meta. Pra preparar a medição de campanhas vindas do Facebook ou do Instagram.

---

← [Instalando a tag do Google Analytics](../m06-medindo-cada-visitante/ad04-m06-a02-instalando-a-tag-do-google-analytics.md) · [Conferindo se está tudo funcionando de verdade](../m06-medindo-cada-visitante/ad04-m06-a04-conferindo-se-esta-tudo-funcionando-de-verdade.md) →
