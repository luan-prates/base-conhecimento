---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Implementação dos modelos de autorização"
aula: 16
titulo: "ABAC e restrições de campos em criação e atualização"
duracao: "07:46"
status: transcrita
conteudo_id: 15801
video_id: "131365e3-864d-476b-9e2f-6058699c0c33"
temas: []
---

# ABAC e restrições de campos em criação e atualização

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Implementação dos modelos de autorização](f428-m08-implementacao-dos-modelos-de-autorizacao.md)

← [Adicionando autorização em mais métodos da camada de serviço](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a15-adicionando-autorizacao-em-mais-metodos-da-camada.md) · [Mais testes com ABAC com restrições mais especificas](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a17-mais-testes-com-abac-com-restricoes-mais.md) →

## Transcrição

**[00:00]** Num sistema como esse de gestão de escolas, em que somente os administradores podem criar os cursos, eu posso querer limitar, num update aqui do professor, quais campos que ele pode mudar. Vamos supor que eu só pode mudar a descrição. Isso é algo bem comum. Você quer limitar as informações que os usuários, às vezes, podem alterar, editar de uma entidade. Nós conseguimos fazer, isso faz parte também de autorização. Olha só, eu posso definir aqui um terceiro parâmetro, jogando a condição para o quarto, e a descrição vai ser o campo permitido aqui para o caso do professor. para o caso do professor.

**[00:48]** Aí aqui no curso, esse método inclusive pode ser abstraído, ele pode ficar, não precisa ficar aqui, eu joguei aqui apenas por conveniência. Vai ser um método para ver se o campo é permitido, porque a verificação, no caso aqui do Castle, ela é separada. Você verifica se ele tem habilidade e verifica a questão do campo de forma separada. Então, com essa funçãozinha aqui dele, que é o permittedFieldsOf do Castle, eu passo a habilidade, qual é a regra, eu consigo pegar fields. Então aqui eu estou fazendo uma condição para que se eu não tiver fields, esse fields pode ser undefined, jogar um array vazio.

**[01:43]** Então quando eu tentar pegar aqui com update course, ele vai me devolver um description, mas se eu estivesse usando um create sem fields, ele vai me retornar um array vazio. E aqui eu joguei um console.log para a gente poder ver. Então, os campos são permitidos se eu não tiver passado nenhum campo, se eu não estiver querendo alterar nada, ou se os fields permitidos for um array vazio, porque vai cair justamente nessa condição, ou se cada campo que eu passei com esse array, eu consigo ver se cada um está presente nos campos permitidos. Então agora no update, vai mudar um pouquinho, porque eu vou ter que fazer aqui uma análise dos campos também.

**[02:35]** Então, eu quero pegar aqui em cima os campos para atualização. Aqui do meu data, eu faço esse object keys, que vai extrair todas as keys do objeto. Então, eu filtro toda que o valor está diferente de undefined, porque no update aqui eu não sou obrigado a passar todas as informações, eu posso passar a informação que eu quiser. Então ele vai extrair, ah, eu estou querendo atualizar somente o name, ou estou querendo atualizar somente o description. Ok, então eu posso olhar aqui para essa regra, se eu tiver habilidade e eu não tiver o ability can update course, ou this is field allowed.

**[03:49]** Aí aqui, eu tenho que tomar devido cuidado. Acho que eu vou colocar isso, porque vai ficar muito grande esse if. Não tem problema se eu for analisar aqui. Numa próxima linha, então, eu passo habilidade, update course com os campos. Eu não preciso usar o objeto aqui no resource, mas seria uma opção também. Nesse resource, como estou colocando o n, ele aceita tanto a referência da entidade ou o objeto. Então também ele dá um erro, aí aqui seria a questão de a gente fazer um tratamento melhor, falar que você não tem permissão para poder atualizar outros campos, isso seria importante, mas é mais uma regra que não acrescentou muito código, eu poderia até jogar isso aqui no outro método também.

**[04:50]** Isso pode ser usado lá no Create. Tá, então agora com essa mudança, ficou bem mais restrito, estou rodando aqui a minha API, então eu faço aqui o login com os três. Na verdade, até com o professor dois não precisaria, mas vamos criar aqui o curso. Então, na hora de fazer a atualização aqui com o professor dois, eu não estou autorizado a fazer essa atualização dois. Ele fez aqui a nossa consulta e acabou chegando no description então voltar aqui pro o course. Service.

**[05:47]** Talvez seria interessante que a gente colocasse isso aqui, porque é bom que ele dê um 404, senão a gente altera o comportamento. Então, depois que eu vi que o curso existe, é aí que eu vou verificar se eu tenho permissão para poder fazer aquela atualização com os campos em questão. Aí aqui, se eu quiser, eu posso passar o objeto em vez do curso. Então, vamos lá. Vou fazer aqui o login. É até bom que a gente fez esse teste com o professor 2.

**[06:34]** Então vou só tentar fazer aqui, um course not found. Agora, se eu for um administrador, eu tenho que conseguir fazer o update. Aí consegui fazer o update. Aí consegui fazer o update. Agora, se eu for um professor 1, que tem relação com o curso, ele vai ter que me bloquear. Aí não estou autorizado. Se eu arrancar o name, eu consigo fazer a autorização. Então, muitas vezes a gente quebra a cabeça pensando em como solucionar isso. Esse conceito pode fazer parte da própria autorização, ele faz parte dessa regra de autorização, você não está autorizado a manipular esses campos, às vezes a gente faz isso como um conceito fora. também faz parte dentro do ABEQ. Agora estou analisando os campos que eu posso atualizar. Então aqui entraria os atributos, mais atributos e também o contexto. Então aqui a gente fecha o nosso ABEQ, eu só quero atualizar depois a regra aqui para o estudante para ver se de fato está funcionando corretamente a busca dele do curso.

---

← [Adicionando autorização em mais métodos da camada de serviço](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a15-adicionando-autorizacao-em-mais-metodos-da-camada.md) · [Mais testes com ABAC com restrições mais especificas](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a17-mais-testes-com-abac-com-restricoes-mais.md) →
