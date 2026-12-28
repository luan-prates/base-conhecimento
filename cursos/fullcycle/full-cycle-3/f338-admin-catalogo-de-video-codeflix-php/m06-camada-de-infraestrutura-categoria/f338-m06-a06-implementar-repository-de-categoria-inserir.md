---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de infraestrutura categoria"
aula: 6
titulo: "Implementar repository de categoria inserir"
duracao: "13:16"
status: transcrita
conteudo_id: 7732
video_id: "4b9e45af-d2fa-4f3b-a822-3e471ab7b572"
temas: []
---

# Implementar repository de categoria inserir

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de infraestrutura categoria](f338-m06-camada-de-infraestrutura-categoria.md)

← [Criar teste de inserção da categoria no banco](../m06-camada-de-infraestrutura-categoria/f338-m06-a05-criar-teste-de-insercao-da-categoria-no-banco.md) · [Criar teste repository findbyid](../m06-camada-de-infraestrutura-categoria/f338-m06-a07-criar-teste-repository-findbyid.md) →

## Transcrição

**[00:00]** A gente já tem o nosso teste aqui, o nosso teste da Eloquent que pegou a repositor e agora o que a gente vai fazer? Implementar essa class, ou seja, realmente fazer a implementação para validar se o nosso insert está funcionando certinho. Inclusive aqui a gente já definiu qual é o namespace, ou seja, onde deve ficar este cara. Vamos seguir exatamente como o nosso teste está mandando. Então aqui o nosso repositor vai ficar dentro de app, repositors, eloquent e aqui dentro eu vou criar este cara aqui, categoria eloquent repositor. Com CTRL B, aqui eu coloco o namespace e tudo mais. Está copiado aqui, já que eu já defini o nosso teste X.

**[00:57]** O nome da classe é categoria eloquent repositor, o mesmo nome do arquivo, importante isso. E a gente também definiu já no nosso teste que ele precisa implementar essa interface. Implemento essa interface, importo ela aqui para mim certinho. Vou diminuir um pouco o zoom. Importo ela aqui para mim certinho. E ela também está aqui, porque como a gente está implementando a interface, eu preciso implementar todos estes métodos. Este daqui, eu não vou utilizar ele, porque eu vou deixá-lo como privado, já que não é um comportamento do nosso agregado, então não faz sentido ele aqui. Vou remover.

**[01:44]** Mas sempre que você mudar algo do teu domínio, muito cuidado, porque quando você mudar algo lá de cima, ele quebra muita coisa para baixo. No caso aqui é simplesmente a interface que define o comportamento repositor do agregado. Então, não se preocupe de ficar tranquilo. Mas, tenha em mente isso. Daqui a pouco implemento estes métodos. Veja que a gente reta aqui também o módulo. Qual módulo que este repositor está trabalhando. Aqui já está aqui o construtor. Até agora. Importo aqui o nosso módulo. Lembrando que aqui é o módulo.

**[02:29]** O módulo do RM, do eloquente. E agora a gente implementa os demais métodos aqui. Tomar controle em todos os pontos. E beleza. Está dando a época de nota, retornamos o dado 700. Tomar controle aqui. Ok.

**[03:18]** E aqui no insert, este insert, o que a gente está fazendo? Recebe aqui a categoria, ok. Retorna uma instância de categoria. É como em vários arquivos, retorna sempre uma instância de categoria. Errado. Retornou sempre uma categoria aqui no final. Um controlador sem querer. Enfim, corrigi. Agora está certo. E o que é que eu vou fazer? Como a maioria retorna aqui uma instância de categoria, eu vou criar como método privado, ou protegido.

**[04:05]** É privado, já que vai ser útil apenas aqui dentro. Mas eu, até agora. Aí nele sim, eu recebo um objeto, que é um objeto que o próprio módulo eloquente me retorna. E retorno uma categoria. Primeiro que essa categoria aqui, vamos marcar que está de módulo. Já que aqui está falando de categoria, para não me confundir. Então, eu injeto no construtor o módulo. E eu tenho que repartir essa categoria, que é a entidade. Muito cuidado com esses pontos aqui. Então, importei a nossa entidade. E até renomece para entidade, enfim.

**[04:55]** Beleza. Então, eu vou inserir no banco. Não tem a categoria, então eu tenho que inserir no banco. Para inserir no banco aqui, a gente já tem a instância do módulo. Bem fácil. Faço um create. E aqui no create, eu faço todos os dados. Um por um. Por exemplo, para o id, eu pego os dados que vêm da minha entidade. Então, eu pego o id. Ele já faz o cache automático lá no próprio módulo, mas ele também dá um método que me devolve um tipo string. Temos o name. Também pego daqui. Temos a description.

