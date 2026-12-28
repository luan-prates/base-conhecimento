---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Python (Back-end)"
modulo: "FastAPI"
aula: 1
titulo: "UserAccount Model e Repository"
duracao: "06:49"
status: transcrita
conteudo_id: 15903
video_id: "7b201a1f-f61a-4bc6-a4fb-e3e645462cb1"
temas: []
---

# UserAccount Model e Repository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Python (Back-end)](../f343-microsservico-assinaturas-com-python-back-end.md) › [FastAPI](f343-m05-fastapi.md)

← [Teste e2e - Create Plan](../m04-sqlmodel/f343-m04-a07-teste-e2e-create-plan.md) · [CreateAccount API](../m05-fastapi/f343-m05-a02-createaccount-api.md) →

## Transcrição

**[00:00]** E aí pessoal, bem-vindos ao módulo 5 e nesse módulo a gente vai criar a API Create User Account. Bom, então você vai ver que vai ser bem parecido com a nossa Plan Model, com algumas mudanças. Com a Play Model não, desculpa, com a Create Plan, com algumas mudanças. Nessa primeira aula a gente vai criar a nossa tabela e o nosso repositório, tá bom? Como vai ser muito parecido, eu resolvi colocar os dois juntos, pra gente não perder tanto tempo. ser muito parecido, eu resolvi colocar os dois juntos pra gente não perder tanto tempo. Então, vamos começar copiando, na verdade, aqui o PlanModel, porque vai ter algumas coisas que a gente vai conseguir utilizar igual, como a maioria dos imports, mas aqui, é claro que ao invés de Plan, eu vou importar de UserAccount. Então, aqui eu importo a minha UserAccount, eu acho que eu não tenho nenhum value, desses values que eu vou precisar, então vou tirar por enquanto, e aqui eu vou chamar de user account model e também vou dizer que é uma table igual a true e aqui eu posso chamar de user accounts, por exemplo. Como sempre vai ter um id com certeza e a gente vai ter alguns outros atributos né, se a gente olhar o nosso user account por exemplo, a gente percebe, vamos colocar ele aqui à direita, a gente percebe os atributos que ele tem.

**[01:12]** É claro que tem o ID de uma Entity, mas ele também, o tal do IAM User ID. Eu vou salvar como uma String, por quê? Por causa daquilo que eu falei. Geralmente, isso vai ser realmente um UUID, mas eu não tenho como garantir 100%, então eu prefiro salvar esse UUID como uma string do que acabar integrando com authentication service, por exemplo, que não seja um UUID e aí eu tenho que refazer aqui meu banco, tá bom? Então eu vou deixar ele assim e também unique igual a true, ou então como uma string e aí ele tem também o name mais uma vez, olha só, name field index também, unique igual a true, aí aqui a gente pode deixar ou não, na verdade eu vou até tirar isso, porque às vezes pode ter um nome sobre um nome igual, coincidentemente, né, e aí, vamos apagar essas coisas, com exceção do createdAt, updatedAt, a gente tem isso, isso, o e-mail, então vamos salvar aqui o e-mail, mais uma vez como string, aí o e-mail sim eu posso exigir que seja único Porque não tem como dois usuários na minha plataforma Terem o mesmo e-mail E agora vem a parte de billing address Que aqui a gente separou em objeto Mas mais uma vez O nosso banco, a nossa infraestrutura Não tem que seguir exatamente isso Então a gente vai fazer A mesma coisa que a gente fez com o Como posso dizer? O plano E vai simplesmente Denormalizar, desnormalizar e colocar tudo aqui expandido.

