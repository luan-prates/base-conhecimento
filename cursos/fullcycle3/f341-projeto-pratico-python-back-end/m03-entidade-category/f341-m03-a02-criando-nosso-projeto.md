---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Entidade Category"
aula: 2
titulo: "Criando nosso projeto"
duracao: "05:38"
status: transcrita
conteudo_id: 12297
video_id: "e3c187f6-5621-475c-bb84-22c3fc31e20e"
temas: []
---

# Criando nosso projeto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Entidade Category](f341-m03-entidade-category.md)

← [Modelando a entidade Category](../m03-entidade-category/f341-m03-a01-modelando-a-entidade-category.md) · [Implementando Category](../m03-entidade-category/f341-m03-a03-implementando-category.md) →

## Transcrição

**[00:00]** E agora, pessoal, a gente vai começar a implementar a nossa entidade de categoria. E uma coisa muito legal de todas essas filosofias de arquitetura, como o Domain Driven Design, o Clean Architecture, é que, como a nossa infraestrutura, ou nossa framework, todas essas coisas são detalhes, a gente consegue posterregar nossas decisões. Ou seja, a gente não precisa decidir agora, no início do projeto, o que a gente vai utilizar. A gente não precisa dizer essa ideia não, vou ter que utilizar uma SQL, um Postgres, ou vou ter que utilizar Jungle Fast API. Porque, mais uma vez, a gente está focado com o cerne da nossa aplicação, quais são as regras e o negócio dela. Então, dado que a gente pode posterregar diversas decisões, tem uma que eu preciso fazer agora, que é qual linguagem de programação eu vou utilizar para começar a implementar aquelas regras que a gente viu.

**[00:45]** E eu acho que é meio óbvio, como esse aqui é um projeto prático de Python, que a gente vai utilizar a linguagem Python. E, mais uma vez, não se assusta se você não conhecer muito Python, é super tranquilo de acompanhar. Eu vou explicar qualquer conceito muito específico que venha de Python, mas é claro que você precisa ter um fundamento de programação já para chegar até aqui. Então, a primeira coisa que a gente vai fazer, na verdade eu já fiz aqui, eu criei uma pastinha, CodeFlix Catálogo Admin, como você pode ver aqui no meu terminal, aqui embaixo. Então, depois de instalar o Python, vou deixar os links certinhos para você instalar o Python na sua máquina, eu só recomendo que você atente para a versão. Eu estou utilizando 3.11.5. Qualquer versão do 3.11 para frente, está tranquilo, acho que já lançou a 3.12, por exemplo, não tem problema, mas eu recomendo que você não utilize uma anterior a essa.

**[01:32]** Então, eu recomendo que você atualize a sua versão, a não ser que você saiba muito bem as diferenças entre uma versão e outra. Porque, às vezes, eu posso acabar utilizando algum comando ou alguma funcionalidade que não vai estar disponível na versão anterior. Se eu lembrar, eu vou tentar avisar, mas, por segurança, instala 3.11. E depois de ter instalado o Python, a primeira coisa que eu vou fazer aqui, na verdade, é criar um ambiente virtual. Se você não conhece Python, um ambiente virtual nada mais é do que uma instalação separada do Python, e geralmente a gente cria uma por projeto. E aí a gente garante que todas as dependências que eu instalar naquele projeto vão ser instaladas localmente, ou seja, dentro só daquele meu projeto, de maneira que eu não vou poluir outros projetos ou outras versões. Por exemplo, finge que eu vou instalar o Django versão 4 aqui, eu poderia estar com o Django versão 4 nesse meu projeto, e em alguma outra coisa, ou outro projeto que eu estiver fazendo, eu estaria com o Django da versão 3, por algum motivo.

**[02:24]** Então, para fazer isso, eu estou aqui no Mac e no Linux é a mesma coisa, e eu vou deixar também, aqui na descrição da aula, como fazer e o link para como fazer pelo Windows, que é um pouquinho diferente, mas vão ser passos muito parecidos. O primeiro é você criar o seu ambiente virtual, então aqui eu faço python3-m venv, que é para criar um ambiente virtual de virtual environment, e aqui o nome do meu ambiente virtual venv também. Quando eu fizer enter aqui, você vai ver que vai demorar uns segundinhos, e ele vai criar, se eu der um ls para ver o que tem, você vai ver que agora tem uma pastinha aqui que é o meu venv. Mas isso não é o suficiente, eu criei um ambiente virtual, mas agora eu preciso dizer para esse meu terminal e para o meu projeto que toda vez que eu executar python, por exemplo, eu não quero executar o meu python global, o python que está instalado na minha máquina principal, eu quero executar o python que está nesse ambiente virtual, ou seja, não é no ambiente real, digamos assim, mas nesse virtual.

**[03:22]** Então, para isso, você vai fazer um source venv-bin-activate, que significa que eu estou ativando esse ambiente, e quando eu der enter, no meu terminal, por exemplo, ele mostra aqui do lado agora que eu estou usando o meu venv, você vai ver que toda vez que eu apertar enter aqui, por exemplo, ele mostra aqui na esquerda esse venv. E se eu der um python agora, você vai ver que eu estou usando o python3, e se eu der um with python, você vai ver que ele vai mostrar justamente qual que é o caminho do interpretador python que eu estou utilizando, e você vai perceber que é o python que está justamente aqui no meu projeto, codeflix-catálogo-admin-venv-bin-python. Então, com isso, eu estou ativando o ambiente virtual, é importante sempre lembrar de fazer isso quando você estiver programando, e agora eu vou abrir o meu vscode, eu tenho esse comando code. e ele vai abrir o vscode, e eu espero que ele já ative o python correto.

**[04:11]** Vamos ver. Esperar aqui ele carregar, tá bom. Deixa eu criar um arquivo python aqui qualquer. Qualquer não, né. Vamos criar já o nosso category.py, beleza. E aí você vai ver que aqui ele está mostrando, olha, aqui no canto direito inferior, python3.11.5 venv, significa que ele já está utilizando o ambiente virtual que eu instalei. Caso você queira verificar isso, você pode abrir a paleta de comandos, e eu acho que é virtual, python interpreter talvez, python interpreter, aqui ó, select interpreter, e aí é pra aparecer pra você já essa opção do venv, tá bom. E aí você configura o seu vscode agora, pra todo comando que eu executar no meu vscode, ele saber que eu estou utilizando o meu python do ambiente virtual. E isso é o suficiente pra gente começar a finalmente executar comandos python.

**[04:58]** Só pra gente garantir que está realmente funcionando, vamos criar aqui um print holamundo, tá bom. Vou salvar, e vamos executar aqui. Vamos ver o que acontece. Holamundo, perfeito. Você vai ver mais uma vez o vscode dizendo qual interpretador python ele está utilizando, o python aqui, e qual arquivo ele executou foi o nosso category. Perfeito, então agora a gente pode finalmente começar a implementar a nossa categoria, agora que a gente configurou o nosso ambiente virtual, e qualquer dúvida, por favor, pode postá-la na nossa comunidade, e a gente ajuda vocês, mas por favor também olhem aqui os links para você criar o seu ambiente virtual, e ativar o seu ambiente virtual no python, seja no Mac, no Windows ou no Linux, beleza? Te vejo na próxima aula.

---

← [Modelando a entidade Category](../m03-entidade-category/f341-m03-a01-modelando-a-entidade-category.md) · [Implementando Category](../m03-entidade-category/f341-m03-a03-implementando-category.md) →
