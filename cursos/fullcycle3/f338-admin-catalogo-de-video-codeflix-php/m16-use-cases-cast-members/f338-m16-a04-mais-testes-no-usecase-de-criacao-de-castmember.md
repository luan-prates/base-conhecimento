---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases cast members"
aula: 4
titulo: "Mais testes no usecase de criacão de castmember"
duracao: "04:16"
status: transcrita
conteudo_id: 8066
video_id: "329ac782-f2e1-49b3-84c0-ce8063d1261f"
temas: []
---

# Mais testes no usecase de criacão de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases cast members](f338-m16-use-cases-cast-members.md)

← [TDD no usecase de criação do castmember part 2](../m16-use-cases-cast-members/f338-m16-a03-tdd-no-usecase-de-criacao-do-castmember-part-2.md) · [TDD e usecase de listar o cast member pelo id](../m16-use-cases-cast-members/f338-m16-a05-tdd-e-usecase-de-listar-o-cast-member-pelo-id.md) →

## Transcrição

**[00:00]** Agora o que é que eu vou fazer, eu vou simplesmente finalizar o nosso teste de unidade do GTO, não do GTO, do nosso use case de criação de um novo Cast Member. Então, vim aqui dentro de testes, Unity, Use Case, Cast Member. E o que que a gente ainda pode testar aqui? De certa forma tá bem ok, tá bem tranquilo, tá bem exatamente como precisa ser mesmo. Mas, nele aqui eu vou fazer mais uma verificação, onde eu vou verificar exatamente o que ele tá retornando, verificar se ele realmente tá retornando um ID, verificar se ele realmente tá retornando, por exemplo, não só o ID, mas se ele tá retornando um name, tipo, todas essas informações eu quero verificar se ele realmente tá retornando.

**[00:46]** Então, pra gente verificar que o ID, no próprio retorno de identidade do ID, não tem nada. Então, eu vou gerar aqui um ID. Vou verificar. Então aqui vai retornar. And return this to ID. Então, eu vou verificar aqui, se ele realmente tá retornando um ID, nosso assert aqui. Passa um disso. Assert equals. Opa. Equals. Esperado o nosso ID.

**[01:33]** E que eu vou verificar se nesse response, que é um de two, se o parâmetro ID corresponde. Fala o teste. Não passou, porque aqui ó. Aqui eu dou uma coisa. Ah tá, tá, tá. Verdade, verdade. Por que? O nosso create lá, a gente gera uma nova instância, então ele me devolve um ID diferente. Então tá certo. Na realidade, aqui eu só preciso verificar se é não-empty. Nem preciso disso aqui. Se eu estivesse atualizando, aí sim eu precisaria gerar um ID e verificar certamente. Retornar o ID que foi atualizado, aí tudo certo. Nesse caso aqui, é mais simples. Esqueci que esse teste aqui é para o nosso de relocated. Então, o nosso é not empty.

**[02:18]** Então não pode estar vazio. Precisamente o nosso response ID. Perfeito. Response ID. Onde que eu? Volto de novo. Passou. Maravilha. Vou verificar também se está retornando ou não. Agora sim eu posso passar 7 equals. Equals. Eu quero verificar se está retornando este name daqui. Eu pego o response. Name. Perfeito. O que mais eu posso verificar? Verificar se também não-empty para a data. O nosso grade.

**[03:05]** GradeAt. E, por último aqui, eu vou testar justamente... Vamos testar aqui. Vou jogar na ordem certa. Vamos testar o ID, o name, o gradeAt. Aqui eu vou testar agora. Justamente o nosso type. E o tipo aqui, tem que ser 1. Opa. Type, type, type, type. ExpectedType. Vamos ver por que. Eu investi. Estou provando que está no type e igual a 1.

**[03:51]** Não podia ter falhado. Então a gente espera 1. E o que ele me recalou é no type. Agora sim. E passou. Beleza. Então agora a gente tem uma cobertura maior de testes ainda. A gente validou justamente até mesmo o que está retornando o nosso useCase. Perfeito. É isso que a gente precisa.

---

← [TDD no usecase de criação do castmember part 2](../m16-use-cases-cast-members/f338-m16-a03-tdd-no-usecase-de-criacao-do-castmember-part-2.md) · [TDD e usecase de listar o cast member pelo id](../m16-use-cases-cast-members/f338-m16-a05-tdd-e-usecase-de-listar-o-cast-member-pelo-id.md) →
