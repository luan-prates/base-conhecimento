---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Implementando nossa API"
aula: 9
titulo: "Django Admin"
duracao: "07:08"
status: transcrita
conteudo_id: 12360
video_id: "00fa8761-e4aa-46a0-8324-a6202ec63fea"
temas: []
---

# Django Admin

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Implementando nossa API](f341-m06-implementando-nossa-api.md)

← [Criando o modelo Category](../m06-implementando-nossa-api/f341-m06-a08-criando-o-modelo-category.md) · [Criando o Django Repository](../m06-implementando-nossa-api/f341-m06-a10-criando-o-django-repository.md) →

## Transcrição

**[00:00]** Então na última aula a gente terminou verificando que a gente tinha conseguido sim criar o nosso banco de dados, ou melhor, criar a nossa tabela na verdade e que ela não tem nada. Então a gente tem algumas maneiras de adicionar modelos nessa tabela pra gente realmente ver se está funcionando direitinho e tudo mais. Uma dessas maneiras é utilizando o Django Admin, que é uma ferramenta muito útil que já vem com o Django. Então você vai perceber que dentro de Source, Django Projects, Category App, tem aqui um admin.py que aqui é onde a gente registra os nossos modelos que a gente criou do Django na nossa sessão de administração. Então eu vou vir aqui e eu preciso criar uma classe que representa o meu modelo na sessão de administração do Django. E se você nunca mexeu no Django, isso não vai estar muito claro até a gente realmente ver a interface.

**[00:45]** Então por enquanto, confie em mim, a gente vai ter que criar uma classe aqui, Category Admin, tá bom? O nome não importa, mas é sempre padrão seguir esse modelo de o modelo do Django e depois colocar Admin do lado. E ela vai importar de admin.modeladmin, ao invés de ser do Django Model, beleza? E eu não vou fazer nada aqui específico nela ainda, você pode configurar ela de várias maneiras. A documentação do Django tem grandes partes de documentação só pra você saber como modificar a sessão de administração. A gente não tá muito preocupado com isso, a gente quer só o comportamento padrão. E a gente vai por fim registrá-la com admin.site.register. Eu falo qual que é o meu modelo e falo qual que é o admin que eu vou utilizar para gerenciar esse modelo. E é claro que eu tenho que importar essa classe aqui e vamos ver, AdFromSourceDjangoProject, perfeito.

**[01:34]** Só cuidado pra não importar do nosso core, tá bom? Olha só que interessante, ele até já propôs aqui do Django Projects. Provavelmente é porque tá mais perto aqui por proximidade, né? O outro tá em outra pasta aqui no core. E o que importa é que agora a gente tem o nosso admin criado, que eu dei um pass porque eu não quero modificar nada específico. E aqui no fim das contas eu tô dando um register desse admin aqui no meu modelo categória. Então agora eu posso executar o meu projeto Django, vamos verificar se ele tá já rodando. Ah, perfeito, teve um problema aqui. Eu acho que eu tinha feito algum importe errado. Deixa eu ver aqui em modus.py talvez. Vamos ver aqui que eu importei errado. Opa, não era isso que eu queria. Deixa eu baixar aqui.

**[02:19]** O que que eu fiz errado? Categoria não define. Ele tá falando como se eu não tivesse encontrado essa minha categoria. Porque ela não tem um app label. Engraçado, eu achei que eu não precisasse declarar o app label. Deixa eu dar uma olhadinha aqui. Porque eu tenho que importar do Django Projects só, talvez? Eu acho que não é isso, mas... Talvez seja isso mesmo, curioso. Ah, interessante, então tá bom. Então aqui eu preciso importar realmente do nosso Django Projects e não do SRC. Eu achava que talvez funcionasse das duas maneiras. Confesso que não sei exatamente porque que o Django tá achando que eu teria que ter um source Django Projects.

**[03:09]** Provavelmente porque eu tô usando todas as referências a partir do meu Django Projects. Então de agora em diante eu vou só importar a partir daqui. Tá bom? Eu acho que foi isso que eu fiz. Deixa eu ver no meu Vue. Na Vue eu não importei ainda. Meu teste, nada importei do Django Projects, enfim. Vou seguir aqui, é importando então de Django Projects, tá bom? Ao invés de source.djangoprojects. Eu acho que o Django tem alguma coisa na hora que ele tenta encontrar o modelo que ele quer encontrar pelo caminho certinho. Realmente não sei porque ele tá implicando comigo assim. E são esses derrinhos chatos que acontecem às vezes utilizando o Django quando foge um pouco do padrão de configuração. Tem que ver muito bem direitinho como as configurações ocorrem. Mas enfim, como eu consegui importar agora de Django Projects, eu vou verificar que o meu servidor tá rodando. Deixa eu rodar ele aqui de novo.

