---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases vídeo"
aula: 12
titulo: "Validar ids no caso de uso"
duracao: "06:25"
status: transcrita
conteudo_id: 8541
video_id: "86805bf0-54de-424f-b002-7a90e80c7ad8"
temas: []
---

# Validar ids no caso de uso

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases vídeo](f338-m23-use-cases-video.md)

← [Injetar as interfaces dos repositórios no caso de uso de criação de video](../m23-use-cases-video/f338-m23-a11-injetar-as-interfaces-dos-repositorios-no-caso-de.md) · [Primeiro de muitas refactors começando pelo teste unitário](../m23-use-cases-video/f338-m23-a13-primeiro-de-muitas-refactors-comecando-pelo-teste.md) →

## Transcrição

**[00:00]** Então agora o que a gente precisa fazer? Justamente validar, ou seja, quando a gente receber as ID das categorias no nosso digital de entrada, ID de categoria, de general, etc, a gente tem que chamar a nossa camada de infra, que vai consultar para receber a categoria 1, 2 e 3. Não é 1, 2 e 3 que é uma ID, mas vamos simular que seja isso. Mas no meu banco de dados, já tem apenas a categoria 1 e 3. Para algum motivo tem apenas essas duas. Então logo, o que me retorna é duas categorias só. Então eu tenho que comparar o que eu tenho, que eu recebi do usuário, e o que eu tenho no banco. Neste momento, se for diferente, eu tenho que só dar um exception, porque está errado. No nosso caso é exception. Isso também a gente vai fazer, exatamente como a gente fez lá no nosso módulo de general. Tanto aqui a lógica, tanto aqui. A gente pode ver o nosso user case de general. Temos aqui o nosso create. E tem aqui o nosso validateCategoriesId.

**[00:48]** Por hora, sem pensar em reaproveitamento nem nada, eu vou simplesmente copiar este método aqui. Depois a gente vai fazer um refletor, fica tranquilo. Aqui no final, eu criei aqui e jogo para cá. No ctrl-j aqui, no ctrl-b. ValidateCategoriesId. Escreve que pode ser privado, porque eu vou usá-lo apenas no nosso user case aqui, não tem que ter acesso externo. Depois você vai ir nas categorias. Eu vou lá no nosso... CategorReposito, só que ali eu coloquei repositório e categoria, foi o contrário. Vou lá no repositório de categoria. Passo estes IDs que eu tenho, ou seja, a lista de IDs aqui. Aí é que eu vejo se é diferente. Se for diferente, eu simplesmente coloco uma mensagem falando que se for de uma categoria ou de outra, se é diferente.

**[01:36]** Coloco categoria, ou seja, categoria. Se é mais de uma categoria ou diferente, eu coloco categoria. E aqui eu passo quais categorias são diferentes, ou seja, o que eu recebi está diferente do que eu tenho no banco. É só isso. Bem fácil, lógico que aqui eu posto o nosso reception, perfeito? Por enquanto, sem pensar em aproveitamento nem nada, eu vou simplesmente fazer passar. Eu pego a nossa ValidateGeneralsId. Vamos ver categorias, eu coloco Generals. E quando tiver categoria, eu coloco Generals. E aqui eu recebo o ID com os Generals. Perfeito? A lógica é a mesma.

**[02:25]** E, por último, a gente vai ver agora o nosso GuestMembers. Perfeito? Nossos 3 métodos agora que vai validar esses dados estão ok.

**[03:11]** Lembrando que o repositor também já está certinho. E aqui nesse momento que a gente cria a entidade, por enquanto com o método aqui. Antes de inserir elas na nossa entidade em si, porque de jeito que eu simplesmente inseri, independente se são categorias que existem ou não, independente se são Generals que existem ou não. Eu simplesmente inseri elas na nossa entidade. Então nesse momento aqui eu tenho a entidade errada. Porque ela pode ter dados que vieram do usuário sem ser validados. Embora lá na própria categoria a gente poderia também validar isso, mas o interessante é a gente validar aqui. Porque ele é justamente a entrada dos dados do usuário neste momento. Porque a gente não insere esses dados no construtor. Nesse caso a gente inseriu a partir de um método. Então eu preciso validar aqui o nosso UseCase. Beleza? Agora o que é que a gente vai fazer? O que eu vou fazer é eu vou chamar o nosso JIS.

**[03:57]** Ou seja, antes de inserir as categorias eu faço um JIS. Validate. A categoria já é JIS. Aqui a gente passa o ID das categorias. Que vem do nosso JITO de entrada do usuário. E pronto. Se tiver um exception, ele já estoura o exception aqui. Vou deixar escrito aqui. Na linha de baixo. Este aqui também. Agora que eu vou validar o nosso JIS. Validate. Generals ID. Aqui a gente passa nossos Generals. E o mesmo para Cast Member. Perfeito. Então agora já está validando certinho.

**[04:42]** Assim como tem que ser. Deixa eu só confirmar uma coisa aqui importante. É o nosso JITO de entrada aqui. Deixa esses valores como opcionais. Na realidade eles são parâmetros obrigatórios. Então quando vai criar um vídeo. Automaticamente precisa passar as categorias. Os Generals e os Cast Member dele. Tem que ser de um, mas tem que passar. Então vou deixar aqui. Como obrigatório. Pronto. Se eu rodar o teste. Vou rodar o teste só para ver. CTRL-E. Rodar todos os testes de arquivo. Já falhou um aqui. Vamos ver por que. Olha aqui o construtor. Ele espera 6 parâmetros. Mas espera 9. Só que a gente passou apenas 6. Que é justamente o nosso. Veja qual o formwork que a gente fez. Deixa eu ver. CREATE INPUT WITH JITO.

**[05:29]** Ah tá. Porque agora a gente deixou os parâmetros obrigatórios. Então quebrou os nossos testes. Vamos olhar aqui o nosso. CREATE VIDEO USER CASE TEST. Lá onde a gente marcou o nosso JITO de entrada. Cadê? Aqui ó. Agora tem que passar o ID das categorias. Tem que ser de um array vazio. Então tem que passar. O ID dos Generals. E o ID dos Cast Members. Vamos CTRL J agora. Ou seja, rodar de novo o teste. CTRL ALT F. E está passando certinho. Então veja que a gente já está validando. Ou seja, o User Case embora ele está bem... Ele está precisando de uma refatoração bem urgente. Mas ele já está fazendo o que tem que ser feito. Ele está criando a entidade. Entidade validada. Ela auto se valida.

**[06:14]** E também já está criando já com categorias válidas. Com Generals válidos. E com Cast Members válidos. Então já está tudo bem planeado aqui. Depois a gente pensou na parte de refator.

---

← [Injetar as interfaces dos repositórios no caso de uso de criação de video](../m23-use-cases-video/f338-m23-a11-injetar-as-interfaces-dos-repositorios-no-caso-de.md) · [Primeiro de muitas refactors começando pelo teste unitário](../m23-use-cases-video/f338-m23-a13-primeiro-de-muitas-refactors-comecando-pelo-teste.md) →
