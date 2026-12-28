---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Video"
aula: 10
titulo: "Criar a interface do gateway de video"
duracao: "03:14"
status: transcrita
conteudo_id: 9377
video_id: "dc92670d-beae-4386-aa37-c284e305e62d"
temas: []
---

# Criar a interface do gateway de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Video](f330-m22-entidade-video.md)

← [Testes dos objetos de valor](../m22-entidade-video/f330-m22-a09-testes-dos-objetos-de-valor.md) · [Testes unitários do caso de uso de criação de vídeo](../m23-use-cases-video/f330-m23-a01-testes-unitarios-do-caso-de-uso-de-criacao-de.md) →

## Transcrição

**[00:00]** Olá! Sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o Gateway principal, que é o Gateway de persistir um vídeo, que é muito simples. E depois a gente também vai precisar voltar para criar um Gateway para persistir o recurso, o binário do banner, da imagem, do trailer. Esses caras também vão precisar de um Gateway específico para eles, para fazer uma interligação do nosso caso de uso com o storage final. Mas por hora a gente vai criar apenas o nosso padrão, que é o Video Gateway. E aí na hora de fazer os casos de uso sim que a gente vai trabalhar nessa outra ótica, que é a ótica do recurso, do arquivo que foi feito o upload.

**[00:48]** Então bora lá, receitinha de bola aqui, interface video gateway. Não tem muito segredo. Aqui a gente vai precisar do video create, que recebe um vídeo em vídeo. A gente vai precisar do update. Vamos precisar do void, delete by id, que recebe um video id. Vamos precisar de um find by id, que retorna um opcional de vídeo. E vamos precisar, é claro, do nosso querido find all, que recebe um search query e retorna um pagination de vídeo.

**[02:00]** Só que é o seguinte, esse search query que a gente tem aqui, ele é um search query muito genérico, então a gente não vai utilizá-lo. A gente vai copiar e colar o search query pra cá e vamos até nomear de video search query, pra que a gente possa usar aqui. Perfeito. Ele vai ter uma query específica com mais atributos do que a simples genérica. Por ora vamos deixar aqui só com os campos genéricos. Depois a gente volta pra modificar e incluir novos campos. Mas ele vai ter novos campos, então por exemplo, a gente quer escolher todos os vídeos de uma determinada categoria, todos os vídeos de um determinado gênero, todos os vídeos de um determinado autor e assim por diante. Então vamos já deixar esse cara criando aqui.

**[03:01]** Bom, é isso. O nosso gateway é bem simples, ele não passa no gateway de um crude convencional mesmo. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes dos objetos de valor](../m22-entidade-video/f330-m22-a09-testes-dos-objetos-de-valor.md) · [Testes unitários do caso de uso de criação de vídeo](../m23-use-cases-video/f330-m23-a01-testes-unitarios-do-caso-de-uso-de-criacao-de.md) →