**[03:55]** From Server. Vou abrir aqui, tá bom? E vamos lá. Eu vou ir na seção de barra admin, tá bom? Você vai ver que eu vou colocar barra admin aqui no final. E ele vai abrir esse site pra mim. E aqui eu criei um usuário admin, barra admin. E você provavelmente, opa não criei. Interessante. Então tá bom, eu vou criar agora. Eu achei que já tivesse criado. Melhor ainda porque eu mostro pra vocês aqui em real time. Vamos criar um novo terminal, tá bom? E a gente vai usar o método manage.py createSuperUser, beleza? Que é pra criar um usuário root, um usuário que tem todo acesso. Então eu vou botar o nome aqui de admin. Vou colocar o e-mail de admin arroba codeflix.com. E o password vai ser admin também.

**[04:40]** Mais uma vez. E sim, eu quero um password não seguro porque aqui é só uma aplicação de teste. Beleza, criei meu usuário. Agora, teoricamente, eu consigo fazer o login aqui na minha seção de admin. Beleza, ok. Não quero salvar, não quero nada disso. E você vai ver que o Django tem algumas coisas já aqui, olha, grupos usuários, por exemplo. Vamos clicar pra ver o que acontece. Olha só, ele já tem o nosso usuário admin aqui, codeflix, tá vendo? Então eu basicamente tenho agora uma seção de administração dos meus modelos. Se você já utilizou php, é parecido com aquele phpMyAdmin, phpAdmin, não lembro direito. Enfim, não quero mexer em usuário agora, eu poderia, se eu quisesse, mudar o nome dele aqui ou coisa do tipo. Mas você vai ver que agora tem aqui categoria, app, e eu tenho categorias com Y, tá bom? Tem como mudar isso, mas eu não vou me preocupar com isso agora.

**[05:28]** E eu vou clicar em add, ou em add category. E você vai ver que ele já abriu pra mim, olha que bacana, ele já abriu aqui um formulário pra eu criar uma categoria. Ele já colocou o UUID aqui pra mim por padrão, ele deixou o nome pra eu colocar, vou colocar por exemplo filme, e vou colocar aqui categoria para filmes, beleza? E ele já deixou o isActive como true também por padrão, porque foi aquilo que eu disse lá no meu modelo. Então olha como isso já facilita a nossa vida pra gente criar modelos aqui, pra fazer nossos testes realmente navegando pela nossa aplicação. Então eu vou clicar aqui em save, você vai ver que ele criou a categoria de filme, eu posso vir aqui, editar, eu posso deletar, eu posso salvar e continuar editando talvez, ou criar outra. Eu vou clicar aqui em add pra criar outra categoria, e você vai ver que mais uma vez ele já acertou aqui um outro ID pra mim, tá bom, outro UUID, e eu vou colocar aqui agora por exemplo documentário, tá bom, documentário, colocar com acento, categoria para documentários, beleza?

**[06:28]** Eu vou salvar, e perfeito, criei minha categoria documentário agora também. Olha como isso facilita a nossa vida, agora a gente consegue já interagir com os nossos modelos de alguma forma, e inclusive se a gente voltar pro nosso terminal aqui, pro nosso banco de dados, eu acho que eu tava nesse aqui, perfeito, eu vou dar um select all from categoria de novo, e olha que bacana, ele tá mostrando aqui o UUID, o nome, a descrição e um pra dizer se é ativo ou não ativo, beleza? Então o Django Admin é isso, uma ferramenta muito útil pra quando você quer interagir meio que quase diretamente com o seu banco de dados, mas sem ter que ficar se preocupando em fazer consultas ou coisa do tipo, beleza?

---

← [Criando o modelo Category](../m06-implementando-nossa-api/f341-m06-a08-criando-o-modelo-category.md) · [Criando o Django Repository](../m06-implementando-nossa-api/f341-m06-a10-criando-o-django-repository.md) →
