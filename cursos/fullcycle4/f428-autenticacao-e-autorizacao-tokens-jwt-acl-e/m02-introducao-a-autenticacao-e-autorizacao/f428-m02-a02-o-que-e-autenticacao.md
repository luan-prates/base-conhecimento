---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Introdução a autenticação e autorização"
aula: 2
titulo: "O que e autenticação"
duracao: "02:32"
status: transcrita
conteudo_id: 15511
video_id: "e439b866-94b1-459f-9e73-cdaa5d73e50a"
temas: []
---

# O que e autenticação

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Introdução a autenticação e autorização](f428-m02-introducao-a-autenticacao-e-autorizacao.md)

← [Introdução](../m02-introducao-a-autenticacao-e-autorizacao/f428-m02-a01-introducao.md) · [Historia da autenticação](../m02-introducao-a-autenticacao-e-autorizacao/f428-m02-a03-historia-da-autenticacao.md) →

## Transcrição

**[00:00]** Autoindicação é o processo de verificar a identidade. Na sociedade, a autoindicação é feita apresentando seu RG, CPF, CNH, passaporte e etc. No entanto, é para a computação que vamos focar. Quando falamos de autoindicação, lembramos de login, e-mail, senha, token, biometria e etc. Autoindicação é o processo de verificar se uma pessoa é quem ela diz ser. Mas a autenticação não se limita a pessoas. Podemos verificar a autenticidade de um sistema, de um serviço ou de um dispositivo. Quando falamos de autenticação, nós temos três formas principais de autenticar. Conhecimento, que é algo que o usuário sabe, como a biometria que está no dedo dele, o reconhecimento facial.

**[01:09]** A autenticação é o primeiro passo para garantir a segurança de um sistema, mas não é o único. A autenticação, sendo um processo de verificação de identidade, mas mesmo assim ele não garante que o usuário tenha permissão para acessar um determinado recurso. Para isso, precisamos da autorização que vamos falar mais à frente. Hoje, o consenso para se ter uma boa autenticação é implementar o MFA, o Multi-Factor Authentication, ou autenticação de múltiplos fatores, usando conhecimento, posse e inerência. A autenticação de múltiplos fatores é uma camada adicional de segurança que requer mais de uma forma de autenticação para verificar a identidade do usuário.

**[01:57]** Por isso que muitos sistemas implementam autenticação de dois fatores, onde você precisa de algo que você sabe, como a sua senha, e algo que você tem, como um token, um chaveiro, ou pode ser até esses aplicativos de senha que você pode gerar com um Google Authenticator ou outros. Isso torna muito mais difícil para que o invasor consiga acesso a um sistema, muito mais difícil para que o invasor consiga acesso a um sistema, pois ele precisa ter conhecimento de mais de uma informação sensível que está em posse do usuário.

---

← [Introdução](../m02-introducao-a-autenticacao-e-autorizacao/f428-m02-a01-introducao.md) · [Historia da autenticação](../m02-introducao-a-autenticacao-e-autorizacao/f428-m02-a03-historia-da-autenticacao.md) →
