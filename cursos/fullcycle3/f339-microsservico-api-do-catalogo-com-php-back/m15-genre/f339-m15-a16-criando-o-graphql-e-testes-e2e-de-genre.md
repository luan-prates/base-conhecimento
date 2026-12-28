---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Genre"
aula: 16
titulo: "Criando o graphql e testes e2e de genre"
duracao: "08:21"
status: transcrita
conteudo_id: 11432
video_id: "005404f3-9be4-4894-b26f-284ab7c03387"
temas: []
---

# Criando o graphql e testes e2e de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Genre](f339-m15-genre.md)

← [Criando a api e testes e2e de genre](../m15-genre/f339-m15-a15-criando-a-api-e-testes-e2e-de-genre.md) · [Criar os tests unit entidade de cast members](../m16-cast-members/f339-m16-a01-criar-os-tests-unit-entidade-de-cast-members.md) →

## Transcrição

**[00:00]** Então agora a gente vai criar o nosso GraphQL. Novamente a gente vai fazer os nossos testes. Nem vou testar em uma ferramenta como a gente fez lá no multicategoria, eu vou ser mais produtivo aqui. A gente vai fazer o teste para garantir que está retornando do jeito que a gente precisa. Beleza. Então eu vou vir aqui na área de testes. Vamos lá pelo teste. Feature. Nós temos aqui o nosso GraphQL. E tem aqui, olha, até agora, GraphQL test. Ctrl Shift S. Eu vou escrever aqui com o nome de general. E aqui tem os procedimentos padrões. O nosso, onde quer categor, coloca general, quer categor, eu coloco general, general, quer categor. Não tem nenhum. Beleza. Então aqui já está bem encaminhado.

**[00:52]** Vamos ver se tem alguma coisa para se refatorar. Provavelmente não vai dar certo porque os dados não estão diferentes. Vamos ver aqui. Aqui mudou algumas coisas bem importantes. Porque a gente está passando aqui os dados, eu estou passando a description. E a gente não tem mais description. Muda muita coisa. Eu vou tentar deixar esse teste o mais certo possível. Nós temos o case1. Passou vários datasets aqui. Isso é bem importante. Passou um id e um name. Id, name, executive, id, name, executive, id, id. É o que eu estou solicitando. E o values expert. Então estou passando isso e espero isso. Estou passando id descriptions que nem precisam nesse case 4 porque a gente nem tem description.

**[01:57]** Description, description, port, keys, executive. Beleza. Keys aqui eu nem preciso. Description. Beleza. Então aqui ficou 5. Corrigi os datasets. No caso aqui do single. Eu tenho que pegar um generalizador correto. Vamos pegar um outro aqui diferente. Vou pegar esses dados. Eu pego o id dele. Eu passo esse id. Beleza. Eu quero o nome.

**[02:52]** Id e o nome. Eu espero que o nome seja esse daqui. Beleza. Então eu espero que o nome seja esse. E o id é o mesmo que eu passei. Estão bem delicados esses testes aqui. Description eu não preciso de nada. E é isso. Dependendo do nome, o id e o name. Remova essa linha aqui. Esse teste agora com id. Vai ficar diferente. Id. Beleza. Então aqui está feito. Agora vamos lá para a implementação em si. Essa roda obviamente vai falhar porque o gráfico não está respondendo para esses resources que a gente está tentando pegar aqui. Generals e Gen. Beleza. Vamos começar aqui. No nosso GraphQL. Nossos tipos. CategorizeType. Vou pegar aqui agora o nosso GeneralType. Coloco General. CategorizeType. Beleza. Temos o id, o name, não tem description. Bem fácil. Agora a gente tem aqui a nossa carry. Até

**[04:37]** esse cara aqui né. Deixei ele dentro de General. De Generals. Carry. Não consigo colocar aqui. Vou criar um folder. Tudo que é relacionado a parte de General, eu jogo isso aqui para cá. Eu tenho que atualizar o namespace. Carry. Generals. Agora a gente vai fazer o padrão. CategorizeType. Coloco General. CategorizeType. Coloco Generals. Beleza.

**[05:49]** Está tudo certo aqui. Agora eu vou pegar isso daqui. Renomear o arquivo primeiramente. Pronto. E agora que a gente vai fazer os nossos contragás. CategorizeType. Coloco General. CategorizeType. Coloco General. Beleza. As regras. Perfeito. Então a gente criou a nossa carry. Temos o nosso type. E agora basta registrar esse cara. A gente configura o nosso GraphQL.

**[06:42]** E a gente vem aqui e registra esse carinha. Nós temos aqui as carries. Vamos duplicar elas. Generals. E aqui a gente passa o nosso General. Veja se o namespace ficou certo. O namespace desse aqui está certo. Mas esse aqui faltou. Vem para cá. Esse aqui é o General. Beleza. Este baixo ficou dentro de Generals. General Carry. E o nome dele é Perfeito. Vamos registrar outro tipo. Nosso General Type. Perfeito. Está feito. Nossa parte do GraphQL está feita. É um processo simples depois de estar feito. Nem reexpliquei de novo porque a gente já tinha feito isso. E vamos pegar o nosso teste e testar ele.

**[07:55]** Será que vai de primeira? Se for, é um grande susto se não fosse feito. Roda esse aqui primeiro. Passou. É difícil acreditar que passou. E rodar todos agora. Realmente passou. De primeira. Bacana. Feliz e meio sem acreditar. Então é isso aí. Bora continuar.

---

← [Criando a api e testes e2e de genre](../m15-genre/f339-m15-a15-criando-a-api-e-testes-e2e-de-genre.md) · [Criar os tests unit entidade de cast members](../m16-cast-members/f339-m16-a01-criar-os-tests-unit-entidade-de-cast-members.md) →
