---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Autenticação"
aula: 1
titulo: "O que veremos na autenticação"
duracao: "02:36"
status: transcrita
conteudo_id: 12205
video_id: "c0c0b713-81a2-40b5-9416-eee5d5e738c2"
temas: []
---

# O que veremos na autenticação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Autenticação](f344-m27-autenticacao.md)

← [Habilitando modo standalone para os consumidores do RabbitMQ](../m26-rabbitmq/f344-m26-a30-habilitando-modo-standalone-para-os-consumidores.md) · [Configurando o Keycloak](../m27-autenticacao/f344-m27-a02-configurando-o-keycloak.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continua a nossa saga aqui no nosso CodeFlix, nosso time do catálogo. Agora a gente vira a chave para outro assunto aqui no curso. Nós vamos desenvolver a última funcionalidade mesmo ali que é extremamente necessária, que é essa parte de autenticação. Então, como a nossa aplicação basicamente é uma API REST, ela vai precisar se autenticar. Nós vamos utilizar um token JWT, que é gerado lá pelo KeyCloak para poder conceber essa autenticação. Mas a gente vai perceber no decorrer aqui das aulas que apesar desse token JWT ser gerado lá pelo KeyCloak, a gente nem vai ficar precisando do KeyCloak para poder ficar rodando o tempo inteiro, para poder testar as partes ali do projeto.

**[00:49]** A gente pode gerar eventualmente algumas vezes para pegar principalmente o formato ali de como está o payload e depois ele pode ficar quietinho lá. Mas a gente vai se basear sempre no formato do KeyCloak e esse módulo então vai mostrar como que você autentica a aplicação em SNEST com o JWT e como que faz a questão da autorização também com esse token JWT, porque os usuários vão ter uma role específica que vão conceder eles acesso a essa parte administrativa. Então toda vez que esse token é recebido pela nossa aplicação, eu vou verificar algumas coisas, está ok, libero, senão vai ser bloqueado.

**[01:34]** Então esse vai ser o nosso desafio aqui, mas diante do que a gente já fez aqui no curso, a autenticação vai ser o menor dos problemas, vai ser bem light as aulas daqui para frente. Mas algo que eu já quero deixar de aviso aqui, eu sei que você está vendo essa primeira aula com bastante atenção, nós temos um módulo básico de KeyCloak, então eu estou partindo do pressuposto que você viu esse módulo básico, sabe o que é o KeyCloak, sabe o que é esse token JWT, sabe o que é o AltU, OpenEdge Connect, sabe manipular ali de forma básica o painel do KeyCloak. Esse módulo aqui não é módulo para poder solidificar a base do KeyCloak.

**[02:20]** Então já está aí, já tem lá tudo o que você precisa para poder entender o que vai acontecer aqui nas aulas. Então fechado pessoal, vamos para mais uma mini saga aqui no nosso capítulo, é isso aí e até a próxima.

---

← [Habilitando modo standalone para os consumidores do RabbitMQ](../m26-rabbitmq/f344-m26-a30-habilitando-modo-standalone-para-os-consumidores.md) · [Configurando o Keycloak](../m27-autenticacao/f344-m27-a02-configurando-o-keycloak.md) →
