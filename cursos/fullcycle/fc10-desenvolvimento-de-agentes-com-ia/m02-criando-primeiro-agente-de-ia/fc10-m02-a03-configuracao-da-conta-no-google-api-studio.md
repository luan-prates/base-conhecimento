---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Criando primeiro agente de IA"
aula: 3
titulo: "Configuração da Conta no Google API Studio"
duracao: "06:39"
status: transcrita
conteudo_id: 18094
video_id: "519743d1-b44d-4d82-ab2c-52538e0c7966"
temas: []
---

# Configuração da Conta no Google API Studio

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Criando primeiro agente de IA](fc10-m02-criando-primeiro-agente-de-ia.md)

← [Criando Ambiente do Projeto](../m02-criando-primeiro-agente-de-ia/fc10-m02-a02-criando-ambiente-do-projeto.md) · [Introdução e Instalação do Google Adk](../m02-criando-primeiro-agente-de-ia/fc10-m02-a04-introducao-e-instalacao-do-google-adk.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos configurar uma conta do Google para que nós possamos usar os modelos do Gemini para ser a base dos nossos exemplos práticos. Nós vamos utilizar isso durante todo o curso. Mas você pode utilizar os seus modelos também. Se você tem algum budget ali na Anthropic, na OpenAI, esteja à vontade para utilizar. Mas o Gemini já disponibiliza modelos... de forma gratuita. Tem um free tier tanto para uso desses modelos, para o Gemini CLI e para outras coisas também. Essa parte que eu estou logado com a minha conta é o AI Studio, que equivale ao Cloud AI ou ao ChatGPT, em que você consegue fazer os seus prompts, mas de uma forma mais especializada, porque aqui dá para trabalhar com quantificação, geração de imagem e outras coisas. Você consegue acompanhar...

**[00:55]** o uso da sua conta, quantos tokens estão sendo utilizados, qual é o gasto, se você está cometendo erros, enfim, você tem vários relatórios e diagramas para informar o que está acontecendo. Então basta que você tenha a sua conta do Google, não é necessário fazer mais nada, é só acessar o ai.google.com. Aqui em Dashboard, nós vamos ter acesso às chaves de API. Os projetos, uso, limite de taxa, gasto, faturamento e mais um monte de outras coisas. Você gerencia tudo aqui. Para acessar os modelos do Gemini, é necessário ter um projeto. Em cima do projeto que nós temos o faturamento, quais modelos foram utilizados, os erros que aconteceram, enfim. Então, se não aparecer um projeto para você, já crie um projeto novo.

**[01:50]** Dependendo do nível da sua conta, também vão ter restrições do número de projetos a serem utilizados, exatamente porque é caro para a gente, mas para quem está provendo a infraestrutura também. Então, eu vou utilizar essa conta que aqui está. Em limite de taxa, nós conseguimos entender um pouco como funciona o free tier do Google, porque nós temos ali o Admin ICLAI, que tem até um certo ponto gratuito, o uso dos modelos aqui até um certo ponto é gratuito também. A minha conta é nível 1, que é o primeiro nível de pagamento depois do free tier. Então eu criei ali uma conta de faturamento e coloquei o meu cartão de crédito para que eu pudesse usar modelos que não são somente os gratuitos. Nós temos os modelos Flash da versão 2 e 3 que são gratuitos.

**[02:40]** Então qualquer um desses modelos Flash você não vai ser cobrado. Mas nós vamos ter limitações em quantas requests por minuto podem ser feitas e também no número de tokens. Na verdade, essa tela está um pouco maior, dá para reduzir um pouco mais aqui e eu tenho outras informações. Ao colocar a comparação com o nível gratuito, então veja que a minha conta permite mil requests por minuto. Enquanto no gratuito ele vai permitir apenas cinco. Então você não vai poder fazer mais que cinco chamadas por minuto. Com os modelos Flash nós já conseguimos testar e estudar muito bem, mas se você quiser mais variedade e aprofundar mais, eu recomendo que você suba para o nível 1, que vai te dar uma vazão melhor.

**[03:41]** E aí você pode continuar utilizando os modelos Flash nos momentos oportunos, porque são os mais baratos, eles vão ter um custo por milhão de tokens na casa de centavos de dólar. É um momento novo que nós estamos vivendo, então é preciso organizar muito bem o ambiente que nós vamos utilizar. Na parte de gasto, nós conseguimos ver o gasto mensal e definir um custo máximo. Assim você não tem surpresas. Isso já aconteceu comigo. Eu rodei uma bateria de testes com os agentes e na verdade estava com o modelo Pro e aí depois ele acabou. Elevando o custo, mas como eu tinha definido uma trava, não passou daquilo, eu fui lá e fiz a correção.

**[04:28]** Então isso é muito comum. Então é importante colocar essas travas, essa segurança, para que a gente não tenha surpresas depois. Então a questão é que nós podemos utilizar de forma gratuita, eu vou sempre mostrar os exemplos permitindo que você rode dessa forma. Mas aqui já vai também uma dica em relação a essa questão de custo cunhar. Eu vejo muitos profissionais de tecnologia querendo não gastar nada, se apegando à forma antes de trabalhar, que você trabalhava com mais ou menos custo 0,800 para tudo. É um momento novo que nós estamos vivendo. Se você quer de fato testar essas ferramentas, e não só aqui o Gemini CLI, outros serviços também que envolvem a inteligência artificial do Google, você vai ter que gastar alguma coisa.

**[05:17]** O ponto é que tem que ser dentro da sua realidade, conforme o que você vê que é bom para você. Mas nós não devemos ter medo de ter esses gastos, porque vai ser com o acesso a outras ferramentas que nós vamos conseguir estudar, entender mais e evoluir. Então fica a dica sobre isso. Mas nós vamos utilizar sempre os modelos Flash. Para que nós possamos desempenhar o nosso trabalho. Então, voltando aqui para a parte do projeto, eu tenho essa chave de API que eu posso colar e colocar lá no meu arquivo de .env. Então, nós vamos criar aqui um .env example com uma Google API Key com o valor que eu vou colar aqui depois e um .env, que não vai estar no controle de versão.

**[06:19]** Então eu vou colocar o .env para ser ignorado, senão eu acabo colocando no repositório que vai ficar acessível para vocês. Então você vai pegar aquele token e colocar exatamente aqui. E com essa configuração feita, agora nós vamos partir para a configuração do SDK.

---

← [Criando Ambiente do Projeto](../m02-criando-primeiro-agente-de-ia/fc10-m02-a02-criando-ambiente-do-projeto.md) · [Introdução e Instalação do Google Adk](../m02-criando-primeiro-agente-de-ia/fc10-m02-a04-introducao-e-instalacao-do-google-adk.md) →
