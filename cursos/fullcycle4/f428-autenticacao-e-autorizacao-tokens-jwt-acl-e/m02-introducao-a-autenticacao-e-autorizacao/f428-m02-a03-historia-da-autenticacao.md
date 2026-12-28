---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Introdução a autenticação e autorização"
aula: 3
titulo: "Historia da autenticação"
duracao: "05:22"
status: transcrita
conteudo_id: 15512
video_id: "9465da8c-1472-42ec-8e55-dc6d910a451a"
temas: []
---

# Historia da autenticação

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Introdução a autenticação e autorização](f428-m02-introducao-a-autenticacao-e-autorizacao.md)

← [O que e autenticação](../m02-introducao-a-autenticacao-e-autorizacao/f428-m02-a02-o-que-e-autenticacao.md) · [O que e autorização](../m02-introducao-a-autenticacao-e-autorizacao/f428-m02-a04-o-que-e-autorizacao.md) →

## Transcrição

**[00:00]** Vamos falar um pouco sobre a história da autenticação. Entender a história da autenticação é importante para entendermos a evolução da segurança da informação e como chegamos até aqui. A autenticação evoluiu significativamente ao longo das décadas, refletindo a crescente necessidade de mais segurança da informação. Nos anos 60, foram introduzidas as senhas por Fernando Cobartó, do MIT. Ele criou para proteger os arquivos em sistemas CDSS, onde os usuários compartilhavam o mesmo computador. As senhas eram armazenadas em texto puro e comparadas com a senha digitada pelo usuário. Não demorou muito para as senhas serem exibidas na tela e a segurança ser comprometida.

**[00:48]** Já na década de 70, surgiu o algoritmo de hash criado pelo Robert Morrison. Esse algoritmo foi desenvolvido para armazenar senhas de forma segura, transformando-as em strings de tamanho fixo. Em outras palavras, se a sua senha fosse 1, 2, 3, 4, 5 e 6, ela seria transformada em um hash qualquer como esse que está aqui na tela. A comparação era feita se o hash da senha digitada era igual ao hash da senha armazenada. Entretanto, o hash sempre será o mesmo para a mesma senha. Um hacker poderia criar uma tabela de hashes e comparar com o hash da senha armazenada. Aí surgiu o SALT, adicionado para garantir que senhas iguais gerem hashes diferentes, aumentando a segurança, ou seja, se você tiver duas pessoas com a mesma senha, 1, 2, 3, 4, 5 e 6, o hash gerado será diferente para cada uma delas, mesmo que seja a mesma senha.

**[01:52]** Para verificar a senha, você precisa do salt e da senha. assimétrica, a introdução de chaves públicas e privadas para uma autenticação mais segura, permitindo fazer a verificação sem revelar a chave privada. A chave pública pode ser distribuída para todos e a chave privada é mantida em segredo. Por exemplo, um usuário pode criptografar uma informação com a chave privada e qualquer um pode verificar se essa informação foi criptografada com a chave privada do usuário através da chave pública. Isso prova que a informação veio deste usuário. Isso permite até que sistemas diferentes possam autenticar o usuário. Basta que tenha a chave pública. Somente o usuário tenha a chave privada.

**[02:44]** Você vai encontrar muitos sistemas, principalmente governamentais, que utilizam autoindicação via certificado, utilizando uma chave privada. Já nos anos 80 e 90, surgiram o OTP, ou One Time Password, que são as senhas dinâmicas para aumentar a segurança geradas por dispositivos como chaveiros, SMS, e-mail ou esses aplicativos que geram senhas aleatórias de tempos em tempos. E aí surgiu o 2FA ou Two Factor Authentication, que é a combinação de algo que você sabe, que é algo que você tem conhecimento, que é a sua senha, com algo que você tem, que é a posse de um dispositivo. Ou pode ser até também combinado com algo que você é, que é a inerência, aumentando a segurança.

**[03:33]** Então você precisa de mais de uma coisa para poder fazer o login em algum sistema. Já nos anos 2000, surgiu o conceito de Single sign-on, autenticação centralizada através de serviços de terceiros, como Google, GitHub e redes sociais, eliminando a necessidade de múltiplas senhas. Usuários autenticam-se apenas uma vez e acessam vários sistemas. A ideia aqui é que o usuário não é confiável com as suas senhas, porque ele não cria senhas fortes, ele repete senhas em vários sistemas, ele compartilha senhas com outras pessoas e ele até esquece as suas próprias senhas e etc. Então, delegamos a autenticação para um sistema de terceiro que autentica o usuário e depois esse sistema autentica outros sistemas. Exemplo, você loga em vários sistemas diferentes usando GitHub ou Google ou suas redes sociais.

**[04:30]** Os sistemas e você confiam nesses outros sistemas de autenticação, delegam a autenticação para eles. Uma vez autenticado, você não precisa mais se autenticar em outros sistemas. Dos anos 2010 em diante, tivemos a ampla adoção e acessibilidade para autenticação via biometria, que era mais restrita somente a ambientes corporativos ou a governos, e também a autenticação via comportamento. Então se expandiu e ficou muito mais acessível a autenticação via impressões digitais, reconhecimento facial, voz e padrões comportamentais, como a forma de digitar ou de segurar o celular, por exemplo. Enfim, a autenticação é um campo vasto e em constante evolução, mas o objetivo é sempre o mesmo, garantir que a pessoa é quem ela diz ser.

---

← [O que e autenticação](../m02-introducao-a-autenticacao-e-autorizacao/f428-m02-a02-o-que-e-autenticacao.md) · [O que e autorização](../m02-introducao-a-autenticacao-e-autorizacao/f428-m02-a04-o-que-e-autorizacao.md) →
