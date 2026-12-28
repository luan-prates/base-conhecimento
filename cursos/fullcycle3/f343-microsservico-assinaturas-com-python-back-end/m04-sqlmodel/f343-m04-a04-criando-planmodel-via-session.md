---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Python (Back-end)"
modulo: "SQLModel"
aula: 4
titulo: "Criando PlanModel via Session"
duracao: "04:58"
status: transcrita
conteudo_id: 15899
video_id: "749316b5-17e4-420d-ae17-d6a83042dfa0"
temas: []
---

# Criando PlanModel via Session

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Python (Back-end)](../f343-microsservico-assinaturas-com-python-back-end.md) › [SQLModel](f343-m04-sqlmodel.md)

← [Criando PlanModel via Session](../m04-sqlmodel/f343-m04-a03-criando-planmodel-via-session.md) · [SQLModelPlanRepository](../m04-sqlmodel/f343-m04-a05-sqlmodelplanrepository.md) →

## Transcrição

**[00:00]** Pessoal, agora que a gente definiu o nosso modelo, eu queria mostrar para vocês como a gente consegue criar tabelas utilizando aqui o nosso SQL Model, tá bom? Então eu digo criar tabelas de verdade em um banco de dados. E para isso a gente vai utilizar para motivos de teste e para desenvolvimento local o SQLite, porque ele já vem instalado com o Python. Então sem mais falação, vamos começar aqui iniciando uma sessão do IPython. Então só verifica que você está com o seu ambiente virtual ativo, tá bom? E eu vou utilizar o IPython, mas você digitar Python seria a mesma coisa. Só que o Python tem uma interface um pouquinho mais agradável. Então eu vou precisar importar algumas coisas aqui do SQL Model primeiro. Para um SQL Model, a Session, um SQL Model, Recreate Engine. Eu vou precisar importar também a minha, o modelo que eu acabei de definir, tá bom?

**[00:46]** Aqui é o plan model. Então eu vou importar, apesar de eu não utilizá-lo diretamente, ele tem que estar importado, porque ele é definido em outro arquivo, para que o SQL model, na hora de criar, eu falar para ele criar as tabelas, ele consiga encontrar esse arquivo. Então agora eu defino uma URL aqui para o nosso banco de dados, por exemplo, vamos utilizar o SQLite, então a interface, a API dele é assim, 3 barras, ponto, barra, e aí o nome do seu banco, por exemplo, subscription-service.db. Deixa eu colocar aqui com underscore, então a gente tem o SQLite, 2 pontos, 3 barras, ponto, barra, para dizer que eu estou criando na raiz atual, no folder atual, e o folder atual vai ser a raiz do projeto nesse caso, tá bom? Então, defini essa variável e vou criar uma engine para o nosso banco de dados, que basicamente recebe a URL do banco de dados, tá bom?

**[01:34]** Então, assim que essa engine foi criada, eu usei a variável errada, é URL, eu consigo finalmente fazer o seguinte, eu vou dar um sqlmodel.metadata.createall. Vamos ver uma coisa? Deixa eu abrir um outro terminal aqui. Nesse instante, você vai ver que a minha pasta raiz está sem nada. Eu vou dar o createall. Teoricamente, agora é para ter um novo arquivo que representa o nosso banco de dados SQLite. E eu consigo acessar esse banco e verificar as tabelas. Olha só, está aqui a tabela Plans. Então, eu vou dar um Select All From Plans e você vai ver que realmente não tem nada. Então, vamos tentar criar um novo plano agora? E para fazer isso, eu preciso de uma sessão. Uma sessão, basicamente, do nosso banco de dados. Nada mais é do que uma... é como ele define uma transação, digamos assim.

**[02:25]** Você inicia uma sessão, você faz as mudanças no banco de dados, você adiciona objetos a essa sessão, e por fim você dá um commit nessa sessão para efetivamente persistir aquelas mudanças no seu banco de dados. Então, basicamente, a gente vai ter que importar algumas coisinhas. Deixa eu ter uma colinha aqui. Vamos ver se eu consigo fazer múltiplas linhas. Então, importei o meu plano como o domínio, importei o meu monetary value, ok? E vou pegar a seção, e para isso eu faço session igual a session, e passo aqui a engine que eu acabei de criar ali em cima, tudo bem? E aí agora eu consigo adicionar objetos a essa seção. Então vamos criar aqui o nosso plano. Plan igual a plano, nome, standard, price, acho que está tudo certinho. Perfeito. E agora eu posso fazer um plan model que vai ser igual a plan model ponto from entity e passo a minha entity aqui. Tudo deu certo. Ele criou agora um plan model.

**[03:16]** Olha só. Perfeito. Já é aquele modelo que a gente tinha definido, tá bom? Como parte do nosso SQL model. E agora eu posso fazer um session ponto add esse meu plan model plan model eu dei o add você vai perceber que se eu vier aqui ainda não tem nada na tabela dos nossos planos ok porque eu preciso por fim na verdade fazer um commit né então eu adicionei e agora eu faço um session ponto comit pra efetivamente persistir essa seção e agora sim, quando eu dou um select all from plans você vai ver que, ó, aqui é o id, o nome, o valor, a currency, a data que foi criada, a data que foi modificado e por fim o número 1, que eu não lembro o que é, ah tá, que é exact, tá bom?

**[04:05]** SQLite utiliza 1 e 0 para representar isso. Então assim a gente acabou de conseguir criar o nosso plano como sessão, inclusive eu também vou criar aqui um scriptzinho, e eu vou deixar no repositório também, aqui na pasta scripts, só para ficar mais fácil de visualizar os passos que a gente fez, create, plan, via session, Deixa eu colar aqui. Então basicamente o que a gente fez. A gente ainda vai criar esse create the bend tables. E get session. Só para facilitar aqueles métodos que a gente executou. Mas o que importa aqui para a gente. Os passo a passo. Cria um plano. Cria um modelo. Chamei esse create the bend tables. Que nada mais vai fazer do que chamar aquele SQL model. Meta data e tudo mais. Session que só vai literalmente pegar a seção para a gente. Adicionei o modelo e dei commit. E aqui embaixo deixei como você consegue ver e fazer consultas no seu SQLite.

**[04:52]** E assim que a gente consegue interagir com o nosso banco de dados, utilizando a session do SQL model.

---

← [Criando PlanModel via Session](../m04-sqlmodel/f343-m04-a03-criando-planmodel-via-session.md) · [SQLModelPlanRepository](../m04-sqlmodel/f343-m04-a05-sqlmodelplanrepository.md) →
