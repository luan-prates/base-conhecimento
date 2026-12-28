---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Implementação dos modelos de autorização"
aula: 9
titulo: "Testando autorização usando RBAC"
duracao: "05:49"
status: transcrita
conteudo_id: 15794
video_id: "25f19be8-d4df-42c1-8b7e-9ab61429d5d5"
temas: []
---

# Testando autorização usando RBAC

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Implementação dos modelos de autorização](f428-m08-implementacao-dos-modelos-de-autorizacao.md)

← [Criando mapeamento das roles e permissões usando RBAC](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a08-criando-mapeamento-das-roles-e-permissoes-usando.md) · [Iniciando mapeamento com ABAC](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a10-iniciando-mapeamento-com-abac.md) →

## Transcrição

**[00:00]** Uma vez que nós criamos a parte de permissões, agora nós já podemos autorizar os nossos usuários utilizando essa estrutura. Então, eu vou chamar esse defineAbilityFor dentro do meu retinhamento de cursos. Vamos começar aqui pela criação de cursos. chamo a minha função com export, pronto, ela está importada. Eu tenho que passar usuário, eu tenho esse usuário, porque a gente monta ele lá no middle, então aqui fazer a minha verificação, que vai ser if ability can, aí eu quero verificar se o usuário tem a habilidade, então a gente faz o return do anautorizedError.

**[01:11]** Está simples assim. Vamos fazer esse primeiro teste para ver se está ok. vamos pegar aqui a aplicação então vou fazer aqui o meu login com o admin, ele deu erro acho que eu tava tem outra porta vou rodar aqui um comando para poder cancelar qualquer outra coisa que eu tenho rodando na porta 3000 e a gente roda de novo pronto então eu tenho aqui o meu token, beleza agora na verdade eu tenho que usar esse aqui, né?

**[02:10]** Vou pegar aqui então a criação do curso. Eu consegui fazer a criação do curso. Agora, se eu fizer login com o professor e usar o token do professor, então teacher access token. Olha lá, não tem autorização, ele vai lançar o erro. Então a gente já tem aqui a nossa autorização. Agora, posso pegar todo esse trecho de código e jogar para um midor, para não ter que ficar exatamente aqui. Agora, eu tenho defineAbilityFor.

**[03:07]** Eu vou receber dois parâmetros. A ação que eu quero executar e qual é o resource. Vai ser uma string. Então, aqui vem a ação e o resource. No caso da action ele vai falar que tem a tipagem que nós colocamos aqui. aqui eu não vou estar muito preocupado com isso, vou colocar n nos dois que eu foco na gente ficar aqui no typescript enfim, só para ele não dar o erro, então eu faço aqui a verificação caso contrário, ele vai lançar o erro eu não preciso mais fazer todas essas verificações, ficou muito mais simples.

**[04:05]** Então se deu certo, eu faço um next, o que vai acabar desencadeando a execução aqui do meu código. Então agora fica create course. Pronto. Aí vamos fazer aqui o teste com o admin. Aí aqui embaixo. Na verdade eu tenho que mudar aqui para admin token. Porque o token já tinha sido expirado. Aí consegui fazer a criação. Agora se eu for um professor. Virou aqui o novo token. Aí consegui fazer a criação. Agora, se eu for um professor, eu coloco o teacher1 access token.

**[04:58]** Aí eu não consigo fazer a criação. Eu só consigo fazer o update segundo o que nós colocamos aqui. O professor só pode pegar o curso ou ele pode fazer o update segundo o que nós colocamos aqui. O professor só pode pegar o curso ou ele pode fazer o update. Então, no caso de pegar, ele tem que conseguir fazer. Então, olha que interessante essa organização. Eu não tenho essa regra de autorização misturada com a minha regra de negócio que está sendo executada. Então, aqui no caso do Express Express nós utilizamos o Midor, mas se eu fosse para um conceito aqui de um Controller, que seria uma classe, eu poderia usar o Deporator. Coloco ali o Deporator com as informações pertinentes e lá no Midor eu extraio.

**[05:45]** Da mesma forma, a gente não tem essa mistura.

---

← [Criando mapeamento das roles e permissões usando RBAC](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a08-criando-mapeamento-das-roles-e-permissoes-usando.md) · [Iniciando mapeamento com ABAC](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a10-iniciando-mapeamento-com-abac.md) →
