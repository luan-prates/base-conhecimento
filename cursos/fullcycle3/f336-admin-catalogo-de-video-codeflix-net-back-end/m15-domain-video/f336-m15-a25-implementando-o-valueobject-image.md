---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 25
titulo: "Implementando o ValueObject Image"
duracao: "04:22"
status: transcrita
conteudo_id: 9516
video_id: "d03ac8d3-b343-4037-b63e-a2e9bdb800d4"
temas: []
---

# Implementando o ValueObject Image

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Escrevendo o teste para o Value Object Image](../m15-domain-video/f336-m15-a24-escrevendo-o-teste-para-o-value-object-image.md) · [Implementando a classe base para os Value Objects](../m15-domain-video/f336-m15-a26-implementando-a-classe-base-para-os-value-objects.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo ou muito bem-vinda a mais uma aula. Então, bora lá implementar o nosso image aqui, que vai ser um Value Object. Por enquanto, a gente vai implementar de maneira bem simples. Beleza? Então, vamos lá. Vamos aqui na escadinha. É o nosso domain. A gente vai criar aqui a pastinha, Value Object. A gente já não tem. Tchã, tchã, tchã. Add. New folder. Value. Object. Beleza. E aí, a gente vai criar o nosso image nesse cara. Image. Bom, aqui, se você está por dentro das últimas features do .NET, as últimas dão um tempinho. A gente tem agora o record, que a gente pode usar aqui um record para a gente acabar já ganhando essa igualdade por atributos.

**[00:56]** Mas, a gente vai usar a class. Eu costumo usar a class, porque igual com o record ali, a gente já vai ganhar essa igualdade. Vai ser como se fosse um struct, já vai fazer a igualdade por atributos. Porém, pensa comigo. Se eu tenho dois endereços, e por acaso nesse endereço eu tenho observação também, algum tipo de observação, a observação desses dois endereços pode ser diferente, mas se o restante das propriedades baterem, esses dois endereços serão o mesmo endereço. Independente se a observação é diferente ou não. Então, é isso que eu penso. Nem sempre, um velho ovo, a igualdade dele vai ser por todas as propriedades, bater todas as propriedades. Também pode ter a questão de que uma propriedade é irrelevante para tentar verificar a igualdade. Por isso que eu crio como class e acabo criando os métodos para a igualdade manualmente, que é o que a gente vai fazer daqui a pouco, acho que na próxima aula.

**[01:46]** Mas, bora fechar o image primeiro. Então, bora lá. Bom, eu vou ter o nosso CEP, e aí o PEF, eu posso tratar ele como um próprio J aqui mesmo, e aí ele vai ser uma String, vou botar aqui, algo ruim aqui, vai ser uma String, beleza, vai chamar PEF mesmo, e beleza, né? Ah, ok. Só que aí a gente pode pensar, ele não é tão private set, porque esse cara é imutável, ele não muda, então ele não vai ter nada aqui, na verdade. Porque se ele não tem nada, ele significa que ele é um private init, ou um init, né? Mas aí, se eu não coloco nada, ele já vai entender que ele é um init, ok? Daqui eu crio um starf, opa, starf, aqui, só para pegar o PEF, beleza, vou passar para o Express, esse cara, aí eu pego o PEF, né, distancio ele, e boa, então eu tenho o meu image, né?

**[02:45]** Bom, perfeito aqui, é o que eu precisava, né? Vamos verificar lá se o nosso teste agora vai passar. Beleza, ele já encontrou, vamos procurar o nosso teste de image aqui. Domain, image, esse cara aqui, vamos fazer esse teste. E passou aqui, né? Image, então, passando, belezinha. Beleza, é o que a gente precisava aqui, né? Só que, aí algumas coisas que a gente falou, né? Tem a questão da igualdade, que é por parâmetros, e não pelas propriedades, não pela referência, ou por um ID, na verdade, não é pelo ID, sim pelo espaço, e também outra questão que a gente tem na questão da igualdade, é que a gente vai precisar implementar, não implementar, a gente vai precisar criar um padrão, criar uma classe base aí de ValueRobots para a gente conseguir fazer isso padronizado, fazer tanto essa questão da igualdade quanto outras questões padronizadas, beleza? Então, bom, na próxima aula, a gente vai pegar e focar nessa questão de criar essa classe abstrata, que vai ser o ValueObjects, e deixar ela padronizada, e aí a gente puxa aqui no image, porque a gente vai ter outros caras que também vão ser ValueObjects, que é legal a gente ter uma classe base ali para compartilhar comportamento, para a gente padronizar bonitinho ali, beleza?

**[04:15]** Então, na próxima aula, a gente vai bater em cima de criar essa classe abstrata aí. Muito obrigado por estar comigo e até a próxima aula. Abração.

---

← [Escrevendo o teste para o Value Object Image](../m15-domain-video/f336-m15-a24-escrevendo-o-teste-para-o-value-object-image.md) · [Implementando a classe base para os Value Objects](../m15-domain-video/f336-m15-a26-implementando-a-classe-base-para-os-value-objects.md) →
