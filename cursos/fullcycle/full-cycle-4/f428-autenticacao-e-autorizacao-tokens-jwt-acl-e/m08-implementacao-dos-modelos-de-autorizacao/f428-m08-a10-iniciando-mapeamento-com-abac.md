---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Implementação dos modelos de autorização"
aula: 10
titulo: "Iniciando mapeamento com ABAC"
duracao: "04:09"
status: transcrita
conteudo_id: 15795
video_id: "9ef0c5ba-d9d6-4323-90fa-2168d7eb2447"
temas: []
---

# Iniciando mapeamento com ABAC

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Implementação dos modelos de autorização](f428-m08-implementacao-dos-modelos-de-autorizacao.md)

← [Testando autorização usando RBAC](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a09-testando-autorizacao-usando-rbac.md) · [Tarefas ortogonais e autorização](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a11-tarefas-ortogonais-e-autorizacao.md) →

## Transcrição

**[00:00]** Uma vez agora pronto com o workback, nós tivemos o nosso primeiro exemplo, vamos pensar que essa regra definida aqui, ela não está segura. Por causa do professor e do estudante. O administrador está correto, porque o administrador pode fazer qualquer coisa. Mas um professor, ele não poderia pegar todos os cursos. Também, ele não poderia atualizar todos os cursos. Também ele não poderia atualizar todos os cursos. Ele só poderia pegar o curso que está relacionado com ele ou atualizar o curso que está relacionado com ele. Aqui na entidade de curso tem relação direta com o professor.

**[00:55]** Da mesma forma, o estudante, no caso do estudante, aqui ainda tem uma outra questão, porque tem a matrícula envolvendo o aluno aqui. Então, aqui no curso eu tenho acesso a todas as matrículas. Eu só poderia pegar um curso que eu estou matriculado. Dessa forma que está aqui, está errado. Então, aí a gente começa agora a trabalhar com o Wayback, porque eu não estou preocupado somente mais com... Porque o Wayback não cuida de papéis, não tem esse conceito lá. Mas já que eu estou trabalhando com ele, vai ser importante para poder delegar o papel do usuário no sistema, mas agora vou começar a trabalhar com outros atributos. No can do castle posso passar um terceiro parâmetro que é a condição para poder autorizar.

**[01:49]** Aqui agora vai ser bem diferente do que a gente fez, porque na hora que eu faço a autorização, vou pegar aqui o midor, que nós já fizemos a nossa modificação. No uso do can, eu passo o resource e a action. Todos os dois valores são string. Mas agora eu vou ter que passar o objeto do curso para poder fazer essa análise, porque eu estou considerando os atributos dele. Aí que entra a questão do wayback, que é o controle de acesso via atributos. Então, o curso está relacionado com o professor e o professor está relacionado com o usuário.

**[02:41]** Então, vou ter que fazer algo, tipo, analisar, pegar o professor, o usuário e o ID e comparar com o ID do usuário aqui o que isso permite é que eu passe uma anotação para poder simplificar essa verificação, então posso fazer exatamente dessa forma e eu passo aqui user ID aí ele vai falar que esse teacher user IDId aqui não existe, é só colocar um asN aqui, porque a gente não está se preocupando com a tipagem. Então, agora eu posso pegar o curso onde o ID do usuário do professor é igual ao ID do usuário corrente que está autenticado. Então, da mesma forma a gente passa para o update.

**[03:27]** Depois nós vamos fazer aqui para o student, mas agora a diferença grande vai ser na hora de fazer aqui essa verificação da habilidade, vou ter que consultar o curso. Eu não quero mostrar isso nessa aula, mas você já pode pensar como eu vou fazer aqui no CustomerRoute. Na hora de fazer a criação não tem problema, mas e na hora do update aqui? Como a gente vai gerenciar isso? Porque eu vou fazer essa consulta, eu tenho o update que vai fazer a consulta também, então a gente vai discutir isso na próxima aula.

---

← [Testando autorização usando RBAC](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a09-testando-autorizacao-usando-rbac.md) · [Tarefas ortogonais e autorização](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a11-tarefas-ortogonais-e-autorizacao.md) →
