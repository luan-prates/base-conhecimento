---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Coder Toolbox - Conceitos essenciais para programar com IA"
modulo: "Módulo 2 - Criando seu próprio ChatGPT"
aula: 10
titulo: "Teste Final — Do Ambiente de Desenvolvimento ao Deploy em Produção"
duracao: ""
status: material
conteudo_id: 97208
video_id: ""
temas: []
---

# Teste Final — Do Ambiente de Desenvolvimento ao Deploy em Produção

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Coder Toolbox - Conceitos essenciais para programar com IA](../as14-coder-toolbox-conceitos-essenciais-para.md) › [Módulo 2 - Criando seu próprio ChatGPT](as14-m02-modulo-2-criando-seu-proprio-chatgpt.md)

← [Quiz 3 — Construindo e Publicando uma Aplicação com IA](../m02-modulo-2-criando-seu-proprio-chatgpt/as14-m02-a09-quiz-3-construindo-e-publicando-uma-aplicacao-com.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Cada endpoint de uma API construída com FastAPI corresponde a que elemento da linguagem Python?**

- Um arquivo de configuração separado do restante do projeto.
- Uma pasta específica dentro do projeto.
- Uma variável global compartilhada entre todos os endpoints.
- Uma função, que roda toda vez que alguém faz uma chamada para aquele endereço.

**2. O plano gratuito de um editor de código com IA tem um limite de uso, que costuma ser atingido no meio de um projeto mais ambicioso. Qual alternativa apresentada no material resolve esse problema sem exigir a assinatura imediata de um plano pago?**

- Interromper o projeto até o próximo mês, quando o limite for renovado.
- Reduzir o tamanho do projeto para caber no limite gratuito.
- Utilizar um agregador de modelos, como o OpenRouter, que reúne modelos pagos e gratuitos de diferentes provedores em um único lugar.
- Trocar de editor de código, já que nenhum outro tem planos gratuitos.

**3. Sobre os comandos do Git, qual comando é responsável por tirar a “foto” do que está no palco e registrá-la permanentemente no histórico do projeto?**

- git restore
- git init
- git status
- git commit

**4. O trecho abaixo verifica se uma requisição a uma API teve sucesso antes de processar os dados retornados. Qual atributo do objeto de resposta completa corretamente a lacuna? if resposta.____ == 200: dados = resposta.json()**

- status_code
- text
- content
- headers

**5. Por que motivo modelos de IA de melhor qualidade costumam ser pagos?**

- Porque todo modelo de IA gratuito deixa de funcionar após 30 dias.
- Porque rodar esses modelos é caro: eles consomem muita energia e dependem de placas de vídeo caras.
- Porque empresas de tecnologia preferem limitar o acesso por marketing.
- Porque modelos gratuitos são tecnicamente idênticos aos pagos, mas cobrados por burocracia.

**6. Compare o papel de um modelo de linguagem acessado por uma API com o conceito de harness, a camada construída ao redor desse modelo. Qual alternativa descreve corretamente a diferença entre os dois?**

- O harness substitui a necessidade de um modelo de linguagem.
- O modelo de linguagem e o harness são a mesma coisa.
- O modelo de linguagem cuida da autenticação, enquanto o harness cuida apenas da geração de texto.
- O modelo de linguagem é o “cérebro” que gera as respostas, enquanto o harness é toda a camada construída ao redor dele que o transforma em um produto de verdade.

**7. Compare instalar uma biblioteca Python de forma global no computador com instalá-la dentro de um ambiente virtual criado por projeto (como o .venv gerado pelo uv). Qual alternativa compara corretamente essas duas abordagens?**

- A instalação global sempre isola as versões de bibliotecas por projeto automaticamente.
- Um ambiente virtual impede que qualquer biblioteca externa seja instalada.
- Um ambiente virtual por projeto evita que a atualização de uma biblioteca para um projeto novo quebre projetos antigos que dependem de versões diferentes, algo que a instalação global não garante.
- Não há diferença prática entre as duas abordagens.

**8. Considere as afirmações a seguir sobre a construção do front-end e a implementação de banco de dados de uma aplicação de chat. I. HTML, CSS e JavaScript formam a combinação básica usada para construir a interface visual de uma aplicação web. II. Um hash de senha gerado por um algoritmo como o PBKDF2 pode ser revertido para revelar a senha original, caso alguém tenha acesso ao banco de dados. III. Para testar um chat completo, back-end e front-end precisam estar rodando ao mesmo tempo, cada um em seu próprio processo. IV. O console do navegador, acessível pela tecla F12 no Chrome, pode revelar erros de JavaScript que não aparecem no terminal do back-end. Assinale a alternativa correta.**

- Todas são verdadeiras.
- Apenas I, III e IV são verdadeiras.
- Apenas I e II são verdadeiras.
- Apenas II, III e IV são verdadeiras.

**9. Compare três formas de hospedar um projeto com back-end em Python: uma plataforma gerenciada como o Render, um serviço voltado a front-ends estáticos como a Vercel, e uma VPS genérica como a DigitalOcean. Qual alternativa compara corretamente essas opções, segundo o material?**

- Uma VPS genérica cuida de toda a infraestrutura automaticamente, sem exigir nenhuma configuração.
- As três opções são equivalentes e podem ser escolhidas sem nenhum critério técnico.
- A Vercel é a mais indicada para um back-end Python com banco de dados.
- A Vercel e serviços semelhantes são ótimos para front-ends estáticos mas não sustentam um servidor Python; uma VPS pode sair mais barata a longo prazo, mas exige configurar e manter o servidor manualmente; uma plataforma gerenciada como o Render cuida da infraestrutura automaticamente.

**10. Considere as afirmações a seguir sobre como lidar com erros de um script com o apoio de uma IA. I. Um stack trace deve ser lido de baixo para cima, sendo a última linha a que indica o que de fato aconteceu. II. Pedir para a IA “conserta pra mim” sem mais contexto é a abordagem recomendada para qualquer tamanho de projeto. III. Envolver um trecho de código problemático em um bloco que apenas ignora o erro, sem tratá-lo, esconde o problema em vez de resolvê-lo. IV. Corrigir um erro de cada vez, rodando o script novamente após cada correção, ajuda a não perder o fio da lógica do projeto. Assinale a alternativa correta.**

- Apenas II e III são verdadeiras.
- Apenas I, III e IV são verdadeiras.
- Todas são verdadeiras.
- Apenas I e II são verdadeiras.

---

← [Quiz 3 — Construindo e Publicando uma Aplicação com IA](../m02-modulo-2-criando-seu-proprio-chatgpt/as14-m02-a09-quiz-3-construindo-e-publicando-uma-aplicacao-com.md)
