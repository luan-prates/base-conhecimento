---
tipo: material
curso: "Analista de Dados"
disciplina: "APIs para iniciantes - HTTP, Requests e APIs com Python"
modulo: "Autenticação via token e documentação"
aula: 4
titulo: "Quiz 3 – Autenticação"
duracao: ""
status: material
conteudo_id: 64583
video_id: ""
temas: []
---

# Quiz 3 – Autenticação

[Analista de Dados](../../00-analista-de-dados.md) › [APIs para iniciantes - HTTP, Requests e APIs com Python](../da15-apis-para-iniciantes-http-requests-e-apis.md) › [Autenticação via token e documentação](da15-m06-autenticacao-via-token-e-documentacao.md)

← [JSON Web Tokens (JWTs) e bibliotecas de APIs](../m06-autenticacao-via-token-e-documentacao/da15-m06-a03-json-web-tokens-jwts-e-bibliotecas-de-apis.md) · [Miniprojeto – Web App com dados do Spotify](../m06-autenticacao-via-token-e-documentacao/da15-m06-a05-miniprojeto-web-app-com-dados-do-spotify.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Qual das seguintes afirmações melhor explica por que a maioria das APIs requer algum tipo de autenticação?**

- Apenas para fins de marketing e coleta de emails dos usuários
- Para dificultar intencionalmente o uso da API pelos programadores
- Para controlar o acesso aos dados, identificar quem faz requisições e limitar o uso de recursos
- Porque é tecnicamente impossível ter uma API sem autenticação

**2. O que são JSON Web Tokens (JWTs) e como eles diferem de tokens simples?**

- JWTs só funcionam com o protocolo HTTPS, enquanto tokens simples funcionam com HTTP
- JWTs só são utilizados por grandes empresas, enquanto tokens simples são para desenvolvedores individuais
- JWTs contêm informações codificadas que podem ser verificadas e confiáveis, reduzindo a necessidade de consultas ao banco de dados
- JWTs são apenas outro nome para tokens de acesso regulares, não há diferença

**3. Compare os métodos de autenticação básica (Basic Authentication) e autenticação Bearer com token:**

- A autenticação Bearer só funciona com APIs pagas; a autenticação básica só funciona com APIs gratuitas
- A autenticação básica é usada apenas para bancos de dados; a autenticação Bearer é usada apenas para redes sociais
- A autenticação básica usa usuário e senha diretamente; a autenticação Bearer usa um token que pode ser revogado mais facilmente
- A autenticação Bearer é menos segura pois não usa criptografia; a autenticação básica é sempre criptografada

**4. No contexto das APIs, o que significa o termo “rate limiting”?**

- Limitar o tamanho das requisições que podem ser enviadas para a API
- Limitar o tipo de dados que podem ser acessados por um determinado token
- Limitar a quantidade de dados que podem ser baixados por mês
- Limitar o número de requisições que um usuário ou aplicativo pode fazer em um determinado período

**5. Para uma autenticação Bearer, o valor no header Authorization deve ser formatado como Bearer __________.**

- api_key
- token_de_acesso
- client_id:client_secret
- base64(username:password)

**6. I. Armazenar tokens de API diretamente no código-fonte é uma boa prática de segurança. II. Um arquivo .env pode ser utilizado para armazenar informações sensíveis como tokens e chaves de API.**

- I – Falsa; II – Falsa
- I – Falsa; II – Verdadeira
- I – Verdadeira; II – Verdadeira
- I – Verdadeira; II – Falsa

**7. No OAuth2, quando você clica em “Login com Google”, o Google envia um __________ para o aplicativo que você está tentando acessar após sua autorização.**

- certificado SSL
- código QR
- JSON Web Token
- arquivo de configuração

---

← [JSON Web Tokens (JWTs) e bibliotecas de APIs](../m06-autenticacao-via-token-e-documentacao/da15-m06-a03-json-web-tokens-jwts-e-bibliotecas-de-apis.md) · [Miniprojeto – Web App com dados do Spotify](../m06-autenticacao-via-token-e-documentacao/da15-m06-a05-miniprojeto-web-app-com-dados-do-spotify.md) →
