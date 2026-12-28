---
tipo: material
curso: "Analista de Dados"
disciplina: "APIs para iniciantes - HTTP, Requests e APIs com Python"
modulo: "Autenticação via token e documentação"
aula: 6
titulo: "Teste Final"
duracao: ""
status: material
conteudo_id: 64586
video_id: ""
temas: []
---

# Teste Final

[Analista de Dados](../../00-analista-de-dados.md) › [APIs para iniciantes - HTTP, Requests e APIs com Python](../da15-apis-para-iniciantes-http-requests-e-apis.md) › [Autenticação via token e documentação](da15-m06-autenticacao-via-token-e-documentacao.md)

← [Miniprojeto – Web App com dados do Spotify](../m06-autenticacao-via-token-e-documentacao/da15-m06-a05-miniprojeto-web-app-com-dados-do-spotify.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Numa arquitetura REST, quando dizemos que uma API é “________”, significa que o servidor não armazena informações sobre o estado do cliente entre requisições.**

- cacheable
- stateless
- serverless
- headless

**2. O que é uma API no contexto de desenvolvimento de software?**

- Um tipo de banco de dados especializado em armazenar documentos JSON
- Uma interface padronizada que permite a comunicação entre diferentes aplicativos ou sistemas
- Um método de criptografia para proteger dados sensíveis
- Um protocolo exclusivo para transferência de arquivos entre servidores

**3. Quando uma API retorna o código de status HTTP 429, o que isso significa?**

- O cliente fez muitas requisições em um período curto de tempo (rate limiting)
- O servidor não encontrou o recurso solicitado
- A requisição foi bem-sucedida e um recurso foi criado
- O cliente não tem permissão para acessar o recurso solicitado

**4. A empresa onde você trabalha precisa criar um sistema que combina dados de duas APIs diferentes: uma que fornece informações sobre clientes e outra que fornece histórico de compras. Qual seria o desafio técnico mais provável neste cenário?**

- Gerenciar diferentes métodos de autenticação e garantir que os identificadores dos clientes sejam compatíveis entre os sistemas
- Seria impossível integrar duas APIs diferentes em um único sistema
- O protocolo HTTP limita o uso a apenas uma API por aplicação
- As APIs só podem ser acessadas em horários diferentes, nunca simultaneamente

**5. Qual a principal diferença entre usar uma biblioteca específica para uma API (como uma biblioteca do Spotify para Python) e fazer requisições HTTP diretas usando a biblioteca requests?**

- Bibliotecas específicas são sempre mais lentas, enquanto requisições diretas têm melhor performance
- Bibliotecas específicas funcionam offline, enquanto requisições diretas precisam de conexão com a internet
- Bibliotecas específicas geralmente oferecem métodos mais convenientes e abstraem detalhes como autenticação, enquanto requisições diretas exigem mais código manual
- Bibliotecas específicas são sempre gratuitas, enquanto requisições diretas são cobradas por uso

**6. Analise o código abaixo: import requests import os from dotenv import load_dotenv load_dotenv() url = "https://api.example.com/data" headers = { "Authorization": f"Bearer {os.environ['API_TOKEN']}" } resposta = requests.get(url, headers=headers) if resposta.status_code == 200: dados = resposta.json() else: print(f"Erro: {resposta.status_code}") Quais boas práticas de desenvolvimento estão sendo seguidas neste código?**

- Verificação do código de status e armazenamento do token em variável de ambiente
- Uso de criptografia avançada e compressão de dados
- Autenticação multi-fator e validação de schema JSON
- Cache de respostas e reuso de conexões HTTP

**7. Compare os métodos HTTP GET e POST:**

- GET envia dados no body da requisição; POST envia dados nos parâmetros da URL
- GET é usado principalmente para obter recursos; POST é usado principalmente para criar recursos
- GET não pode ser usado com APIs seguras; POST é o único método aceito em APIs modernas
- GET tem limite de 100 requisições por minuto; POST tem limite de 1000 requisições por minuto

**8. I. Uma mesma API pode oferecer diferentes métodos de autenticação dependendo do tipo de acesso necessário. II. Tokens de acesso normalmente têm validade ilimitada para evitar que o usuário precise se autenticar novamente.**

- I – Falsa; II – Falsa
- I – Verdadeira; II – Verdadeira
- I – Verdadeira; II – Falsa
- I – Falsa; II – Verdadeira

---

← [Miniprojeto – Web App com dados do Spotify](../m06-autenticacao-via-token-e-documentacao/da15-m06-a05-miniprojeto-web-app-com-dados-do-spotify.md)
