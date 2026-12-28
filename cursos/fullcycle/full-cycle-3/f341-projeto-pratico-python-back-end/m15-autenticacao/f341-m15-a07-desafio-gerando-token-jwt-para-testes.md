---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Autenticação"
aula: 7
titulo: "Desafio: Gerando token JWT para Testes"
duracao: ""
status: material
conteudo_id: 13085
video_id: ""
temas: []
---

# Desafio: Gerando token JWT para Testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Autenticação](f341-m15-autenticacao.md)

← [Criando roles](../m15-autenticacao/f341-m15-a06-criando-roles.md)

## Conteúdo do material

**Objetivo**

Para executar testes de integração que validem as permissões reais da aplicação (sem a necessidade de *mockar* o permission_classes), é necessário gerar programaticamente um token JWT assinado. Este token deve replicar exatamente a estrutura de payload utilizada pelo Keycloak.

**Requisitos e Comportamento**

**Estrutura do Payload** O token gerado deve conter o seguinte JSON para simular corretamente as *roles* do Keycloak:
 JSON
 {

 "realm_access": {

 "roles": [

 "offline_access",

 "admin",

 "uma_authorization",

 "default-roles-codeflix"

 ]

 }

}

1. **Assinatura do Token (RS256)** Utilize a biblioteca PyJWT para codificar e decodificar o token usando o algoritmo **RS256**. Abaixo segue um exemplo de implementação baseado na documentação oficial:

Python
 import jwt

private_key = b"-----BEGIN PRIVATE KEY-----\nMIGEAgEAMBAGByqGSM49AgEGBS..."

public_key = b"-----BEGIN PUBLIC KEY-----\nMHYwEAYHKoZIzj0CAQYFK4EEAC..."

encoded = jwt.encode({"some": "payload"}, private_key, algorithm="RS256")

print(encoded)

### Saída Exemplo: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzb21lIjoicGF5bG9hZCJ9...

decoded = jwt.decode(encoded, public_key, algorithms=["RS256"])

{'some': 'payload'}

1. **Gerenciamento de Chaves (RSA)**

- Você precisará de um par de chaves (Privada e Pública) para realizar a assinatura.
- As chaves podem ser geradas via bibliotecas de criptografia (como OpenSSL) ou através de ferramentas online como o[ RSA Key Generator](http://travistidwell.com/jsencrypt/demo/).
- **Importante:** Lembre-se de salvar as chaves e acessá-las através de **variáveis de ambiente**.

**Material de Apoio:**

[https://github.com/gcrsaldanha/codeflix-catalog-admin/blob/main/referencias/Desafio%3A%20Gerando%20token%20JWT.md](https://github.com/gcrsaldanha/codeflix-catalog-admin/blob/main/referencias/Desafio%3A%20Gerando%20token%20JWT.md)

 

**Dependências**

Não se esqueça de adicionar (ou atualizar) no seu projeto o arquivo requirements.txt listando todas as dependências do seu projeto Python. Esse arquivo é essencial para que o pip instale as bibliotecas necessárias para o funcionamento correto da aplicação.

 

**Entregável**

- Link para o repositório público no GitHub (ou GitLab/Bitbucket).
- O repositório deve conter o código-fonte, os testes e o arquivo requirements.txt.
- **Todo o código deve estar na branch main.**

---

← [Criando roles](../m15-autenticacao/f341-m15-a06-criando-roles.md)
