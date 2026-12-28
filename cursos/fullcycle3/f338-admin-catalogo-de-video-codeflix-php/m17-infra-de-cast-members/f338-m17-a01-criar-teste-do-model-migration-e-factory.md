---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infra de cast members"
aula: 1
titulo: "Criar teste do model migration e factory"
duracao: "07:30"
status: transcrita
conteudo_id: 8142
video_id: "d243f3eb-16b2-4e22-a24a-a40a2a88e4b1"
temas: []
---

# Criar teste do model migration e factory

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infra de cast members](f338-m17-infra-de-cast-members.md)

← [TDD e usecase de deletar o cast member](../m16-use-cases-cast-members/f338-m16-a10-tdd-e-usecase-de-deletar-o-cast-member.md) · [Iniciando os testes do repositório](../m17-infra-de-cast-members/f338-m17-a02-iniciando-os-testes-do-repositorio.md) →

## Transcrição

**[00:00]** Olá! Seja bem-vindo, seja bem-vindo a nossa camada de infra. Agora a gente vai trabalhar na parte de infra justamente do nosso Cast Members. Então, vamos trabalhar na prática neste módulo a partir de agora. Ou seja, nessa etapa do nosso projeto. Vamos lá! Primeira coisa, eu vou acessar aqui o meu terminal. O meu projeto aqui. E vou criar o nosso módulo. Vou pegar perto o meu 12 pontos módulo. Vou criar o nosso módulo de Cast Members. Vou passar o parâmetro "-m", para criar também o arquivo de Migration correspondente. Enquanto vai criando aqui. Eu posso acessar aqui o Database, Migrations. Temos aqui a nossa tabela de Cast Member. O que a gente tem aqui?

**[00:45]** Ele tem estrutura semelhante a outras tabelas. Por exemplo, essa daqui. Bem semelhante. Posso ter qualquer estrutura aqui para adiantar para a gente. O nome da tabela, se é realmente Cast Members. Temos o ID. O Name. E teremos também um Type. Este Type aqui, eu poderia trabalhar com o Enum. Mas aí, ficaria a critério do banco, ou InstoraExcept e tudo mais. Mas a gente já tem todo este controle no coração da nossa aplicação. Que é justamente lá no nosso domínio. Justamente na nossa entidade. Ali já está tudo certo. Então, o que a gente pode fazer? Eu não controlo aqui os tipos que pode ser. No caso é 1 e 2. Quem vai controlar isto aqui é o coração do nosso software. E é assim que tem que ser. Perfeito. A estrutura é isso. E aqui no nosso módulo, antes de implementar ele e fazer o que tiver que ser feito.

**[01:35]** Eu vou criar o nosso teste. Teste de unidade. Se eu rodar este teste aqui, não tem nenhum teste inefetível, claro.

**[03:13]** Vou rodar todos os testes simplesmente para falhar, porque o nosso modelo não tem este factor, não tem este trait, não tem este fillable, não tem estes castes lá, não tem completo. Vou rodar aqui um CTRL ALT F, veja que falhou. Está falando aqui o que está esperado, o que é que tem, não está esperado isto, não tem nada. Enfim, então vamos fazer passar para os testes. Agora vem o nosso Cast Member, posso copiar aqui do de categoria, por exemplo. Eu copio aqui, eu deixo os castes tudo para facilitar para a gente. Beleza. E vem aqui no nosso modelo, Cast Member e atualiza. Agora ele implementa assim. Ele tem as colunas, id, name e type.

**[04:06]** Implementa em falso, perfeito. Passa o caste do nosso string id, não tem executive e só isso. Se eu voltar agora e rodar de novo, já passou. Então, maravilha. E para finalizar, como a gente já definiu a estrutura da nossa tabela ali, já roda o nosso migration. Ctrl F, Alt F, mais break, para criar a nossa tabela de Cast Members. E é isso. E como a gente ainda tem um tempinho, ou seja, foi bem produtivo aqui o nosso teste, como ele já está bem... ou seja, a gente criou uma estrutura de teste que facilita bastante, a estrutura que facilita bastante, a gente centralizou todos os nossos testes com este model test case. Foi bem inteligente, sacada? O que nós já podemos fazer? Criar a nossa vector. É justamente a vector que a gente vai utilizar para o nosso teste de integração, para criar Cast Members, enfim.

**[04:54]** Ctrl J, abrimos o terminal aqui de novo, criamos a nossa vector. Criou a nossa vector aqui. Vamos fazer o database. Temos agora a nossa vector nova aqui. Posso copiar de categoria, já que ela vai ser bem semelhante. Copiar de novo. Aqui temos o ID, selecionamos o tipo ID. Name. E esse type aqui eu posso gerar ele de forma randômica. Aí eu tenho ainda uma estratégia que eu poderia fazer. Eu posso pegar os próprios valores do nosso enum lá e gerar eles aqui.

**[05:40]** Por exemplo, criar aqui um types. São os tipos que a gente pode trabalhar. Aí eu pego o nosso enum, o nosso Cast Member type. Importou ele aqui. Importou, beleza. Vou criar um array com os tipos. Como a gente tem apenas dois tipos, vou cruzar e assim fica bem fácil. Vamos pegar o ator. E eu vou pegar aqui o Cast Member type de novo. E vou pegar o diretor. Pronto, agora eu tenho as duas opções. E neste type aqui, eu vou pegá-lo de forma dinâmica. E para isso, eu posso usar aqui esse ArrayRange. Ele vai pegar os índices dessa array, ou seja, eu passo essa array de types aqui. Quais são os índices dele? 0, 1.

**[06:26]** Hora vai ser 0, hora vai ser 1, hora vai ser 0 de novo. Pode repetir, enfim. Então aqui ele pega o índice. Como eu tenho o índice, agora eu pego o types e pego o índice aqui. Seria 0, 1. E com isso a gente vai ter uma dinâmica. Deixa eu importar aqui esse str. O VSCode nunca acha uma extensão que eu consiga importar. Não sei porquê. Vamos importar manualmente. Use Inluminate. Dentro de Support. Str. Vamos importar hoje, vamos analisar o namespace. Beleza? Aqui está o que? O nosso atractor. Agora ele vai criar um seed, mas não precisa, porque eu importo para mim esse atractor aqui, para a gente conseguir fazer os nossos tests.

**[07:16]** Então está pronto. Se você quiser ter esse atractor aqui, pode testar, seu artisan thinker ele roda. Mas no geral está pronto. Etapa inicial concluída. A gente consegue criar a nossa camada de repositor e tudo mais. Bora, até a próxima aula.

---

← [TDD e usecase de deletar o cast member](../m16-use-cases-cast-members/f338-m16-a10-tdd-e-usecase-de-deletar-o-cast-member.md) · [Iniciando os testes do repositório](../m17-infra-de-cast-members/f338-m17-a02-iniciando-os-testes-do-repositorio.md) →
