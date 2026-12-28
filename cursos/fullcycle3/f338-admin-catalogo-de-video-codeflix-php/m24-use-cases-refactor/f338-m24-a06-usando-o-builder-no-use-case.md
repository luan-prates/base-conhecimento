---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use Cases Refactor"
aula: 6
titulo: "Usando o builder no use case"
duracao: "07:05"
status: transcrita
conteudo_id: 8580
video_id: "cd04af35-05ed-4a7b-8491-878afdfefb86"
temas: []
---

# Usando o builder no use case

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use Cases Refactor](f338-m24-use-cases-refactor.md)

← [Design pattern builder criando implementação](../m24-use-cases-refactor/f338-m24-a05-design-pattern-builder-criando-implementacao.md) · [Criar videobaseusecase](../m24-use-cases-refactor/f338-m24-a07-criar-videobaseusecase.md) →

## Transcrição

**[00:00]** Então agora vamos efetivamente utilizar o nosso Builder, que é o nosso Build de construção da nossa entidade de vídeo. Ela já tem todos os passo a passo que a gente precisa ali, obviamente eu não vou utilizar um Director para construir diferentes subversões, porque a gente vai construir ele passo a passo, e o que eu preciso aqui? Basicamente o que a gente atende, já atende. Então o primeiro que a gente vai fazer é criar o objeto do nosso Builder, eu posso criar ele aqui em cima, por exemplo aqui agora ao invés de ter a própria entidade, no próprio Builder ele vai carregar isso. Então aqui eu vou criar o nosso Builder, não vou ter mais a int, eu só pego a int a partir do Builder, ele vai carregar a entidade nele, então Builder, posso colocar um vídeo Builder, vídeo Builder, o nome que eu deixei aqui para importar certinho, Builder Vídeo, um Builder Vídeo, beleza?

**[01:02]** Então o que eu vou injetar no construtor, ou seja, toda vez que a gente utilizar o nosso Builder, automaticamente ele vai injetar ele no nosso Builder, no meu vídeo Builder, Builder Vídeo, beleza? E a partir desse cara aqui, a gente consegue fazer tudo o que tem que ser feito, por exemplo, esse processo de criação da entidade, que eu fiz tudo aqui, não fica aqui mais, então aqui eu vou remover essa linha, eu faço um Viz Builder, lá no Builder a gente tem um método createEntity, onde eu passo para lá um objeto com os valores que a gente criou, a gente coloca o objeto no nosso próprio input, no nosso DTO, beleza?

**[01:59]** Lembra também que lá no nosso Builder, acho que faltou um processo, e nesse create aqui atual, no create que a gente tem no user case de hoje, a gente coloca também as categorias, deixa eu ver se eu coloquei isso aqui, não coloquei, eu preciso colocar as categorias, ou seja, eu preciso colocar tudo isso aqui, não ficou errado no nosso Builder, só faltou colocar as informações. Aqui eu passo dizEntity, pronto, corrigi o nosso Builder para ficar certinho, uma vez que eu já fiz isso, esse método aqui, ele se torna inútil, porque a gente jogou o nosso user case, beleza?

**[02:46]** Então aqui a gente cria a nossa Entity, onde eu preciso pegar a Entity agora, ou seja, onde a gente está pegando a Entity aqui? Aqui eu estou passando para o nosso repositório a Entity, e como que eu pego a Entity agora? Através do Builder, então eu faço Builder, e lá nós temos o método getEntity, que retorna justamente Entity, e aqui nesse momento a gente atualiza o nosso banco de dados com as informações da mídia, que no caso não é simplesmente só a mídia, as mídias do vídeo, mas também tem a imagem, tem todas aquelas questões. No final aqui no output, aí eu nem preciso mais passar Entity aqui para o output, fica até estranho, porque agora como eu tenho o Builder aqui com todas as informações, então aqui eu não preciso mais saber ir assim, eu posso ir aqui, Entity, Recebe, Builder, getEntity.

**[03:39]** Pronto. E aqui tem o nosso output mais enxuto, vamos perceber que o nosso metaseq está bem enxuto, depois do storage de files a gente vai retratar ele também, e aqui agora esse processo não fica mais responsável aqui no nosso user case, quem vai fazer isso é o nosso Builder. Então agora, o que que a gente faz? Eu faço Builder, e agora o que eu vou adicionar? Head, vídeo, mídia, vídeo, então eu passo o path, qual que é o path? Esse cara daqui, e eu passo o mídia status, qual que é o status? Então eu passo em mídia, status, nesse caso processando, porque na sequência já deixa ele ficar mais enxuto que esse cara também, antes para o nosso evento. Vamos para o próximo passo aqui, então aqui agora eu passo em thisBuilder, e aqui a gente adiciona o trailer, onde eu passo o path, só isso e nada mais, uma bela enxugada aqui.

**[04:40]** Agora para a imagem, a gente vai adicionar a imagem, então eu passo o head, thumb, eu passo o path, e aqui eu passo o nosso ThumbHead, bastante cuidado com uma dessas variáveis para não errar, e aqui eu passo o nosso banner, banner, banner, banner, eu passo o path do banner, pronto, eu fiz isso, e agora eu estou utilizando o nosso Builder, vou rodar o teste para ver se tem alguma coisa errada, olha, tem uma falha ali, já vamos ver porquê, já vamos corrigir também, aqui eu não estou tendo acesso a int, veja o que eu estou passando aqui, no path eu estou pegando o intid, a gente não tem mais esse int, ou seja, esse path aqui está errado, o que eu posso fazer, eu vou criar uma variável aqui chamada path, o path recebe, então eu pego o id da int, que é o path onde eu vou armazenar os arquivos desse vídeo, ou seja, dessa nossa entidade, então eu pego o nosso Builder, lá nós temos o método getInt, que retorna a entidade, e a int ela tem o método id, que retorna o id, então este é o path, e quando eu estiver fazendo isso aqui, eu passo a variável path, até mais clarente, ou seja, com um aumento é melhor, eu sei dessa refeição que a gente fez aqui, ou bem melhor, beleza, rodo de novo, vamos ver se ainda tem alguma falha, ainda

**[06:20]** tem uma falha, e vamos ver porquê, tem definido int no nosso createUseCase, no lugar que eu estou utilizando o int ainda, onde eu estou utilizando o int, aqui, ainda faltou, não, só no bannerFile, aqui, falta mais um, substituição aqui, novo, e passou, então veja, agora eu estou utilizando o Builder, que dá uma enxugada bem boa, mas o grande ponto do Builder aqui não é só a enxugada, mas a gente definiu o passo a passo da criação do nosso objeto de categoria, não de categoria, de vídeo, então eu gosto dessa função select para ele, e tudo o que eu precisar de montar, ou seja, de evoluir o nosso objeto, todo o passo a passo é definido nele aqui, é exatamente o que a gente precisa.

---

← [Design pattern builder criando implementação](../m24-use-cases-refactor/f338-m24-a05-design-pattern-builder-criando-implementacao.md) · [Criar videobaseusecase](../m24-use-cases-refactor/f338-m24-a07-criar-videobaseusecase.md) →
