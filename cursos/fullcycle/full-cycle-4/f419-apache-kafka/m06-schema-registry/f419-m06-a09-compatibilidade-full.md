---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Schema Registry"
aula: 9
titulo: "Compatibilidade Full"
duracao: "03:18"
status: transcrita
conteudo_id: 17504
video_id: "8dd84944-e89e-439d-b261-31723320b269"
temas: []
---

# Compatibilidade Full

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Schema Registry](f419-m06-schema-registry.md)

← [Compatiblidade Forward](../m06-schema-registry/f419-m06-a08-compatiblidade-forward.md) · [Introdução](../m07-kafka-connect/f419-m07-a01-introducao.md) →

## Transcrição

**[00:00]** Para finalizar, pessoal, nós falaremos sobre o tipo de compatibilidade full ou completa, que nada mais é do que uma junção entre backward e forward. Nesse tipo de compatibilidade, os consumidores podem ler mensagens produzidas usando o esquema anterior ou um esquema novo. Ou seja, o consumidor V2, ele pode ler mensagens de um produtor V1, V2 ou V3. Agora, um consumidor V3 não pode ler mensagens de um produtor V1 ou V5. porque nós temos aqui mais de uma versão de distância entre consumidores e produtores e isso não é permitido a menos que nós estejamos trabalhando com compatibilidade transitiva. Isso significa que a ordem de atualização é irrelevante. Então, nós podemos, para um determinado esquema, atualizar primeiro o produtor e depois o consumidor, ou então atualizar um produtor, atualizar outro consumidor, depois voltar e atualizar uma outra aplicação produtora, depois um outro consumidor. Enfim, a ordem aqui é irrelevante.

**[01:00]** Parece muito bom, né? Então, nós temos aqui um tipo bem flexível que garante que nós não teremos problema de compatibilidade entre produtores e consumidores, já que nós podemos ter várias versões convivendo simultaneamente. Mas, para que isso seja possível, nós vamos ter muitas restrições naquilo que nós conseguimos fazer de um esquema para o outro, tá? Então, vamos dar uma olhada aqui naquela tabela. E nós podemos observar que a única coisa que nós podemos fazer, ou as únicas coisas permitidas aqui, quando nós trabalhamos com compatibilidade full e com Avro, é adicionar e remover campos opcionais. Então, nada mais é permitido quando nós trabalhamos com esse tipo de compatibilidade. E esse é o problema. Então, se você quiser adicionar um campo obrigatório, não é possível. Quer remover um campo obrigatório, também não é possível. Quer adicionar um in union, ou seja, quer colocar ali um tipo que antes era string, Agora permitir o valor de nulo, isso não será possível também. Quer remover um union, ou seja, um tipo que antes era NULL ou STRING e agora você quer torná-lo somente STRING, também não será possível.

**[02:09]** Quer aumentar, expandir um tipo escalar, ou seja, você quer sair de um campo int para um campo long, você não consegue. Quer diminuir aqui um campo escalar, ou seja, sair de um campo long para um campo int, você também não consegue. Então, basicamente é trabalhar com campos opcionais. Você consegue adicionar valores de full? Para campos que antes eram obrigatórios, que exigiam valor, você consegue colocar o default. Porém, você não consegue removê-lo, tá? Então, é bastante restritivo. Eu tentaria aqui escolher ou backward ou forward na maioria dos cenários. E no último caso, ir para o full. Nós ainda temos os tipos transitivos sobre os quais nós nem iremos falar, tá? Porque eles ainda são mais restritivos. Eles vão se tornando cada vez mais restritivos, já que a comparação, o check de compatibilidade vai acontecer entre todas as versões. Então, eu não iria por esse caminho, tá? Mas se você quiser dar uma olhada aqui, nós temos aqui a transitivity property. Compensa você observar aqui, mas evite ao máximo possível.

---

← [Compatiblidade Forward](../m06-schema-registry/f419-m06-a08-compatiblidade-forward.md) · [Introdução](../m07-kafka-connect/f419-m07-a01-introducao.md) →
