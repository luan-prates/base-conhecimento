---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Introdução a autenticação e autorização"
aula: 4
titulo: "O que e autorização"
duracao: "01:47"
status: transcrita
conteudo_id: 15513
video_id: "9505ca96-4b6d-4c9c-a63e-131d11221ffc"
temas: []
---

# O que e autorização

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Introdução a autenticação e autorização](f428-m02-introducao-a-autenticacao-e-autorizacao.md)

← [Historia da autenticação](../m02-introducao-a-autenticacao-e-autorizacao/f428-m02-a03-historia-da-autenticacao.md) · [Diferença entre autenticação e autorização](../m02-introducao-a-autenticacao-e-autorizacao/f428-m02-a05-diferenca-entre-autenticacao-e-autorizacao.md) →

## Transcrição

**[00:00]** Já estabelecemos que a autenticação é o processo de verificar a identidade de um usuário ou sistema. Mas isso não é suficiente para garantir a segurança de um sistema. A autenticação é o primeiro passo. Após isso, precisamos verificar se o usuário tem permissão para acessar determinado recurso. E isso é feito através da autorização. Imagine que você chegou em um hotel, você se identifica na recepção, o recepcionista verifica a sua identidade, após isso você receberá um cartão magnético que lhe dará acesso ao seu quarto. Portanto, você estará autorizado a usar as dependências públicas do hotel e o seu quarto. Imagine um sistema de vendas, onde temos os clientes e os funcionários da própria empresa.

**[00:46]** O processo de autenticação será idêntico para ambos, mas as permissões do cliente são mais limitadas. Se ele acessar a área de funcionários, com certeza lhe será negado. O funcionário tem permissão para acessar a área de clientes e a área de funcionários. Isto é autorização. Para criarmos uma boa autorização, temos vários mecanismos, como AACL, Access Control Listing, RBAC, Role-Based Access Control, ou ABAC, Attribute Based Access Control, etc. Cada um desses mecanismos tem suas vantagens e desvantagens, e a escolha de cada um dependerá do tipo do seu sistema, da sua equipe, do seu conhecimento, do seu contexto.

**[01:40]** Nós vamos falar disso mais à frente quando formos falar especificamente sobre padrões de autorização.

---

← [Historia da autenticação](../m02-introducao-a-autenticacao-e-autorizacao/f428-m02-a03-historia-da-autenticacao.md) · [Diferença entre autenticação e autorização](../m02-introducao-a-autenticacao-e-autorizacao/f428-m02-a05-diferenca-entre-autenticacao-e-autorizacao.md) →
