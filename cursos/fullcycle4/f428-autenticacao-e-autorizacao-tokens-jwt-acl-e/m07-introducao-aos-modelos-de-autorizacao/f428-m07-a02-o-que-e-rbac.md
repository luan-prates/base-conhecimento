---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Introdução aos modelos de autorização"
aula: 2
titulo: "O que é RBAC"
duracao: "05:19"
status: transcrita
conteudo_id: 15782
video_id: "1204f8d7-8419-4e48-89c6-d686f5894d19"
temas: []
---

# O que é RBAC

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Introdução aos modelos de autorização](f428-m07-introducao-aos-modelos-de-autorizacao.md)

← [Introdução aos modelos de autorização](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a01-introducao-aos-modelos-de-autorizacao.md) · [O que é ACL](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a03-o-que-e-acl.md) →

## Transcrição

**[00:00]** Vamos começar pelo modelo de autorização que talvez seja o mais conhecido, o mais popular, que é o RBC, que significa Role Based Access Control. Este modelo se baseia em papéis. Cada usuário terá um papel dentro do sistema. E esse papel pode estar relacionado com o seu cargo dentro da organização. E este papel tem uma relação com as permissões do sistema. Então, cada papel terá uma lista de permissões do que o usuário pode fazer ou não. Essas permissões é o que o usuário pode executar. Ele pode consultar um curso, cadastrar um produto, excluir um usuário. Cada papel vai ter a sua lista limitada de permissões. Mas não se limita somente a isso. Um usuário pode estar relacionado com uma ou mais permissões. Ele pode ser um gerente, mas também poderia ter uma permissão de um professor dentro de um contexto educacional.

**[01:08]** Então, ele herdaria as permissões de gerente e também de professor. Nós podemos ter refinamentos até que um papel herda de outro, como ali no conceito da orientação a objeto. Isso falando-se em termos de implementação. Então é muito simples entender esse modelo de autorização, porque provavelmente até você já tenha lido ou até implementado algo do tipo. Esse modelo, inclusive, ele faz parte de várias ISOs, de vários padrões de qualidade de software. Estou dando um exemplo de aplicações da área hospitalar. Se você quer homologar aplicações hospitalares, você vai ter que trabalhar com o RBAC. Isso existe em vários países. A gente pode fazer muitos sistemas utilizando esse modelo aqui e depois, caso haja necessidade, implementar, combinar com outros modelos. Vamos ver um exemplo prático.

**[02:16]** Um sistema de RH com o perfil de administrador, eu tenho acesso irrestrito a todos os recursos. O gerente pode visualizar e editar perfis dos funcionários. Já o funcionário pode visualizar seu próprio perfil, mas não pode editar. Nós podemos fazer uma tabela em que numa coluna tem a lista de papéis ou dos perfis e na outra todas as permissões e marcando quais permissões cada papel tem. E é isso forma RBAc. A vantagem desse modelo de autorização é que é um modelo simples de fazer a implementação.

**[03:08]** A desvantagem é que ele não é um modelo flexível e se eu tiver uma autorização mais complexa, mais específica, orientada a recursos, por exemplo, orientada a recursos, por exemplo, se eu tiver que dar uma permissão aos usuários que eles podem acessar um determinado arquivo no meu sistema, e se isso for recorrente, eu começar a ter que aplicar permissões baseadas em recursos específicos, a RBAC somente pode tornar o trabalho mais complicado. Por quê? Ela não é baseada, orientada a recursos. Então, eu acabaria criando novos papéis nesse caso, porque se eu coloco assim, vou colocar que gerentes podem acessar o arquivo.pdf, mas se daqui a pouco pessoas que não tem o papel de gerente necessitem acessar esse arquivo aqui? A resposta seria acabar criando um papel com o nome daquele arquivo. Então teria uma role arquivo xpto.pdf. Então quem incorpora esse papel tem acesso.

**[04:41]** Mas aí faz com que eu tenha que criar muitas roles e vai ficando cada vez mais difícil de fazer esse gerenciamento. Então a desvantagem é justamente que ele não é um modelo muito flexível. Para um contexto mais amplo, nós vamos ter que combiná-lo com outros modelos de autorização. Mas para começar num sistema, nós podemos começar pelo próprio RBAC. Ele vai ser muito utilizado em sistemas desktop e sistemas web.

---

← [Introdução aos modelos de autorização](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a01-introducao-aos-modelos-de-autorizacao.md) · [O que é ACL](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a03-o-que-e-acl.md) →
