---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 21
titulo: "Criar implementação do usecase de deletar categoria"
duracao: "07:53"
status: transcrita
conteudo_id: 7534
video_id: "c0fd5fb6-6085-45a6-b2f5-b844fe785682"
temas: []
---

# Criar implementação do usecase de deletar categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [Criar teste de unidade do usecase de deletar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a20-criar-teste-de-unidade-do-usecase-de-deletar.md) · [Melhorar os testes de unidade do usecase de deletar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a22-melhorar-os-testes-de-unidade-do-usecase-de.md) →

## Transcrição

**[00:00]** Bom, agora pra encerrar, a gente vai criar o nosso UseCase, que vai realmente deletar a categoria, que vai determinar o comportamento da entidade e tudo mais, e vamos ver se vai passar pelos testes. Vamos em CIDENTCORE, SOURCECORE, USECASE, CATEGORY, vamos criar aqui um novo UseCase, que é o nosso init, que vai pegar UseCase.pqp, vou copiar de algum outro aqui, e no EXECUTE que é o que muda, a gente trabalha nele, essa é a parte que eu vou deixar. Vamos assinomear os itens aqui, existe a categoria UseCase, já importou o repositor, no EXECUTE a gente vai receber o CATEGORY INPUT EXECUTED, já existe, importou, perfeito, e vamos abrir o nosso teste pra ver o que a gente vai retornar, o nosso desenvolvimento tem que ser orientado ao teste, ELITE CATEGORY USECASE INPUT TESTE, então ele tem que retornar um CATEGORY DELETE OUTPUT DITIO, vamos clicar, o nosso DITIO a gente está deixando aqui o mesmo nível de UseCase, DITIO, dentro de CATEGORY, vamos criar um novo diretório chamado DELETE CATEGORY e eu jogo o nosso DITIO de DELETE aqui, perfeito, vou copiar de algum outro só pra ter a assinatura,

**[01:57]** e nele a gente vai simplesmente no PROPRIEDADE, veja o que ele está falando aqui, no TESTE, então PROPRIEDADE DITIO BOOLEAN, que é tanto VALUE FALSE pra indicar que deletou ou não, DELETE tudo isso daqui, declarar o nosso PROPRIEDADE BOOLEAN, chamada SUCCESS, só isso e nada mais, o nome dele aqui é CATEGORY DELETE OUTPUT DITIO, perfeito, vamos importar ele, outro espaço, importou, legal, então tem a categoria que eu tenho que deletar, busca lá no nosso ZIPPER, outra prática também, como eu disse lá no UPDATE, muita gente já faz isso aqui ó, já faz o DELETE direto, assim e passa o ID se vai deletar, não tem problema algum, porque aqui no caso eu não preciso da categoria, fica até mais rápido, não fica mais simples, faz mais sentido esse caso aqui, porque você mandou deletar, deletou, tudo certo, eu não preciso da categoria que foi deletada, não faz sentido, ele já me retornou TRUE ou FALSE, vou chamar aqui de RESPONSE, DELETE, deixa eu mudar aqui o nosso TASH, eu não preciso desse FIND, só o DELETE, não preciso disso aqui, fica mais simples,

**[03:42]** menos DELETE, retorna TRUE, nada disso, perfeito, porque se eu passo um ID que não existe, nossa camada de rígido restaura a exceção, fica ok, fica até mais fácil, se você fizer um teste depois, você pode duplicar e passar o FALSE, para verificar qual foi o comportamento, mas enfim, você quer dar um TRUE ou FALSE, aqui nós já fazemos um NEW, e ele espera no parâmetro SUCCESS, nosso DELETE, então retorna, e já era, USE CASE está pronto, TASH pronto, e realmente testar e ver se não ficou nenhuma falha, falha lá no nosso teste na linha 30, que eu realmente não importei, sempre esqueço, vou pôr um outro teste na linha 23 do nosso teste aqui, está falando que o ID não foi acessado, vou espaço qual

**[05:23]** ID do item que eu vou deletar, vou dar um CTRL Z aqui, e o ID que eu quero aqui, vou acessar esse ID aqui, importo de novo, importo de novo, e o nosso ID de original aqui faltou, vou passar qual ID, agora o DELETE OUTPUT eu não estou encontrando, e não estou encontrando este cara, se o NAMESPACE está certo, CORR, USE CASE, DETROL, LIST CATEGORIES, está errado, o problema é aqui, não é LIST CATEGORIES, aqui é DELETE CATEGORIES, não está ok, o NAMESPACE está certo, aqui agora eu tenho que deletar aqui onde eu importei, que está errado, vou importar de novo, e lá na implementação também tem que importar de novo, perfeito, vamos ver aqui onde eu tinha importado, está errado, e agora eu importo do NAMESPACE correto, vou colocar um nome aqui mais coerente, vamos ver se é DELETE CATEGORIES, é DELETE CATEGORIES,

**[07:11]** e depois eu vejo por que eu não estou encontrando, mas é bom que este teste vai ajudar a gente pegar a coisa que a gente batido, vou deixar DELETE CATEGORIES, realmente é DELETE CATEGORIES, o diretório está certo, o NAMESPACE ainda está zoado, perfeito, agora tem que novamente refazer, refazer os importes, agora sim, no nosso teste, vamos ver o que tinha, e import de novo, CTRL J, bota o teste, e voilá, passou.

---

← [Criar teste de unidade do usecase de deletar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a20-criar-teste-de-unidade-do-usecase-de-deletar.md) · [Melhorar os testes de unidade do usecase de deletar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a22-melhorar-os-testes-de-unidade-do-usecase-de.md) →
