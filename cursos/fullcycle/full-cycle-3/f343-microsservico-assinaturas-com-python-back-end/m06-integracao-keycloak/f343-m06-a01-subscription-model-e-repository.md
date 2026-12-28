---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Python (Back-end)"
modulo: "Integração Keycloak"
aula: 1
titulo: "Subscription Model e Repository"
duracao: "05:23"
status: transcrita
conteudo_id: 15906
video_id: "25fb186f-593c-4972-b7c7-116095d10764"
temas: []
---

# Subscription Model e Repository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Python (Back-end)](../f343-microsservico-assinaturas-com-python-back-end.md) › [Integração Keycloak](f343-m06-integracao-keycloak.md)

← [Teste e2e - Create Account](../m05-fastapi/f343-m05-a03-teste-e2e-create-account.md) · [Subscribe to Plan API](../m06-integracao-keycloak/f343-m06-a02-subscribe-to-plan-api.md) →

## Transcrição

**[00:00]** Vamos lá pessoal, agora a gente está no módulo 6 e a gente vai tratar, ou melhor, implementar a nossa API de Subscribe to Plan. E a primeira coisa que a gente precisa é definir o nosso modelo. Então mais uma vez, vamos copiar aqui e vamos criar o nosso Subscription Model. Vamos alterar os nomes aqui necessários para Subscription Model. Não é mais User Account. A gente agora na verdade tem aqui Subscriptions e vamos começar a alterar as coisas, não tem mais é userId, mas na verdade a gente tem uma userId e vai ser um UUID e vai ser uma foreignKey e para fazer uma foreignKey a gente diz assim ó, pronto, UserAccounts.id e eu vou colocá-la como um index também, tá bom?

**[00:47]** Porque a gente vai poder fazer busca, por exemplo, pelo id do usuário se a gente quiser. Eu gostaria que isso fosse otimizado. Enfim, então é assim, essa é a sintaxe para definir uma chave estrangeira no nosso modelo do SQL Modo, muito simples, né? Mas ela não tem uma chave estrangeira só pra userID. A subscription, ela liga um usuário a um plano, certo? Então a gente tem que ter aqui, deixa eu comentar isso tudo, não vou apagar isso tudo, um planID, e também vai ser uuid field foreign key igual a plans ponto, exatamente, plans ponto id index igual a true. Perfeito. E aí os outros campos que a gente tem vão ser o startDate, que vai ser um dateTime. Vão ser o endDate, que também vai ser um dateTime.

**[01:35]** E, espera aí, strale, que vai ser um booleano. Eu vou colocar como default falso. E a gente tem por fim o status eu vou representar aqui como uma string tá bom? e eu vou colocar aqui como default a minha subscription status.active não sei se você lembra desse valor faz tanto tempo que a gente escreveu ele mas basicamente a gente tem o active e o cancelled ok? então com isso eu acho que eu já peguei todos os valores que eu precisava e eu preciso, é claro, atualizar aqui de user account para uma subscription. Subscription. Importar o meu domínio. Eu retorno uma subscription model. Perfeito. E aí, eu espero que o Copilot me ajude aqui. Vamos ver.

**[02:25]** Perfeito. User ID, PlanId, pegando dele direitinho. Todos os campos estão definidos. Ótimo. E a mesma coisa agora aqui, ao invés de UserAccount. Model é um Subscription. Model. Subscription. Model. E retorna um Subscription. Tomei Object, né? E aí a mesma coisa. Return. Vamos ver se ele vai me facilitar aqui. Perfeito, subscriptionModel, todos os valores definidos. Olha que legal, isso aqui é importante, tá? Ele converte a string, ok? Em um enum para garantir que está seguindo direitinho a tipagem do nosso domínio. Então, como sempre, a nossa infraestrutura depende do domínio e não o contrário. Então, ela segue a regra do nosso domínio e com isso a gente já tem o nosso módulo definido. E o nosso repositório, como sempre, muito, muito fácil. A gente vai copiar esse cara aqui e ao invés de user account vai ser subscription repository.

**[03:28]** Então, eu vou trocar aqui User Account por... Não estou conseguindo trocar, vamos ver... Ah, pronto. Subscription. Ele importa de Subscription Repository. A gente já definiu a interface lá atrás. E vamos verificar? Ele tem um FindById, FindByUserName e um Save. Desculpa, ByUserId. Lembra a gente conseguia achar dado um usuário qual que é a subscription dele, né? Então, a gente tem que ter um find by id, find by user id e inclusive vou deixar o corpality corrigir pra mim e ele na verdade tá até errado porque ele tá com model e eu vou trocar todos esses por model por enquanto e depois vamos ajeitando. Vamos lá. Então aqui eu apaguei, vamos importar novamente. Eu quero achar por id. Aqui ao invés de user account id, subscription id. Ao invés de option user account eu retorno o optional subscription.

**[04:21]** O meu statement eu vou buscar na tabela de subscription, vou buscar qual tem o id igual ao id que eu passei, perfeito, executo meu statement na minha seção e retorno por fim um toEntity do meu resultado, se ele existe, se não eu só retorno none, beleza. Statements, Subscription Model, perfeito. Executo meus Statements e retorno, caso ele exista. E por fim, salvar, não é User Account. Aqui vai ser, peraí. User Account, vou trocar para Subscription. Subscription. E aqui também, Subscription. Então eu estou salvando um domínio subscription, eu crio um modelo a partir dele, adiciono o modelo nessa seção e faço um commit dessa seção perfeito, atualizei os imports formatei o nosso código e agora nosso repositório está pronto pessoal, muito muito fácil né vamos então terminar a aula por aqui e eu espero vocês na próxima aula

---

← [Teste e2e - Create Account](../m05-fastapi/f343-m05-a03-teste-e2e-create-account.md) · [Subscribe to Plan API](../m06-integracao-keycloak/f343-m06-a02-subscribe-to-plan-api.md) →
