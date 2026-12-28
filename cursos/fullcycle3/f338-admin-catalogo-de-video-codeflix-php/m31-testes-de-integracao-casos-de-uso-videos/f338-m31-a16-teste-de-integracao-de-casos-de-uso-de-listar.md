---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração casos de uso vídeos"
aula: 16
titulo: "Teste de integração de casos de uso de listar video"
duracao: "04:32"
status: transcrita
conteudo_id: 9055
video_id: "199b1a78-8996-49aa-9a7b-b823b6170c87"
temas: []
---

# Teste de integração de casos de uso de listar video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração casos de uso vídeos](f338-m31-testes-de-integracao-casos-de-uso-videos.md)

← [Teste de integração de casos de uso de deletar video testar exception](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a15-teste-de-integracao-de-casos-de-uso-de-deletar.md) · [Teste de integração de casos de uso de listar video testar exception](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a17-teste-de-integracao-de-casos-de-uso-de-listar.md) →

## Transcrição

**[00:00]** Então, agora a gente vai para o nosso próximo teste de integração do nosso UseCase e eu vou elegir aqui agora o UseCase de listagem porque retorna um single. Aqui tem um erro, mas na verdade não é, porque o repositório retorna a nossa entity e a entity não tem esses métodos. Retorna a entity vídeo que é a entity que extende entity. Já sabe por que. Enfim. Então, vamos testar este cara aqui. Vamos criar um teste para ele. ListVideoUseCase. Vou botar aqui. PHP Artisan Make 2.0 Teste. Nossos testes estão ficando aqui só para não ficar errado. Esse é certo. Fundamento de testes.

**[00:47]** Feature. For. UseCase. Vídeo. E o nome do teste. No caso, ListVideo. Um sufixo teste. Não esqueça o sufixo teste. Escrevo no lugar certinho. Escreveu no lugar certinho. Perfeito. E vamos começar a trabalhar neste cara aqui. A gente vai testar o nosso client. Eu justamente vou chamar de list. Que é a ação que a gente está fazendo ali. A primeira coisa que a gente faz. Criar uma instância deste cara. A gente já sabe como fazer isso. UseCase. Recebe meu ListVideoUseCase. Tem que injetar aqui no construtor dele.

**[01:33]** Posso usar o próprio AppMake. Ele já pega a interface e faz o bind automático. Isso ajuda demais. Importar este cara aqui. Importar este aqui. Agora que a gente passa. UseCase. Chamo o metaseq. O metaseq ele espera um DTO de entrada. Coloca o nome do DTO aqui. ListInputListDTO. Não tem DTO. Passamos o id e volta.

**[02:45]** Nós temos o response. É o que a gente vai validar agora. Response. E o que ele devolve aqui. Eu preciso verificar se retorna nesse nosso DTO de saída. Não precisa a gente ter um teste unitário que garante isso. Mas, eu posso verificar por exemplo. Quando se eu pegasse um vídeo que tivesse arquivos. Eu poderia verificar se retorna uns arquivos. Nesse próprio nosso vector de vídeo. Vídeo vector. Aqui a gente não está criando arquivos nem nada. A gente simplesmente colocou as informações básicas que precisa. Se eu estivesse trabalhando com essas informações aqui. Eu poderia passar aqui no nosso create. Por exemplo.

**[03:31]** Um vídeo file. Aí eu passaria as informações do vídeo. Ele persistiria isso no banco. Ele estaria tudo em paz. Não preciso. Nosso foco é simplesmente verificar se retornou ou não. Se retornou. Está em paz. É o que eu preciso. Porque se ele tiver mídia. Vai retornar a mídia para mim com sucesso. A gente já tem toda essa dinâmica muito bem testada. Especialmente nossa camada de repositório. Então nós temos um teste de integração que garante isso. Então vou simplesmente verificar se retornou algo. Não pode retornar NULL. Não diz.

---

← [Teste de integração de casos de uso de deletar video testar exception](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a15-teste-de-integracao-de-casos-de-uso-de-deletar.md) · [Teste de integração de casos de uso de listar video testar exception](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a17-teste-de-integracao-de-casos-de-uso-de-listar.md) →
