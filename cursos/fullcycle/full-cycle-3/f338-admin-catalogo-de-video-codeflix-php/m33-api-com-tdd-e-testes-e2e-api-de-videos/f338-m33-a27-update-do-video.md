---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 27
titulo: "Update do video"
duracao: "04:28"
status: transcrita
conteudo_id: 9219
video_id: "7991d4f3-f569-4752-8ae5-e6518087a139"
temas: []
---

# Update do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Teste e2e update de video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a26-teste-e2e-update-de-video.md) · [Teste e2e deletar video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a28-teste-e2e-deletar-video.md) →

## Transcrição

**[00:00]** então agora a gente vai implementar o nosso método update do nosso vídeo controller. No meio do nosso vídeo controller, por hora, vou simplesmente arrastar o problema, vou pegar o nosso update, sem medo de fazer aplicação de código, vou simplesmente nomear aqui para update aqui a gente vai injetar o nosso update video use case importar ele, esse store aqui eu não vou utilizar, eu vou criar um específico, vou validar esse específico para esse cara, ainda não existe, beleza a gente cria as mídias aqui da mesma forma, aqui eu chamo o nosso use case aqui agora a gente vai passar um update input video gto, nesse update a gente passa título, description, que é o título que vai utilizar, essas outras informações eu não preciso, categoria, essas outras informações eu preciso, vou ver se eu removi alguma coisa a mais vou ver esse cara aqui, com o ID, ah voltou o ID, beleza com o ID, eu passo o ID que eu vou editar, justamente o ID que eu recebi aqui como parâmetro do nosso meta-update, inclusive eu não passei ele eu recebo o nosso ID perfeito, continuando aqui então, o nosso use case nossas responsas são mesmas, não precisa passar status code, que vai ser o status code de full, que é de 200, e aqui eu posso atornar o nosso new direto

**[01:42]** beleza, agora é implementado, agora vamos criar esse cara aqui eu pego o nosso bash, PHP add-on make 2.sequest e passo isso daqui maravilha, importo o nosso request, vou rolar nele, primeiro coisa é autorizar o passo para true, e aqui nas nossas regras, eu vou copiar daqui o nosso store de vídeo, por enquanto eu vou copiar aqui, depois a gente remove o que eu não vou utilizar as regras são as mesmas, depois a gente pode pensar em estratégia de reaproveitamento, ok, aqui eu não preciso do rating, eu não preciso do duration, eu não preciso de nada dessas informações aqui, apenas do title, description, categorias e as demais informações, tem aquelas questões de tamanho também por isso que é interessante a gente pensar em estratégias para reaproveitar isso beleza, está aqui o nosso update, agora sim ele está ok e acho que a gente já dá para testar, vamos ver se está certo se acertar de primeira vai ser uma grande vitória óbvio não acertou de primeira, erro 500, deu um erro aqui no nosso createAt, indefinir da propriedade createAt, provavelmente aqui no nosso título do useCase vamos ver aqui, no nosso Visual Controller, vamos lá no nosso useCase, no título de saída provavelmente nesse cara aqui a gente não vai passar o nosso createAt, como eu disse não tem um createAt faltou isso, informação importante para a gente então aqui ó, eu vou retornar aqui, public string nosso createAt

**[03:28]** como é uma informação obrigatória, vou deixar aqui a posição tanto faz, porque a gente está utilizando parâmetros nomeados, então está mais fácil lidar não é um erro simplesmente porque ele não consegue interpretar o método update vou colocar outros métodos aqui, e agora está dando erro, por que? porque faltou retornar o nosso createAt, eu pego a nossa entity e pego o método createAt, aqui já pode dar erro maravilha, vamos de novo passou, deixa eu ver se deu o método certo, vou rodar todos os testes do arquivo então ctrl alt f, que é o meu atalho aqui, e passou com sucesso então com isso agora a gente garantiu que o nosso processo de atualização do nosso vídeo está funcionando com sucesso, inclusive com o upload de arquivos, onde ele fez o upload corretamente então é isso aí, e bora para a nossa próxima aula

---

← [Teste e2e update de video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a26-teste-e2e-update-de-video.md) · [Teste e2e deletar video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a28-teste-e2e-deletar-video.md) →