**[02:29]** Então a gente vai ter Billing Address Street, vai ter o nosso Billing Address City, o State, vai ter o Zip Code e por fim o nosso Billing Address Country. Então estou prefixando com Billing Address para cada uma dessas coisas. Mais uma vez, poderia sim ser uma tabela separada, mas aqui eu estou optando por fazer o caminho mais simples, tá bom? Sem me preocupar com um pouco mais ou menos de armazenamento ou endereços duplicados, até porque os nossos usuários aqui realmente só vão ter um billing address, então acaba sendo irrelevante a nível de performance aqui, tá bom? Então com isso a gente já tem essa parte e agora falta, é claro, a gente fazer o front-end, que é um plano, e no nosso caso vai ser um user account, user account e retorna um user account model. E aí, eu vou ver se o copilot vai ser esperto o suficiente pra converter, vamos ver, esperar um tempinho. Olha só, então, eu tô convertendo de domínio pra model. ID está correto, isso está correto, correto.

**[03:25]** Agora que é a parte interessante. BillingAddressStreet. UserAccount.BillingAddress.Street. Certinho. Ele conseguiu entender que isso aqui é um atributo, um objeto dentro do nosso UserAccount. Perfeito. CreatedAt, UpdatedAt e Insective. Perfeito. Isso facilita muito para essas coisas de menus. o meu arquivo. Perfeito! Isso facilita muito para essas coisas menos, não são complexas, que são mais repetitivas. O Pilot facilita demais. Então eu venho aqui, UserAccountModel, UserAccountModel e eu retorno um UserAccount, no caso aqui é um DomainObject. E aí eu acredito que se ele fez o caminho, ele vai conseguir fazer o outro também, vamos ver? User account. ID, user account model, tudo igual, aí o Billing Address aqui, ele tá, eu acho, olha só, eu acho que isso aqui funciona, tá? No Pydentic. Ele entende que essa chave que você tá passando, essa chave não, esse dicionário que você tá passando, é pra ser traduzido como esse objeto aqui, tá bom? Mas eu não gosto muito disso, então eu prefiro passar explicitamente aqui um billing, ou melhor, um address, talvez por isso que ele não tenha feito, porque ele não, ele não, eu não tinha importado, ah, from domain, user account, é isso mesmo, né?

**[04:38]** É, tá ali, perfeito. E aí, vamos ver agora se ele vai ser esperto. Street. Model Billing Address. Model Billing Address City. State. Zip Code. City. State. Zip Code. Country. Perfeito. Então com isso a gente já tem aqui o nosso modelo definido. Certo? E a gente precisa do nosso repositório. Então vamos pegar aqui mais uma vez. Os repositórios. Vamos duplicar o SQL Model Plan Repository User Account Repository e aí vou mudar o nome dele aqui para User Account e é claro que vou mudar também aqui para o meu User Account Repository que já existia a interface aqui ó, com apenas dois métodos nesse caso, tá bom? então vamos lá, opa, fui pro errado fui pro In Memory, eu quero o SQL model, perfeito.

**[05:27]** Mesma coisa, recebe uma session e o find by name aqui não é necessário, tá bom? Então posso até tirar, pelo menos eu tenho quase certeza que ele não é utilizado, mas a gente tem find by ID e tem o save. E aí a gente precisa atualizar esses caras aqui para um account ID, por exemplo, né? Vamos botar aqui, ó, account ID e retorna um user account. Vamos colocar user account ID, né? Pra ser consistente em tudo. User account ID. Statement selected, não é o plain model, é o user account model. Aí eu vou copiar isso aqui, onde. Perfeito. Só importar. Por isso que eu falei que realmente nossos repositórios aqui acabam ficando bem, bem simples, né? E aqui é User Account Model. O Entity Result.

**[06:16]** E eu acho que eu não esqueci. Ah, aqui embaixo, claro. Mais uma vez. User Account. É um User Account. O Model UserAccount Model Meu UserAccount Adiciono E vamos pesquisar por plan Remover os imports Formatar E não tem mais nenhuma referência de plan E pronto, temos aqui o nosso repositório Perfeito? Então com isso a gente está pronto para conseguir injetar as dependências Na nossa API E isso a gente vai ver na nossa próxima aula

---

← [Teste e2e - Create Plan](../m04-sqlmodel/f343-m04-a07-teste-e2e-create-plan.md) · [CreateAccount API](../m05-fastapi/f343-m05-a02-createaccount-api.md) →
