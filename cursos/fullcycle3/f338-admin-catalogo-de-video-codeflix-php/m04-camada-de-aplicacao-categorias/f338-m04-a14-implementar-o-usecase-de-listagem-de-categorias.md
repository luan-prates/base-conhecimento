---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 14
titulo: "Implementar o usecase de listagem de categorias"
duracao: "14:47"
status: transcrita
conteudo_id: 7527
video_id: "e388a0ed-26d1-40b1-b2f5-b1db839e5cd4"
temas: []
---

# Implementar o usecase de listagem de categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [Criar o teste de listagem de categorias](../m04-camada-de-aplicacao-categorias/f338-m04-a13-criar-o-teste-de-listagem-de-categorias.md) · [Melhorando os testes de paginação do usecase](../m04-camada-de-aplicacao-categorias/f338-m04-a15-melhorando-os-testes-de-paginacao-do-usecase.md) →

## Transcrição

**[00:00]** então bora agora na prática criar o nosso use case de listagem de categorias ele é bem simples, relativamente simples vamos lá, danisource, core, user, use case temos aqui o nosso categor posso duplicar desse aqui, mas eu vou criar do zero image list, categores, use case vou colocar aqui no namespace para adiantar vai ser esse daqui lista, categorias, use case certo?

**[00:53]** bem simples vou abrir meu teste e a gente vai fazer agora passar pelo teste aqui temos uma implementação bem simples para seguir os princípios do TDD fazer a implementação simplesmente para passar pelos testes mas é o que a gente vai fazer para passar fazer a implementação real primeira coisa então, veja que aqui tem um construtor, no construtor recebe um repositório então vamos fazer isso não recebe um repositório, recebe uma interface que será implementada pelo repositor qual que é a interface? é essa daqui vou pegar o repositor interface veja que ele tem que ter um método execute que vai receber um DTO de entrada vamos colocar o nosso método de entrada então ele tem um DTO de entrada que eu chamo esse DTO de entrada de listCategoriesInputDto esse cara não existe vamos criar ele então o nosso DTO está dentro de useCase DTO, Category como eu disse, você pode jogar todos os seus DTOs aqui

**[02:33]** ou pode também criar um subdiretório dentro de Categories só para organizar eles, porque aí você teria os seus DTOs separados por ações listCategories vou colocar uma mais correta aqui listCategories deixa que eu pegue de um outro só para adiantar para dentro de listCategories e o que ele vai ter de entrada? quando eu for listar uma categoria eu posso ter um ID o que eu vou utilizar na listagem de categoria?

**[03:18]** são os filtros que eu posso receber um próprio filtro que vai ser um parão profissional posso não receber ele é justamente esse cara aqui como a gente trabalha agora no paginate esses valores vão ter que ter no DTO vão ter que ter esses caras vou copiar o nome correto listCategories a gente tem que ter o filtro que é opcional a ordem, para ver se eu perdi o fulldesk a página que é tudo restringed a page inteira a página 1 o total de itens por página total page vai ser 15 certo só isso e se eu tivesse implementado a coluna eu poderia receber ela aqui também por exemplo, o info foi ao paginate passa esses valores quero ordenar por desk ask, random a página que eu quero página 1

**[04:58]** total page o total de itens por página se eu quiser, por exemplo, 30 itens por página já está implementado aqui agora eu posso importar vai de input legal eu vou importar assim vou ter esse cara que retorna um de saída, ou seja, tem que retornar esse listCategories output DTO ainda não tenho vou criar esse cara com ctrl-ctrl-s vou salvar no mesmo diretório que tem de listCategories com o nome de output depois eu trabalho nos valores dele aqui eu defino exatamente o que eu vou retornar legal, deixa eu importar isso porque o nome do arquivo lá está errado o nome aqui da classe como eu copiei, eu não atualizei imposto aqui certinho perfeito eu já recebo o DTO de entrada porque eu já estou garantindo que ele retorna um DTO de saída perfeito e ele vai chamar o meu paginate do repositor como que a gente faz isso?

**[06:39]** temos aqui o repositório injetado, eu passo listCategories, vai receber repositor, paginate e no paginate, eu posso até passar onde eu vou para lá e tudo mais mas aqui eu vou passar os dados que eu preciso passar para o paginate veja que eu já tenho os dados aqui esses parâmetros certinhos para a gente não confundir mas eu vou passar por nome, fica melhor aqui no paginate, eu vou passar para o filter o parâmetro filter o input filter vou passar para o parâmetro folder o input folder vou passar para lá, para o próximo no paginate, o que a gente tem?

**[07:30]** temos input, order, page e total page então eu vou passar para o page, o nosso input e por último o total page perfeito esse aqui já me devolveu os dados exatamente como a interface manda e agora retorno 1000 que por enquanto ainda não tem nada no construtor dele não recebeu um parâmetro mas já está implementado e agora é a hora da verdade, vamos ver se o nosso teste está passando vou abrir o meu terminal de teste vou usar novamente o Vendor Bin, pego a PUnit opa, falhou CodeRetrieve vamos lá no nosso teste CodeRetrieve Ctrl J de novo Ctrl L e R de novo, ainda tem um erro ainda olha agora o nosso ListCategories Inputs e Outputs não tem construtor no momento eu queria um mock desse cara, veja está faltando importar está faltando importar aqui não importei isso aqui eu estou sim, passando os dados para o construtor dele

**[09:21]** no caso o Filter ela tem mesmo o construtor Filter e Order Ctrl J ainda tem um erro, a gente ainda está chegando lá que é justamente uma linha 28 indefinida variável User User User Case ainda tem um erro Class Not Found User Outputs não comprei o nome do arquivo

**[11:02]** não estou bem está certinho categoria sempre tenho que conferir isso o nome da classe está certo o nome do arquivo estava errado Ctrl J de novo ainda mais erros se a gente ler os erros aqui, é importante ler porque o nosso Ditio agora está experimentado e não está passando nada para lá eu queria que ele por causa disso é o total que eu fiz eu já peguei aqui o método total perfeito finalmente passa perceba o total não foi especificado no nosso paginate esse cara aqui não tem como correr deixa para depois no nosso bloco de paginate não tem o método total vamos implementar aqui o método total e vai retornar um total de 0 depois você poderia verificar se retornou o total certinho enfim Ctrl J de novo agora dessa vez em itens

**[12:44]** tendo que esse item não existe linha 31 o método aí também o erro itens não existe estamos retornando um Ditio o Ditio não tem itens mesmo o Ditio não está completo ou seja a nossa implementação não ficou 100% o nosso Ditio de saída está faltando itens estou utilizando lá é um array array de itens perfeito vou deixar aqui com o valor vazio então de forma que seja obrigado para passar agora aqui já vai dar erro porque eu não estou retornando itens itens e aqui eu passo os itens que esse cara aqui que é uma interface me retornou é os itens vou entrar aqui também de utilizar a interface a volta complete perfeito aqui é itens mesmo pegando a propriedade vou tributo itens do nosso Ditio e ainda continuando a nossa assertCount precisa receber um valor

**[14:24]** interval aqui eu passei um count ele mesmo já vai enterar isso aqui para verificar também que os erros ali que o próprio é bem claro finalmente passou

---

← [Criar o teste de listagem de categorias](../m04-camada-de-aplicacao-categorias/f338-m04-a13-criar-o-teste-de-listagem-de-categorias.md) · [Melhorando os testes de paginação do usecase](../m04-camada-de-aplicacao-categorias/f338-m04-a15-melhorando-os-testes-de-paginacao-do-usecase.md) →