**[05:51]** Temos também o executive. Na minha tabela do banco está o executive desta forma aqui. E lá na minha entidade, até agora, eu vou chamar de entidade, para ficar mais tranquilo. A gente sabe o que eu estou recebendo na entidade. E aqui eu pego o nosso executive. Temos o creator também. Aqui eu pego o nosso creator até agora. Perfeito. Então, estou recebendo os dados aqui no banco. No final, eu tenho o retorno dos próprios dados persistidos no banco. O próprio aloquente me retorna.

**[06:37]** Eu não posso retornar isso, porque eu tenho que retornar um tipo específico, porque quando a gente está na camada de input, eu não posso devolver para lá, esse tipo aqui, que é o tipo do próprio módulo. Ou seja, o tipo do próprio aloquente. É justamente uma instância do teu módulo com todos os dados. Então, eu não posso devolver isso. Então, a ideia é justamente a gente utilizar agora aquele do Category, onde eu passo que esse objeto, não importa o tipo que ele é, o importante é que seja um objeto. E ele, por sua vez, ele já vai devolver um tipo da nossa entidade. E ele faz isso. Por exemplo, vou brincar retornando o nil, mas não se preocupe.

**[07:27]** No name lá, eu passo o objeto name. E apenas isso, depois a gente retorna os demais dados, só para retornar os dados certinhos. Perfeito? Nos demais aqui, só para parar de dar erro, eu vou retornar assim, só para não dar erro mais. Esse aqui retorna tudo. Então, a gente conseguiu fazer o nosso teste. Esse aqui eu retorno dessa forma, por enquanto. Passando aqui um name fake. O paginate. Eu preciso retornar um tipo paginate interface. Depois que eu vejo isso. O arrear está fácil.

**[08:15]** O find. Fazemos o mesmo que fizemos no update. E só o paginate.py que a gente tem que retornar algo que implementa bastante fácil. Esse cara aqui, o que eu vou fazer? Eu vou criar aqui um presenter, depois eu explico sobre isso. Quando a gente repositor as mesmas. Aqui um novo diretório chamado presenters. E nele, eu vou criar aqui um paginator. Presenter.

**[09:07]** Ele vai ser simplesmente um interface. Vou implementar aquele interface para a gente conseguir retornar ele. Vou chamar de paginator. Paginator presenter. Ele vai implementar. Essa interface aqui. Só para retornar ela. Agora ele vai dar erro porque eu tenho que importar ele e implementar para os métodos que vem lá.

**[09:53]** Sobre isso, eu vou criar um novo presenter. Que vem lá. Sobre isso, vamos controlar aqui. Eu só vou fazer os retornos para não dar erro. Perfeito. Nosso presenter está ok. Depois eu explico sobre ele.

**[10:39]** Não se preocupe, é só para realmente passar aqui. Para não dar erro nessa class mais. E agora aqui basta simplesmente dar um return new paginator presenter. E como ele já implementa a interface, está tudo certo. Perfeito. Veja aqui que não tem nenhum erro. Está perfeitinho. E vamos efetivamente testar este cara, que é o grande foco. Todo esse trabalho foi para testar justamente o nosso insert. Hora da verdade. CTRL J Não preciso do CTRL J, posso utilizar os atalhos. Não se esqueça. CTRL ALT R Tem um erro aqui. É importante a gente ver esses erros. O nosso insert. Estamos dando um erro de not found.

**[11:27]** Vamos testar este cara aqui. Vamos ver aqui. App Repositor Eloquent Vamos colocar o nome da própria classe. Vamos ver o nosso teste. Vem aqui no método. CTRL ALT R Um novo erro. Eu até prefiro este aqui. Test Stop On Fail Passou. Inclusive o nosso insert.

**[12:13]** Deixa eu ver por que este erro não passou. Não acontece. Ainda está dando not found. Mas o teste está passando. Aqui veja que ainda está passando o nome errado da classe. Não está certo. App eloquent Categoria eloquent Not found Vamos colocar este cache aqui. Pode sair. Ok. É importante a gente ver o que passou. Primeiro ainda.

**[12:59]** Agora só porque este atalho ainda está pegando. Eu estou rodando errado. Estou lá no nosso repositor. Tem que estar aqui. E... Passou. Um teste, três acertações e tudo passou. De primeira. É isso aí e bora para a próxima aula.

---

← [Criar teste de inserção da categoria no banco](../m06-camada-de-infraestrutura-categoria/f338-m06-a05-criar-teste-de-insercao-da-categoria-no-banco.md) · [Criar teste repository findbyid](../m06-camada-de-infraestrutura-categoria/f338-m06-a07-criar-teste-repository-findbyid.md) →
