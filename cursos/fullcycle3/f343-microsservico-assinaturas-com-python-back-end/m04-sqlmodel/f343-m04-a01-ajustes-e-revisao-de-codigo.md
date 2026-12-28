---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Python (Back-end)"
modulo: "SQLModel"
aula: 1
titulo: "Ajustes e Revisão de Código"
duracao: "04:46"
status: transcrita
conteudo_id: 15896
video_id: "37dab32b-ea52-4b8d-9369-93ce47ca6bde"
temas: []
---

# Ajustes e Revisão de Código

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Python (Back-end)](../f343-microsservico-assinaturas-com-python-back-end.md) › [SQLModel](f343-m04-sqlmodel.md)

← [Renew Subscription](../m03-camada-de-aplicacao/f343-m03-a06-renew-subscription.md) · [PlanModel (SQLModel)](../m04-sqlmodel/f343-m04-a02-planmodel-sqlmodel.md) →

## Transcrição

**[00:00]** E aí pessoal, tudo bem? Nessa primeira aula do módulo 4, eu queria na verdade passar com vocês uma breve revisão de alguns pequenos ajustes que eu fiz, que eu fiquei falando, que é adicionar interface, adicionar tudo mais, e acabei não fazendo ao longo das aulas. Então eu queria só brevemente passar aqui por esse pull request, que inclusive eu vou deixar aberto para vocês, para vocês terem mais ou menos uma ideia do que eu mudei do módulo 3 para o módulo 4, antes da gente efetivamente entrar na parte do módulo 4. Então, vamos olhar aqui por camadas, vamos começar na de domínio, as mudanças foram bem pequenas, eu basicamente criei um arquivo de init, só para ficar mais fácil de importar os nossos repositórios, e aí criei aqui o nosso repositories.py com cada um dos repositórios definidos, user account, subscription repository e tudo mais. E aí aqui, pequenos ajustes também do nosso velho object, só utilizando o config dict, que é a recomendação do Pydentic, tá bom? E aí foram essas pequenas coisas, tá? Não precisa se preocupar com esse self-service agora não, não é o que a gente vai utilizar.

**[00:58]** E o notification service também cria a interface para ele, que é simplesmente uma com a mensagem e o vamos colapsando aqui pra ficar mais fácil de ver e aí o só também bem simples nada de mais acho que a gente até tinha feito isso durante a aula eu só o que que eu fiz ah tá adicionei aqui o campo o como beleza e por aí vai aí aqui tem o teste de cancelar caso vocês não tenham implementado eh e queiram ver a implementação vai tá aqui tá bom do nosso de cancelar subscription, caso vocês não tenham implementado e queiram ver a implementação, vai estar aqui, tá bom? Do nosso use case de cancelar subscription e aqui na verdade, inclusive, já tô em testes, né? Vamos voltar aqui pra application, na verdade, vamos ver um por um, olha, o cancel subscription, então, eu fiz efetivamente o que eu tinha comentado, que era adicionar aqui a interface, né? A tipagem. Então, foi bom, inclusive inclusive que até apareceu o erro para mim que eu estava utilizando getById, mas na verdade a interface definia um findById, ok?

**[01:48]** Então basicamente nos useCases eu acho que foi isso que eu fiz, vamos ver. Ah tá, aqui adicionei também uma validação no nosso campo name para garantir que seja obrigatório passar alguma coisa, então você coloca aqui o field e minLength de tamanho mínimo igual a 1. E botei uma mensagem melhor aqui de erro, e eu acho que eu esqueci de colocar a tipagem do repositório, tá bom? Mas vem aqui e coloca a tipagem do repositório, tá bom? Do plan repository, e no create user account, eu só mudei a atualizar a tipagem aqui, e também esqueci de colocar o repositório, mas enfim, pode vir aqui e colocar os repositórios que eu já tinha criado ali em domain, né? Que a gente viu, tá bom? Aqui em Repositories, tá bom? Beleza? Então esses caras você pode adicionar ali a tipagem Se quiser, pra pegar qualquer erro que apareça E aí por fim, na camada de Infra Eu tenho esse Off Service Aqui, cadê ele?

**[02:33]** Na verdade ele foi só movido, tá bom? Aqui pra dentro de Off e Infra E Notification, já mostrei Notification Service Payment, Payment Gateway também esse payment, payment gateway também, nada que a gente necessariamente precisa, tá? São basicamente só as interfaces e como eu disse na parte de teste, eu só atualizei, acho que o import de alguns lugares, ó, como você pode perceber, o in-memory plain repository, tá bom? Tá aqui, ó, vou botar aqui em fixtures, in-memory plain repository, por enquanto, e outros pequenos, pequenos ajustes, tá? Então, você pode basicamente ajustes de import de coisas que eu movi nada demais, a não ser o cancel subscription, que eu acho que eu tinha deixado como exercício, né, então tá aí a implementação pra vocês, se vocês precisarem, ok? Aí aqui acredito que eu só ajustei, ah tá perfeito, isso aqui era um problema interessante que o isActive é uma property, né, não é um atributo efetivamente, então quando você dá um isTrue, ele dá um erro, ele fala que não pode comparar uma property com um true. Eu achei meio esquisito, tá bom?

**[03:27]** Mas aí eu basicamente tirei o isTrue daqui e aí coloquei só a search isActive que aí ele vai ser calculado como posso dizer como valor verdadeiro ou falso, tá? Na verdade não é tão estranho porque o is ele compara identidade, né? E realmente uma property executive, ela não é necessariamente um booleano, digamos assim, a sua identidade. Mas, enfim, é um detalhe muito pequeno de implementação do Python, de como o Python funciona. Então, basicamente, tive que corrigir isso. Não sei o que mais eu tive que corrigir no outro teste. Acho que foi basicamente mudando as coisas, o init que eu falei. E é isso, pessoal então realmente as principais coisas foram a definição das interfaces de repositórios, adicionar essas interfaces nos nossos easy cases como tipagem, só para facilitar para o dia a dia, e essa correção pequena no nosso test subscription.

**[04:17]** Então com isso, se quiser, dá uma olhada nesse pull request para comparar com o seu próprio código, não tem tanta coisa assim, parece que muita coisa, mas são aqui 200 linhas, sendo que umas 100 são testes de Cancel Subscription. E dá uma olhadinha só para garantir que a gente continua seguindo na mesma página daqui para frente. Mas eu acredito que como algumas das mudanças foram simplesmente movendo arquivos de lugar, e eu já disse para vocês que vocês podem utilizar a organização de pastas que vocês acharem melhor, acho que não vai ter muita diferença. Mas eu queria só não passar por alto para você não tomar um susto quando a gente começar na próxima aula, tá bom

---

← [Renew Subscription](../m03-camada-de-aplicacao/f343-m03-a06-renew-subscription.md) · [PlanModel (SQLModel)](../m04-sqlmodel/f343-m04-a02-planmodel-sqlmodel.md) →
