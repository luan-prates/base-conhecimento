---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "RabbitMQ"
aula: 14
titulo: "Detalhes nos nomes das filas e testar encoder"
duracao: "03:09"
status: transcrita
conteudo_id: 9366
video_id: "c73e74df-779f-471e-b0ac-f2b9f1dadae2"
temas: []
---

# Detalhes nos nomes das filas e testar encoder

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [RabbitMQ](f338-m37-rabbitmq.md)

← [Passando a função de callback no consumer](../m37-rabbitmq/f338-m37-a13-passando-a-funcao-de-callback-no-consumer.md) · [Finalizando a integração entre os microsservicos](../m37-rabbitmq/f338-m37-a15-finalizando-a-integracao-entre-os-microsservicos.md) →

## Transcrição

**[00:00]** Agora eu quero mostrar um bugzinho que teve, não um bugzinho, mas uma falta de atenção e não é uma falta de atenção, porque são muitos detalhezinhos, mas é bom acontecer comigo aqui que a gente vai pegando essas ideias, você já vai pegando esses erros. Veja, eu estou chamando a fila desse aqui, ou tanto a fila que este microserviço nosso está bindado, quanto a key desse nosso microserviço, dessa fila, RouteKey, de microcatálogo, beleza, ok, microcatálogo, se eu olhar aqui no nosso encoder, aqui está com o nome de microencoder, então ele está mandando para esse cara daqui, é esse valor que ele está mandando, ou eu deixo o nome lá, com esse nome, deixa eu copiar aqui, deixa com esse nome já resolveu todos os nossos problemas, porque já vai estar mandando para o consumer correto, a gente já está conectado nesse consumer, está tudo perfeito, a gente já está conectado nessa fila, resolveu o problema, ou eu mudo, deixo aqui com o nome mais coerente, o nome dessa fila aqui, e mudo no microencoder, quanto faz, fica até o critério, eu vou deixar com esse nome aqui mesmo, microencoder, me volta lá no microserviço de encoder, volta aqui, vou subir o serviço dele de novo, deixa ele run novamente, beleza, é só para a gente conseguir testar, vou vir aqui no drive, e vou deletar todos esses arquivos aqui, vou excluir esse aqui, para a gente, vai ficar muito arquivo aqui que a gente fica difícil de ver depois, vai dar excluindo aqui, vai excluir, vou dar paradinho aqui bonitinho, já tem um consumer conectado aqui, veja que já fez de equipo, visa, então

**[01:48]** vamos tocar qualquer coisa aqui, deixa eu vir aqui no meu postman, manda eu criar, vamos vir aqui no webqmq, depois a gente conferir no banco, olha, tem um run aqui, aqui os dois arquivos, tanto o nosso, desse microserviço que ele subiu, e o do microencoder, perfeito, e agora, vamos ver aqui, o j, vai chamar aqui o consumer, está aqui, exatamente aquele feedback que ele dá, exatamente como dá na documentação, então ele retorna o JobID, ele retorna aqui o que ele torta para a gente, esse aqui, ele converte para essa tecla, esse vídeo, então veja, ele tem o encoded video folder, veja o rl lá, ele retorna para a gente, o resourceid, que é o mesmo id que eu mandei, que é o id do meu vídeo, esse outro id que é o id interno dele, pra mim não interessa, e ele retorna um string aqui com o arquivo que ele fez o encoded, enfim, funcionou com sucesso, então agora o que a gente tem que fazer?

**[02:55]** Acho que agora já está bem claro, você pega esse dado aqui, manda para o nosso usecase, nosso usecase vai mandar para o banco de dados e fechou isso, com isso a gente já fechou com sucesso, então é isso aí, bora terminar isso daqui.

---

← [Passando a função de callback no consumer](../m37-rabbitmq/f338-m37-a13-passando-a-funcao-de-callback-no-consumer.md) · [Finalizando a integração entre os microsservicos](../m37-rabbitmq/f338-m37-a15-finalizando-a-integracao-entre-os-microsservicos.md) →
