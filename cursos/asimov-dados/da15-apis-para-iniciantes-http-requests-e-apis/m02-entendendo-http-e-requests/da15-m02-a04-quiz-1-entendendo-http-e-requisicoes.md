---
tipo: material
curso: "Analista de Dados"
disciplina: "APIs para iniciantes - HTTP, Requests e APIs com Python"
modulo: "Entendendo HTTP e Requests"
aula: 4
titulo: "Quiz 1 – Entendendo HTTP e requisições"
duracao: ""
status: material
conteudo_id: 64580
video_id: ""
temas: []
---

# Quiz 1 – Entendendo HTTP e requisições

[Analista de Dados](../../00-analista-de-dados.md) › [APIs para iniciantes - HTTP, Requests e APIs com Python](../da15-apis-para-iniciantes-http-requests-e-apis.md) › [Entendendo HTTP e Requests](da15-m02-entendendo-http-e-requests.md)

← [Códigos de status HTTP](../m02-entendendo-http-e-requests/da15-m02-a03-codigos-de-status-http.md) · [O que é uma interface](../m03-interfaces-e-apis/da15-m03-a01-o-que-e-uma-interface.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Em um request HTTP, os parâmetros de URL são adicionados após um __________ e são separados entre si por um __________.**

- dois pontos (:); ponto final (.)
- barra (/); ponto e vírgula
- hashtag (#); vírgula (,)
- ponto de interrogação (?); e comercial (&)

**2. I. O método HTTP POST é geralmente utilizado para criar um novo dado no servidor. II. O header (cabeçalho) de um request HTTP contém apenas a URL do recurso solicitado.**

- I – Falsa; II – Falsa
- I – Verdadeira; II – Falsa
- I – Falsa; II – Verdadeira
- I – Verdadeira; II – Verdadeira

**3. Relacione corretamente os códigos de status HTTP com seus significados:**

- 200 – Requisição bem-sucedida; 404 – Erro interno do servidor; 500 – Acesso proibido
- 200 – Recurso não encontrado; 404 – Requisição bem-sucedida; 500 – Erro do cliente
- 200 – Requisição bem-sucedida; 404 – Recurso não encontrado; 500 – Erro interno do servidor
- 200 – Redirecionamento permanente; 404 – Recurso não encontrado; 500 – Requisição bem-sucedida

**4. Qual método do objeto de resposta em Python (usando a biblioteca requests) permite verificar se o request HTTP foi bem-sucedido e lança um erro caso contrário?**

- resposta.check_status()
- resposta.is_success()
- resposta.raise_for_status()
- requests.verify()

**5. Qual a diferença entre os métodos HTTP GET e POST?**

- GET envia dados no corpo da requisição; POST envia dados nos parâmetros da URL
- GET é mais seguro que POST pois usa criptografia; POST envia dados em texto plano
- GET é usado para obter dados; POST é usado geralmente para enviar dados e criar recursos
- GET pode enviar qualquer quantidade de dados; POST é limitado a pequenas quantidades

**6. Analise o seguinte código Python: import requests url = "https://www.example.com" resposta = requests.get(url) print(resposta.status_code) O que o código acima faz?**

- Baixa o conteúdo HTML do site example.com e imprime todo o texto
- Faz uma requisição HTTP GET para o site example.com e imprime o código de status da resposta
- Envia dados para o servidor em www.example.com
- Verifica se o site example.com está online

**7. O protocolo HTTP foi desenvolvido para qual propósito principal?**

- Transferir apenas imagens e vídeos entre computadores
- Estabelecer uma forma padronizada de troca de informações através da internet
- Substituir protocolos de email como SMTP
- Criar um sistema de armazenamento distribuído

---

← [Códigos de status HTTP](../m02-entendendo-http-e-requests/da15-m02-a03-codigos-de-status-http.md) · [O que é uma interface](../m03-interfaces-e-apis/da15-m03-a01-o-que-e-uma-interface.md) →
