---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 6
titulo: "Script de Geração para Calcular Acoplamento"
duracao: "05:01"
status: transcrita
conteudo_id: 18116
video_id: "c6dec523-1ced-4e0c-8f39-74df12d3c6fe"
temas: []
---

# Script de Geração para Calcular Acoplamento

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [Entendendo Objetivos e Projeto Exemplo](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a05-entendendo-objetivos-e-projeto-exemplo.md) · [Gerando Gráfico de Acompanhamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a07-gerando-grafico-de-acompanhamento.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior eu falei para vocês, mostrei aqui para vocês um código de um sistema, provavelmente tem um monte de coisa errada com esse sistema, tem coisas que estão ok no sistema, mas o ponto é como que eu, um desenvolvedor, um arquiteto de software, consigo entender essas coisas melhor. Então, primeira coisa, aqui vai depender muito da linguagem de programação que você está utilizando, das ferramentas que tem. Eu estou utilizando o TypeScript e o TypeScript tem um cara chamado Mad, onde ele consegue trazer para a gente as dependências de um sistema. Ele consegue gerar um gráfico de dependências. Quer ver? Eu gerei esse cara aqui. Você vai ter acesso a esse projeto, então vai ficar mais fácil de você olhar. Então, eu consigo ter acesso a um gráfico desse jeito.

**[00:48]** Mas o problema é que, se eu olho isso, poxa, é legal, mas parece que não faz sentido para mim. Que decisão arquitetural que eu consigo ter olhando para isso aqui? É muita informação. Então, acaba sendo insano. Mas eu consigo usar esse cara e etc., e as informações dele para conseguir, eventualmente... fazer uma conta simples de acoplamento aferente e eferente para a gente começar a entender aquilo que eu trouxe para vocês, tá? Então, vamos lá. Eu tenho aqui um script que se eu der Node Scripts, eu acho que é Coupling, aqui, ele vai trazer algo, mas relaxa que a gente vai ver isso em gráfico, tá?

**[01:37]** Mas eu preciso trazer para vocês aqui para você entender de onde vieram as coisas do gráfico. Então, se você olhar aqui, eu tenho CA aferente, tá? Ou seja, quantos módulos importam esse aqui, né? Quanto maior, mais dependem deles, é mais rígido. Quanto menor, né? Ele depende de muitos, então ele é mais frágil. E a instabilidade, né? É a fórmula que eu falei pra você. CE dividido por C mais A. Quanto, se for zero, mais estável. Se for um, mais perto de um, mais instável. Então, ele trouxe aqui, ó, os tops caras eferentes. Então, se você olhar aqui, por exemplo, Order Service, o acoplamento aferente dele é 3. Ou seja, quantos módulos importam o Order Service?

**[02:23]** Agora, se eu olhar aqui, o CE, que é o acoplamento eferente, é 15. Ou seja, tem 15 caras importando ele. Então, quer dizer, que ele importa, na realidade. Então... O nível de instabilidade dele é 0,83. É alto. Por quê? Porque ele depende de muita gente. E se alguém desses 15 caras mudar, ele pode quebrar. Se eu olhar aqui o server.ts, o acoplamento aferente dele é zero. Ou seja, ninguém depende dele. E ele depende de... Vários caras.

**[03:09]** Isso aqui é uma classe Deus, praticamente, né? Tudo está sendo chamado para ela. Faz sentido? Ele é o service, ele é o server, ou seja, ele executa, ele tem os handlers, ele tem o controle, importa tudo, importa banco de dados e etc. Ou seja, é uma classe deus, né? Mas extremamente frágil ali também. Então, quando você olha aqui, você começa a ver, né? Aferente, eferente e o grau de instabilidade, tá? Mas nesse caso, é os tops eferentes. E aqui eu tenho os tops aferentes, onde todo mundo depende dele. Então, se você olhar aqui, eu tenho os caras aferentes, que todo mundo depende dele. E nesse caso, a instabilidade dele começa a ser mais próxima a zero. E daí vai subindo aqui para a gente. Aqui também, eu pedi para ele trazer dependências circulares.

**[03:56]** Ou seja, imagina que eu tenho aqui um inventory service, que importa ali o notification. O notification importa o previous order count, que importa o order service, que importa o inventory service de novo. Ou seja, eu tenho um ciclo aqui que esse cara está sendo chamado de novo dentro desse mesmo fluxo. Então, isso é uma dependência circular. Isso aí acaba sendo muito ruim em muitos aspectos. Então, ele tem aqui quatro dependências. circulares, tá? Então isso aqui eu queria trazer e mostrar pra vocês primeiramente, pra eu mostrar a conta clara em relação a acoplamento aferente e eferente pra ficar mais tangível, né? Essa parte aqui pra vocês, tá? No próximo vídeo a gente já vai olhar isso de uma forma um pouco diferente e eu acho que vai começar a fazer mais sentido prático pra você no dia a dia. Vamos nessa!

---

← [Entendendo Objetivos e Projeto Exemplo](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a05-entendendo-objetivos-e-projeto-exemplo.md) · [Gerando Gráfico de Acompanhamento](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a07-gerando-grafico-de-acompanhamento.md) →
