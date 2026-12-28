---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "SRP"
aula: 3
titulo: "Atores como stakeholders e como componentes"
duracao: "04:53"
status: transcrita
conteudo_id: 15414
video_id: "61915db6-e9fb-4724-b1cf-67fb64e76681"
temas: []
---

# Atores como stakeholders e como componentes

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [SRP](f413-m03-srp.md)

← [Atores e razoes para mudança](../m03-srp/f413-m03-a02-atores-e-razoes-para-mudanca.md) · [Exemplo de Booking](../m03-srp/f413-m03-a04-exemplo-de-booking.md) →

## Transcrição

**[00:00]** Bom, pessoal, aqui nessa parte eu quero trazer para vocês e conseguir tangibilizar um pouco mais essa história dos atores. Então, nós temos atores como stakeholders, ou seja, usuários do sistema, mas a gente tem atores também como componentes do sistema. Nós próprios desenvolvedores temos intenções dentro do próprio código de fazer coisas diferentes. Então, a gente tem que entender essa variação. Por exemplo, atores como stakeholders. Então, eu tenho uma classe de employee, né? E ali eu tenho a definição de um salário, realizar pagamento e gerar um relatório de auditoria em relação aos funcionários.

**[00:46]** Então, se você perceber ali, eu tenho até mesmo em departamentos diferentes a minha classe fazendo coisas diferentes. Por exemplo, o financeiro realiza o pagamento, o RH faz a definição do salário, a área de compliance gera os relatórios de auditoria. Se você perceber, eu tenho necessidades diferentes dentro da minha própria classe. Então, isso aí é mais escancarado, você concorda comigo? Uma classe de funcionário que faz a definição de salário, que faz pagamento, que gera relatório, está muito claro que ela está fazendo coisas diferentes. Mas a questão não é que ela tem muitas responsabilidades diferentes, é que as responsabilidades estão claramente apontadas para necessidades diferentes.

**[01:32]** Então, se a área de RH precisar fazer uma mudança de definição de salário, ela vai ter que alterar a classe employee. Se o compliance precisar também fazer uma mudança para gerar o relatório, ele vai ter que mudar a classe employee e isso vai afetar o RH, o financeiro e assim por diante. Então, nesse nosso caso, os atores como stakeholders acabam ficando mais escancarados esses tipos de casos. Mas a gente também tem atores como componentes do sistema, ou seja, são componentes que acabam se relacionando e que eles têm necessidades diferentes e razões para mudança diferentes. Por exemplo, nessa mesma classe Employee, eu tenho salvar no banco de dados, enviar e-mail de confirmação, registrar log de alterações.

**[02:21]** Se você perceber, eu tenho atores diferentes. Eu tenho uma área aqui de persistência de dados. Eu tenho uma área aqui de notificar por e-mail. Provavelmente, eu tenho uma outra parte somente de armazenamento de dados num formato específico. Então, se você começa a perceber, eu estou falando da minha classe, ela está fazendo coisas diferentes, ela tem múltiplas responsabilidades, isso eu acredito que está claro para todo mundo essas responsabilidades, mas eu acho que a grande questão aqui não é que o porquê está claro essas múltiplas responsabilidades. está claro essas múltiplas responsabilidades. Porque às vezes a gente bate o olho e a gente entende que essas responsabilidades são bem diferentes.

**[03:13]** Isso aqui é bem evidente que a gente está quebrando o princípio da responsabilidade única. A questão que você tem que refletir é o porquê que eu acho que salvar no banco, enviar um e-mail de confirmação e registrar um log são coisas diferentes. Essa é a grande questão. O porquê que essas responsabilidades são múltiplas? Porque os atores mudam. Isso que é o grande ponto que eu quero que você entenda. Você só consegue perceber que o employee, ele só tem um motivo para mudança quando eu só tenho um ator com uma única necessidade naquele momento. Porque se eu tiver mais, eu vou ter mais motivos para mudança. Então, a sacada de saber se você está quebrando o princípio da responsabilidade única é pensar no ator primeiro e não necessariamente no método que aquela classe vai ter dentro dela. Por quê?

**[04:12]** Da forma como a gente tá olhando, tá? Tá claro que são coisas diferentes. Mas, a primeira coisa que você tem que olhar é entender por que que tá claro isso para mim. Porque são atores diferentes. Enquanto, e eu repito, sou bem repetitivo nesses pontos, enquanto as pessoas não entenderem que para você determinar se uma classe tem múltiplas responsabilidades, você primeiramente tem que determinar se essa classe é utilizada por múltiplos atores. Se ela for, provavelmente ela tem múltiplas responsabilidades. Fechou? Então vamos colocar um pouco a mão no código aí.

---

← [Atores e razoes para mudança](../m03-srp/f413-m03-a02-atores-e-razoes-para-mudanca.md) · [Exemplo de Booking](../m03-srp/f413-m03-a04-exemplo-de-booking.md) →
