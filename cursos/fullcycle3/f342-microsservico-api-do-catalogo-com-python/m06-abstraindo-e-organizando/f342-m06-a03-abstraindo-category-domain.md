---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Abstraindo e organizando"
aula: 3
titulo: "Abstraindo Category Domain"
duracao: "04:44"
status: transcrita
conteudo_id: 14949
video_id: "e13e4999-774f-4584-9f90-77b8efdf86ea"
temas: []
---

# Abstraindo Category Domain

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Abstraindo e organizando](f342-m06-abstraindo-e-organizando.md)

← [Reorganizando pastas](../m06-abstraindo-e-organizando/f342-m06-a02-reorganizando-pastas.md) · [Abstraindo listagem com generics](../m06-abstraindo-e-organizando/f342-m06-a04-abstraindo-listagem-com-generics.md) →

## Transcrição

**[00:00]** Você talvez já tenha percebido que o nosso Category tem vários dados aqui que, na verdade, não são referentes apenas a uma categoria. Então, o que a gente quer agora é simplesmente abstrair isso para uma entidade, porque mais para frente a gente vai utilizar essa mesma entidade para as nossas outras entidades. Ou seja, para herdar de gênero, Cast Member e vídeo. Que nem a gente fez lá no nosso outro projeto. Então, vamos criar aqui uma classe Entity, que também é herda de BaseModel porque eu quero continuar com essas validações oferecidas pelo Pydentic. E olha só, o Copilot aqui está bem esperto. Ele já verificou exatamente o que ele sabe que são coisas comuns entre elas. O id, createdAt, updatedAt e isActive. Então, vamos só pular mais uma linha aqui, mais uma linha aqui. E agora eu vou fazer esse cara aqui, o category, herdar de entity e vou tirar tudo que já está implementado lá. Beleza?

**[00:53]** Agora, eu fiz essa refatoração e é claro que eu posso simplesmente mover... Ah, deixa eu verificar se ele tem esse refactor aqui para mim. Eu quero mover para, ao invés de category, uma entity.py. Pronto. Já movi aqui pra nosso entity.py. Beleza? E uma coisa legal do PyDent que deixa eu mostrar pra você. Vou abrir aqui um Python. From source.domain.entity import entity. Eu vou chamar de et igual a entity. Você vai ver que ele vai dar aqueles erros falando, olha, eu preciso de mais coisa. Então, vamos fazer o seguinte. Import UUID. From DateTime, import DateTime. E agora, ET igual a Entity. ID igual... Espera aí. ID igual a UUID.UUID4. CreatedAt igual a DateTime.Now.

**[01:43]** UpdatedAt igual a DateTime.Now. E isActive igual a datetime.now updated at igual a datetime.now e isActive igual a true, ok? Então eu consegui criar minha entidade, beleza? Mas, por padrão, eu posso fazer algo como et.x igual a 1, 2, 3. E olha só, o PyDentic já fala você não pode adicionar esse campo aqui, beleza? Mas se você fizer et.id igual a 1, 2, 3 ele deixa. Então, eu quero, lembra que quando a gente, no outro projeto, quando a gente estava utilizando data class, a gente geralmente fazia essas mutações através de um método update id, por exemplo. O id, geralmente, a gente não faz update, mas aqui é só um exemplo. Então, por exemplo, updated, et.updated at, ou isActive. updatedAt ou isActive. isActive igual a 1, 2, 3. Ele deixou, não deu nenhum erro de validação a princípio.

**[02:29]** Por quê? Porque o PyDantic, por padrão, ele só valida no momento da criação. E aí, geralmente, no outro projeto, a gente fazia o quê? A gente fazia um et.activate. Certo? E aí, ele tanto fazia a mut mutação quanto chamava o ponto validate. E aqui a gente não precisou implementar porque o Pydentic já implementa para a gente automaticamente a partir da nossa tipagem. O que é muito maneiro, muito legal. A gente evita ter que ficar escrevendo um monte de código repetitivo. Ok? Mas tem uma coisa ainda mais legal no Pydentic que você pode colocar uma configuração no seu modelo. Deixa eu copiar aqui. Isso está tudo na documentação deles, tá bom? Model config dizendo o seguinte deixa eu importar esse cara do Pydentic aqui eu estou deixando claro só que eu não deixo ele adicionar nenhum campo extra o que gera o comportamento padrão mas, estou deixando aqui só para você ver as opções que tem, mas o mais legal é esse validate assignments igual a true. Significa literalmente que quando você fizer um assignment, ou seja, uma atribuição de um valor a um atributo dessa entidade, ele vai verificar, ele vai validar mais uma vez. Então, se a gente parar esse terminal aqui, essa seção rodar de novo e importar, vamos lá, from source, et igual a isso. Ah, vou ter que fazer o import de novo, import id, from date time, et igual a isso aqui, beleza, consegui criar a minha entidade. Agora, se eu fizer executive igual a 1, 2, 3, você vai perceber que ele vai dar um validation error, dizendo que, olha só, precisa ser um valor booleano.

**[04:02]** Então, é só um detalhe que eu quis adicionar aqui, agora que a gente aproveitou para abstrair para uma entidade, ok? Eu quis colocar esse detalhe aqui, que eu acho muito legal essa configuração, evita muito código que a gente tem que ficar escrevendo, evita muito aquele código parecido bem com Java, que é muito comum, utilizando os setters e os getters, e enfim, acho que por essa aula é só isso que a gente precisa. Basicamente, se você quiser escrever um teste unitário para essa entity, validando que quando eu altero um atributo, esse atributo realmente tem que ser válido, fica à vontade, tá bom? Eu não escrevi aqui, mas o que importa é você entender essa nossa configuração e essa nossa abstração de categoria, ou melhor, dos atributos de categoria que, na verdade, pertencem a uma entidade.

---

← [Reorganizando pastas](../m06-abstraindo-e-organizando/f342-m06-a02-reorganizando-pastas.md) · [Abstraindo listagem com generics](../m06-abstraindo-e-organizando/f342-m06-a04-abstraindo-listagem-com-generics.md) →
