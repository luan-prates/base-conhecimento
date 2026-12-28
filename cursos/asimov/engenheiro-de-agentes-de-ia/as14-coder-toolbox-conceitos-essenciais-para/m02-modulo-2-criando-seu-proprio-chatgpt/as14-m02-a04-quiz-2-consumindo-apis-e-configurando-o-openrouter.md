---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Coder Toolbox - Conceitos essenciais para programar com IA"
modulo: "Módulo 2 - Criando seu próprio ChatGPT"
aula: 4
titulo: "Quiz 2 — Consumindo APIs e Configurando o OpenRouter"
duracao: ""
status: material
conteudo_id: 97203
video_id: ""
temas: []
---

# Quiz 2 — Consumindo APIs e Configurando o OpenRouter

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Coder Toolbox - Conceitos essenciais para programar com IA](../as14-coder-toolbox-conceitos-essenciais-para.md) › [Módulo 2 - Criando seu próprio ChatGPT](as14-m02-modulo-2-criando-seu-proprio-chatgpt.md)

← [Adicionando inteligência ao nosso App](../m02-modulo-2-criando-seu-proprio-chatgpt/as14-m02-a03-adicionando-inteligencia-ao-nosso-app.md) · [Criando nossa primeira API (backend)](../m02-modulo-2-criando-seu-proprio-chatgpt/as14-m02-a05-criando-nossa-primeira-api-backend.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Compare duas formas de guardar uma chave de API usada por um script: declará-la com export diretamente no terminal, e guardá-la em um arquivo .env na raiz do projeto. Qual alternativa compara corretamente essas duas abordagens?**

- O arquivo .env evita que a chave precise ser declarada manualmente toda vez que um terminal novo é aberto, tornando-se um padrão mais prático à medida que o projeto cresce.
- Guardar a chave em um arquivo .env exige reescrever o código toda vez que a chave muda.
- As duas abordagens são idênticas e podem ser versionadas com segurança no Git.
- O comando export é a única forma compatível com bibliotecas Python, enquanto arquivos .env não podem ser lidos por elas.

**2. Considere as afirmações a seguir sobre o OpenRouter e o conceito de harness. I. O OpenRouter é um agregador que reúne, em um único lugar, tanto modelos de IA pagos quanto gratuitos de diferentes provedores. II. O harness é a camada construída ao redor de um modelo de linguagem, incluindo regras de negócio, formatação de respostas e autenticação. III. O modelo de IA usado pelo Cursor para ajudar a programar é obrigatoriamente o mesmo modelo embutido no aplicativo final que está sendo construído. IV. Um timeout definido em uma requisição serve para evitar que o programa fique esperando indefinidamente por uma resposta. Assinale a alternativa correta.**

- Todas são verdadeiras.
- Apenas I, II e IV são verdadeiras.
- Apenas I e III são verdadeiras.
- Apenas II e IV são verdadeiras.

**3. Para carregar as variáveis definidas em um arquivo .env no processo Python, a biblioteca python-dotenv oferece uma função que deve ser chamada no início do script. Qual das alternativas completa corretamente a lacuna abaixo? from dotenv import ____ ____() chave = os.environ.get("OPENROUTER_API_KEY")**

- load_dotenv
- get_dotenv
- read_env
- import_env

**4. Qual é a diferença entre o modelo de IA usado pelo Cursor para ajudar a programar e o modelo de IA embutido no aplicativo final que está sendo construído?**

- São duas coisas independentes, cada uma com sua própria chave e configuração, ainda que ambas possam usar o OpenRouter como fonte.
- São sempre exatamente o mesmo modelo, configurado uma única vez.
- O modelo do Cursor deixa de funcionar assim que o aplicativo final é publicado.
- O modelo embutido no aplicativo final substitui automaticamente o modelo usado pelo Cursor.

**5. Antes de utilizar qualquer dado retornado por uma requisição a uma API, o que deve ser sempre verificado primeiro, segundo a regra de ouro apresentada?**

- Se a resposta contém emojis.
- O status code da resposta, para confirmar se a requisição foi bem-sucedida.
- O tamanho em bytes do arquivo retornado.
- O nome do desenvolvedor responsável pela API.

---

← [Adicionando inteligência ao nosso App](../m02-modulo-2-criando-seu-proprio-chatgpt/as14-m02-a03-adicionando-inteligencia-ao-nosso-app.md) · [Criando nossa primeira API (backend)](../m02-modulo-2-criando-seu-proprio-chatgpt/as14-m02-a05-criando-nossa-primeira-api-backend.md) →
