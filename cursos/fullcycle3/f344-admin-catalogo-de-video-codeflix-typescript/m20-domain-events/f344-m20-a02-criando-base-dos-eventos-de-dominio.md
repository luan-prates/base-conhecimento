---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Domain Events"
aula: 2
titulo: "Criando base dos eventos de domínio"
duracao: "07:03"
status: transcrita
conteudo_id: 11975
video_id: "5f1100fe-8460-4e15-a547-ea191d41acb8"
temas: []
---

# Criando base dos eventos de domínio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Domain Events](f344-m20-domain-events.md)

← [Introdução aos Domain Events](../m20-domain-events/f344-m20-a01-introducao-aos-domain-events.md) · [Disparando domain events](../m20-domain-events/f344-m20-a03-disparando-domain-events.md) →

## Transcrição

**[00:00]** Salve, nerds. Beleza? Continuando a acessar aqui o nosso CodeFlix, assistindo o catálogo. Agora, pessoal, nós vamos criar aqui uma implementação abstrata para poder descrever essa necessidade de registrar e disparar eventos. Porque isso vai facilitar com que a gente utilize esse artifício em qualquer dos agregados. Então, bora lá para o VS Code. A gente vai poder começar. Eu já falei na última aula, e é muito importante que você saiba isso de cabeça. Eventos só são disparados de agregados. Apesar de a gente não ter subentidade, se eu tivesse subentidade, a entidade não dispara eventos. Se eu tivesse aqui uma operação XPTO, manipulasse aqui uma subentidade, algum campo que eu tivesse, porque a subentidade também pode ter uma operação, o evento é lidado sempre no agregado.

**[01:03]** Sempre. Eu posso fazer o que eu quiser lá na minha entidade, mas sempre eu vou manipular no agregado. Então, a gente vai chegar aqui no agregate root. Agora vai fazer muito sentido ter esse cara, porque é a partir dele que nós vamos expor as operações que a gente precisa. Então, eu vou criar aqui um método que eu vou chamar de applyEvent e outro que vai ser um registerHandler. Aqui no applyEvent, eu vou receber o evento que eu quero registrar. E no registerHandler, vou colocar qual é o nome do evento que eu quero me inscrever e o handler que vai ser um callback, vai ser uma função em que eu vou receber o evento que aconteceu e eu não tenho nada a retornar, é void.

**[02:07]** A gente ainda vai tipar isso aqui. Então, agora, se eu tiver lá o video da vida, se eu tiver lá o video da vida, dentro do video aqui, eu não sei se com os erros ele vai esquiar, mas eu posso chegar aqui, se eu quiser propagar um evento, na hora que eu mudo o título, eu posso usar um applyEvent e aqui eu vou colocar o meu evento. O evento são os dados do que aconteceu. O applyEvent, para ficar bem claro, ele não vai disparar o evento. Na verdade, ele vai disparar, mas somente o local.

**[02:54]** Ele vai disparar somente o evento dentro do próprio agregado. Mas outras partes da minha aplicação que estiverem interessadas vão pegar esse evento depois e eu vou explicar o porquê. Mas a questão que a gente tem que fazer aqui agora é criar uma interface para poder delimitar esse evento aqui. Apesar de cada evento, eles vão ter dados distintos, mas tem algumas coisas que todo evento de domínio vai ter que ter. Então, vamos acabar gerando aqui dentro do shared, o que a gente está fazendo dentro do shared aqui.

**[03:46]** Poderia colocar uma pastinha de event aqui, talvez, e aí eu vou criar um domainEvent.interface.tasks. Então, nós vamos expor um iDomainEvent que vai ser uma interface. E todo evento precisa ter qual é o ID do agregado em questão. E o ID do agregado, a gente sempre sabe que vai ser um value object, então, olha que é bom a gente ter essas marcações.

**[04:35]** O evento é um fato que ocorreu, então, eu preciso saber da data que ele ocorreu, então, eu vou colocar esse ocorrerOn. E o eventVersion, apesar de a gente não trabalhar com ele aqui no curso, mas eu vou declarar ele aqui para você já ficar ciente, que à medida que o nosso domínio vai evoluindo, os eventos de domínio também vão sendo modificados. E esses eventos vão sendo lidos por outros agentes da nossa aplicação, por outras aplicações, e às vezes houve uma modificação, agora eu tenho uma nova, eu posso versionar esses eventos, e aí isso é bom para ter um controle, porque outros interessados podem não conseguir trabalhar, podem não estar interessados na nova versão do evento, só para a gente poder rastrear bugs.

**[05:32]** Fiz modificação ali, o outro cara lá estava lendo só a versão 1 do meu evento, agora eu tenho a versão 2, então, eu tenho que fazer alterações. Então, a gente vai versionando esses eventos ao longo do tempo. Então, aqui... Eu sei que eu tenho que receber um idomene event, não interessa. O evento que eu vou registrar esse handler, ele vai ser uma string, a gente vai entender como que vai ser esse registro aqui, mas o evento que vai ser executado por esse handler, ele foi notificado e a gente vai executar alguma coisa, ele vai receber um idomene event. Pronto, essa aqui é a primeira implementação que a gente precisa. Então, agora todo o agregado vai poder aplicar um evento e vai poder registrar um handler também, para poder fazer alguma coisa.

**[06:32]** Bom, pessoal, acho que já está bom aqui nessa aula para não ficar muito grande, eu quero que as aulas fiquem menores para que você entenda esse processo, absorva o máximo possível. Na próxima aula, a gente vai fazer aqui a implementação para que a gente possa adicionar a lógica nesses dois métodos que são necessários para a gente poder lidar com os eventos. Então, vamos evoluindo a nossa saga, é isso aí e até a próxima.

---

← [Introdução aos Domain Events](../m20-domain-events/f344-m20-a01-introducao-aos-domain-events.md) · [Disparando domain events](../m20-domain-events/f344-m20-a03-disparando-domain-events.md) →
