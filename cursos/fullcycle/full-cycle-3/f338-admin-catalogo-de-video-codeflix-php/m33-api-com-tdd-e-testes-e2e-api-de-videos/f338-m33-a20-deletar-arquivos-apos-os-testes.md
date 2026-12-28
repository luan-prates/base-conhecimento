---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 20
titulo: "Deletar arquivos após os testes"
duracao: "03:13"
status: transcrita
conteudo_id: 9212
video_id: "f72d8c9a-c32f-4155-b15a-c025173bfbd0"
temas: []
---

# Deletar arquivos após os testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Teste e2e e upload das imagens do video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a19-teste-e2e-e-upload-das-imagens-do-video.md) · [Teste e2e de validação do video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a21-teste-e2e-de-validacao-do-video.md) →

## Transcrição

**[00:00]** E agora o que é que falta fazer nesse nosso teste aqui, agora a gente precisa também sempre que fizer upload de vídeos que foram vídeos que a gente fez por teste, não só vídeos, são vídeos, imagens, etc, no caso são 5 arquivos que a gente fez o upload aqui, é interessante deletar esses arquivos para evitar registros órfãos, por exemplo, imagine que você vai ter uma pipeline de testes, então isso vai rodar várias vezes, então se você não deleta, está sempre acumulando um lixo ali, não é interessante, e até mesmo a nossa máquina também, para desocupar espaço, enfim. Bom, o que é que a gente vai fazer, faz simplesmente aqui o nosso vídeo API test, veja que está aqui, está comprovado que realmente está usando o piloto certinho, inclusive a gente tem as validações, depois que a gente ver todas as validações, eu posso vir aqui e simplesmente deletar, então como a gente vai fazer isso, eu faço storage, aqui eu pego o método delete, diretório, qual que é o diretório, é o id do vídeo, então está bem fácil, eu pego o nosso response, JSON, e aqui eu pego o nosso data, id, só isso, e nada mais, vamos rodar o teste que vai verificar se vai ficar registros órfãos aqui, vou recolher aqui, venho dentro de storage, deixo o app aberto, vou deletar esses vídeos aqui, beleza, vejo que o nosso app está bem enxuto, ctrl alt f para rodar todos os testes do arquivo, veja que não tem nenhum arquivo aqui, porque ele fez o upload, verificou se existia, existiu, deletou, e sucesso, então com isso a gente conseguiu remover isso.

**[01:25]** Para finalizar, já vou trazer mais uma correção de bug aqui, não correção de bug, mas algo que faltou, vou rodar todos os testes aqui só para mostrar que vai criar um arquivo aqui, porque, ctrl alt L para rodar todos os nossos testes, vamos aguardar aqui e vamos ver se vai ter algum arquivo órfão, veja que dentro de vídeos ele criou, mas deletou, mas em um teste que eu fiz lá eu passo nesse cara aqui, nesse base de teste, esse aqui é o de Feature, temos o Core, o vídeo, esse base aqui, aqui ele está fazendo upload de arquivos, mas em nenhum momento a gente deletou esses arquivos, embora ali não ficou nenhum arquivo, porque a gente pode ter deletado um teste, mas no geral é interessante a gente deletar esse arquivo depois do teste, então eu vou deixar aqui comentado, já meio que pronto, aqui a gente faz o upload, make sct, e na realidade não tem nenhum arquivo aqui, pelo menos não agora, mas em outro teste que eu fiz ele acabou gerando sim arquivos mas esse aqui deletou, interessante, enfim, não tem nenhum arquivo aqui, mas se eventualmente tiver, basta simplesmente repetir o mesmo processo que a gente fez aqui, para deletar o diretório, ele deleta o diretório, que foi criado aquele vídeo com todos os arquivos, eu vou até evitar aqui, porque se eu coloco agora para deletar o vídeo no base, pode ser que em algum outro momento, em outro teste que a gente fez, ele precisa verificar esse arquivo e sai que não vai existir mais e pode gerar mais erros, então por isso realmente não apareceu o bug aqui, que eu tinha feito outro teste e apareceu, mas se aparecer a gente já sabe como resolver

**[03:10]** então é isso aí e bora para a nossa próxima aula

---

← [Teste e2e e upload das imagens do video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a19-teste-e2e-e-upload-das-imagens-do-video.md) · [Teste e2e de validação do video](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a21-teste-e2e-de-validacao-do-video.md) →
