---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "DIP"
aula: 2
titulo: "Utilizando o DIP"
duracao: "04:49"
status: transcrita
conteudo_id: 15440
video_id: "c563d3f0-be93-45e0-92c5-0bc36bd7f049"
temas: []
---

# Utilizando o DIP

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [DIP](f413-m07-dip.md)

← [Introdução e consequências](../m07-dip/f413-m07-a01-introducao-e-consequencias.md) · [Dependency Inversion vs Dependency Injection](../m07-dip/f413-m07-a03-dependency-inversion-vs-dependency-injection.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior, eu trouxe aqui para vocês um código mostrando a violação do dependency inversion principle. Agora vamos para a parte boa. Vamos ver como é que isso aqui consegue ser resolvido. Então, aqui a gente consegue mudar a forma de como que a gente vê essa dependência. A nossa ideia aqui é que a classe de alto nível não dependa mais da classe de baixo nível. Ela vai depender de uma abstração. E nesse caso, essa abstração é uma interface. Poderia ser uma classe abstrata, poderia ser qualquer coisa. O ponto agora é que eu tenho uma interface de database, que tem um método insert aqui para a gente.

**[00:52]** E agora, aqui eu tenho uma implementação de uma classe do MySQL Database implementando o meu database interface. Eu também criei uma outra implementação agora aqui do Postgres implementando o database interface. O que eu estou querendo dizer aqui é que o MySQL database e o Postgres database é um database interface. Basicamente isso que eu estou dizendo aqui. Agora, o que acontece? Se eu for olhar o meu user service, eu tenho uma situação diferente. No meu user service, eu vou passar aqui que o meu atributo database, ele é um database interface. E agora, o que vai acontecer aqui comigo vai ser o seguinte.

**[01:41]** Toda vez que eu vou criar um novo user service, ao invés de eu inicializar o meu database interface aqui dentro, eu estou injetando uma dependência aqui dentro. Mas se você perceber, eu não estou mais colocando aqui um MySQL, eu não estou mais colocando aqui o Postgres, eu não estou mais colocando aqui o Postgres, eu estou colocando a minha interface. Isso significa que se eu for criar um novo user service, basta eu passar a minha implementação do MySQL ou do Postgres e o meu user service vai conseguir compreender. Por outro lado, o que acontece aqui também? O user service vai conseguir compreender. Por outro lado, o que acontece aqui também? O user service não depende mais da implementação de baixo nível do Postgres e também do MySQL.

**[02:35]** Ele depende de uma abstração. E qual é a abstração que ele está dependendo? O database interface. Então, classe de alto nível, user service, não pode depender de baixo nível, que é um Postgres. Ele tem que depender de uma interface. E se ele depender dessa interface, dessa abstração, para que o Postgres seja utilizado, ele tem que implementar essa abstração. Então, na prática, quando a gente for criar os nossos objetos aqui, se você perceber, eu tenho, estou criando um MySQL User Service, então eu dou um New User Service e dentro do User Service, no construtor, eu estou passando um MySQL Database. A mesma coisa do meu Postgres User Service.

**[03:22]** Eu vou ter o meu User Service recebendo no construtor um Postgres User Service, né? Eu vou ter o meu User Service recebendo no construtor um Postgres Database. Isso aqui vai funcionar por quê? Porque tanto o Postgres Database quanto mais Kelly Database são, né, ou seja, implementa um Database Interface. Tá? E a demonstração de uso nesse caso seria mais Kelly User Service, Create User João, PostSQL User Service, Create User João, PostgreSQL User Service, Create User Maria. O ponto aqui é que eu tenho um desacoplamento muito forte, eu posso substituir as implementações, eu tenho mais flexibilidade e também testabilidade. Por quê? Agora se eu quiser testar o meu User Service, o que vai acontecer? Eu não preciso mais depender do MySQL e do Postgres.

**[04:08]** Eu vou testar isso aqui de uma forma de unidade. Eu posso criar um fake database para eu fazer testes aqui, mas o grande ponto é que meu user service agora ele está livre para ser testado sem depender de qualquer tipo de implementação. Ou seja, se o MySQL mudar, se o PostgreSQL mudar, isso não vai afetar a testabilidade do nosso user service. No próximo vídeo, eu quero trazer um tema que às vezes acaba gerando uma confusão com essas letrinhas ainda do dependency inversion, que é muito em relação à parte de dependency injection. Então, vamos falar sobre isso no próximo vídeo.

---

← [Introdução e consequências](../m07-dip/f413-m07-a01-introducao-e-consequencias.md) · [Dependency Inversion vs Dependency Injection](../m07-dip/f413-m07-a03-dependency-inversion-vs-dependency-injection.md) →
