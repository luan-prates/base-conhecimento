---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure cast-member"
aula: 6
titulo: "Testes integrados do método create do gateway de castmember"
duracao: "05:41"
status: transcrita
conteudo_id: 9113
video_id: "8a291dea-fa3c-484e-9136-507df47fe541"
temas: []
---

# Testes integrados do método create do gateway de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure cast-member](f330-m18-infrastructure-cast-member.md)

← [Criando a implementação do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a05-criando-a-implementacao-do-gateway-de-castmember.md) · [Implementando o método create do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a07-implementando-o-metodo-create-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai começar de fato a implementar o nosso Gateway, ou melhor, os métodos do nosso Gateway. E claro, assim como todos os outros módulos, a gente vai começar primeiro fazendo o TDD, o test, e depois a implementação para seguir justamente o TDD. Então, bora lá. public void a Então, esse é a receitinha de bolo para a gente criar um método novo, um testzinho novo. given a valid castmember when calls create should persist Então, bora lá.

**[00:56]** O que a gente vai fazer aqui? given finalvar expectedname igual a fixture.name Esse cara a gente já conhece, vou até importar estaticamente aqui. expectedtype E aí eu vou trazer o type aqui, só que é claro, ele não vai conseguir encontrar, então fixture.castmember.type estatic import, beleza. Agora, castmember.newmember passando o type aqui.

**[01:48]** finalvar a member beleza a member.getid Então, finalvar expectedid E, por último, vamos fazer um assert aqui. zero castmember.repository.count Então, vamos garantir que não tem ninguém, nem nada persistido no banco. beleza when castmember.getid create a member finalvar actual member Então, aqui é o retorno do membro, o retorno do create.

**[02:40]** E aí vai vir os dem da vida, que é basicamente, primeiro este cara aqui. Então, assert equals one, agora a gente deveria ter um no banco de dados. E os asserts aqui do nosso actual member. Então, actualmember.getname expectedname Então, a gente espera que este valor não tenha alterado depois de ir para o gateway voltado. Então, expectedid.getid expectedtype.gettype E, por último, mais ou menos importante, o amember.createdAt igual a actualmember.createdAt amember.getupdatedAt actualmember.getupdatedAt E, para garantir que não tem nenhum sair de efect at all, a gente até pode passar para o create uma cópia do member a gente passa um clone do member e garante que estes caras vão se manter com as propriedades corretas aqui.

**[04:00]** Beleza, então, uma vez que a gente verificou este cara, agora a gente precisa verificar o que foi de fato persistido. Então, vamos usar o findById expectedid.getValue.get finalVar.persistedMember Bacana. Lembrando que eu deixo este get aqui, porque o findById retorna um opcional. Então, é algo que pode estar presente ou não. Na implementação de verdade, a gente nunca usa o get. Por quê? Porque se não tiver um valor dentro do opcional, uma exception de noSearchElement vai ser explodida. E não é isso que a gente quer na implementação de fato, no package main.

**[04:49]** Mas aqui no teste, não faz diferença. Se lançar esta exception, está tudo bem. O teste vai quebrar e eu quero que quebre mesmo. Então, é por isso que a gente usa o get aqui no teste. E aí eu vou copiar e colar estes aqui de baixo, só que eu vou mudar aqui. Tudo que é actualMember vai ser persistedMember. E aqui só é o getValue. Este cara nem precisava comparar, porque eu já estava buscando por id, mas ok. Então, basicamente é isso. Vamos executar aqui o nosso testezinho. Mas obviamente ele vai estar quebrado, porque a gente de fato não tem nada persistido. Bom, o primeiro TDD é isso.

**[05:36]** Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Criando a implementação do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a05-criando-a-implementacao-do-gateway-de-castmember.md) · [Implementando o método create do gateway de castmember](../m18-infrastructure-cast-member/f330-m18-a07-implementando-o-metodo-create-do-gateway-de.md) →
