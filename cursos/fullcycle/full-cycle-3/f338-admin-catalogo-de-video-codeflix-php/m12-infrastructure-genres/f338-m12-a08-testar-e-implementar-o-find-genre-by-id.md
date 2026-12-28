---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infrastructure genres"
aula: 8
titulo: "Testar e implementar o find genre by id"
duracao: "07:52"
status: transcrita
conteudo_id: 8027
video_id: "24c20e98-d0e2-43d5-96fb-c55d2cd8a48d"
temas: []
---

# Testar e implementar o find genre by id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infrastructure genres](f338-m12-infrastructure-genres.md)

← [Testando a persistência do gênero e categorias](../m12-infrastructure-genres/f338-m12-a07-testando-a-persistencia-do-genero-e-categorias.md) · [Testar e implementar o find all genres](../m12-infrastructure-genres/f338-m12-a09-testar-e-implementar-o-find-all-genres.md) →

## Transcrição

**[00:00]** Então agora nós vamos criar o nosso teste para encontrar primeiramente um registro, ou seja, encontrar um GEN ou um Product ID, mas a gente pode começar primeiramente testando o FAIL, ou seja, quando eu tento encontrar um registro que não existe, a gente tem que fazer aquele teste da exception. Então vamos aqui no nosso teste, no nome de testes, dentro de unit, não unit, desculpa, dentro de feature, happy, repositor, temos aqui o nosso GEN e o currentRepositor, beleza. Vamos criar aqui então um teste, primeiramente para não encontrar um registro, a gente vai passar um registro fake, ou seja, um ID fake do GEN, então logo o nosso repositor tem que estar na exception, vamos usar o teste mapFound primeiro, vamos criar aqui o nosso fakeValue, vamos passar então para o nosso repositor, justamente o valor fake, então diz repositor, temos o nosso find, o que a gente está pegando aqui, find, find, find, diz repositor, certo.

**[01:26]** Esse código me ajudou a completar ali, mas não tem problema, é find by id, e a gente passa um valor fake, ou seja, um GEN que não existe no banco, nesse teste que a gente não tem nenhum GEN. Então logo, isso do que é prestar uma exception para a gente? Então para prestar uma exception, o que a gente pode fazer? A gente faz um list, aqui em cima, assert, exception, na realidade é expect exception, expect, exception, está esperando uma exception. O que é uma coisa de exception? Justamente que ela está usando o nosso domínio, ela anota found, exception, bastante atenção para pegar a exception correta.

**[02:18]** Nosso teste está criado, agora vamos fazer a implementação para justamente estourar a exception, para quando a gente passa um ID que não existe. Vamos abrir aqui o nosso repositor, que é o nosso GENValueQuantRepositor, e aqui no nosso método findById, onde essa é a ID pelo GENValueQuantRepositor, a gente vai fazer se, não encontrar, se esse valor for igual a NULL, não estoura a lembrança que a gente poderia estourar a própria exception do Quant, mas como a gente está pegando essa exception e jogando para cima, para a nossa camada de domínio, então a gente simplesmente faz um find, retorna NULL, aí eu estou a exception customizada. Pega o nosso módulo, faz o find, e não encontrar esse cara pelo ID, retorna NULL, logo vai entrar nesse nosso if, entra no nosso if, que é o que a gente pode fazer, e estoura a nossa exception.

**[03:16]** Então eu faço um true, true, NULL, not found exception. Bastante atenção para estourar a exception do domínio, que é do nosso domínio aqui. Então por exemplo, eu passo o ID do GENValueQuant, GENValueQuant, mas eu passo aí, not found. Então já está implementado aqui para passar pelo teste, a gente podia ter rodado o teste aqui antes, para verificar que realmente vai estourar a nossa exception. Vamos rodar aqui, rodando, e passou, beleza.

**[04:06]** Então veja que estoura a nossa exception quando não encontra. Então vamos criar um novo teste, onde a gente vai efetivamente agora pegar uma categoria pelo ID. Not found by ID, nesse teste aqui. Agora a gente vai testar o nosso find by ID, onde eu vou agora passar um ID válido, ou seja, eu vou criar um GENValue realmente válido. Então para isso a gente pega o nosso GENValue, vector, vamos fazer model que a gente nomeou aqui, vector, create, vamos criar aqui um novo GENValue. Então agora a gente tem um GENValue ID, onde eu passo esse GENValue ID para cá, tem que encontrar.

**[04:57]** E aqui vamos dar um dunk nesse response. E já para fazer também passar, não passar, mas falhar pelo teste, para fazer o pvdception aqui, a gente pode já pegar um, posso deixar o dunk só para a gente ver que tem esse retorno. Aqui eu posso, na verdade eu estou fazendo o teste para verificar se está retornando o próprio genv, ou própria entidade, mas nem precisa, porque na própria assinatura do método, se a gente abrir aqui o nosso zíper, meu versículo não está completando aqui, mas enfim, a própria assinatura do método já tem aqui definido. Então se eu tento retornar algo diferente que isso, não tem como. Então nesse ponto está ok, não precisa verificar o tipo. Eu posso verificar se tem no database mesmo, se retorna um valor válido, coisas desse tipo, mas verificar o tipo mesmo é meio que irrelevante.

**[05:52]** Então beleza, o que é que a gente pode fazer? Eu preciso acertar equals para verificar o valor, verificar se realmente retornou o genv correto. Então o que é que eu ia esperar? Eu vou esperar que retornou esse genv aqui, vou jogar por exemplo o id, seja igual o que está persistido no banco. Então a gente pega o nosso response, que é a nossa entidade, que é o meu response, e pega o id. Tem mais gente para verificar? Para verificar o name. Eu vou verificar que o name que está persistido no banco é igual o name que ele retornou para verificar se realmente retornou o nome correto. Apenas isso. Então o código aqui tem que falhar. Falhou. Perfeito, tem que falhar mesmo. E agora o que a gente faz é a implementação. Então na implementação aqui, eu já tenho meu genv, que é o genv que está persistido no banco.

**[06:41]** Posso chamar ele de genv.db para seguir o mesmo padrão que a gente fez lá em cima. A gente pega o nosso comando aqui, o genv, onde eu pego o objeto que está persistido no banco e ele converte esse objeto para o tipo da entidade. Eu já posso dar um return aqui. Nesse genv, já que ele é bem específico, simplesmente para pegar um objeto do model e converter esse cara aqui para o tipo da entidade, aqui eu posso até falar que eu estou recebendo um model. Deixar bem específico, ou seja, deixar bem amarrado essa imagem aqui, para não ser um objeto genérico. Lembrando também que existem alguns packages para fazer isso aqui para a gente, mas eu não vejo problema nenhum de a gente fazer manual como fizemos aqui. Está tranquilo também. Nosso código está bem junto, está ok.

**[07:29]** Código implementado. E agora é testar. Volto aqui, boto de novo. E está passando certinho pelo nosso teste aqui. Beleza. E agora eu posso simplesmente mover o nosso dart. Modo de novo para conferir. Perfeito. Então passou pelo teste certinho.

---

← [Testando a persistência do gênero e categorias](../m12-infrastructure-genres/f338-m12-a07-testando-a-persistencia-do-genero-e-categorias.md) · [Testar e implementar o find all genres](../m12-infrastructure-genres/f338-m12-a09-testar-e-implementar-o-find-all-genres.md) →
