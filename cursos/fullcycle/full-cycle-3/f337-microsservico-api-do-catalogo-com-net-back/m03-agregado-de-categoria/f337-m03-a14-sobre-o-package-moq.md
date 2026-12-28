---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Categoria"
aula: 14
titulo: "Sobre o package Moq"
duracao: "04:38"
status: transcrita
conteudo_id: 11400
video_id: "40ab515a-34d9-4578-a17b-df5ab01cf591"
temas: []
---

# Sobre o package Moq

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Categoria](f337-m03-agregado-de-categoria.md)

← [Implementação do use case SearchCategory](../m03-agregado-de-categoria/f337-m03-a13-implementacao-do-use-case-searchcategory.md) · [Refatoração - Substituindo Moq por NSubstitute](../m03-agregado-de-categoria/f337-m03-a15-refatoracao-substituindo-moq-por-nsubstitute.md) →

## Transcrição

**[00:00]** Olá! Seja muito bem-vindo a mais uma aula aqui do nosso curso. E essa aula, como vocês já podem estar imaginando, vai ser uma aula um pouco diferente. Nós iremos ter simplesmente um bate-papo aqui em relação ao Package MOC. O MOC é o Package que nós utilizamos nos nossos projetos de testes unitários para, como o próprio nome sugere, nós fazermos o MOC das nossas dependências, tá? Ele é o Package que eu imagino que seja o mais utilizado aí pela comunidade do Atnet. Eu sempre trabalhei com MOC em todos os projetos nos quais tenho trabalhado durante todos esses anos de experiência. É um Package muito bom. Eu acho que ele fornece todas as ferramentas que nós precisamos para realizar os MOCs. Porém, enquanto eu estou gravando as aulas aqui para esse curso, houve essa polêmica em torno desse projeto. Aqui eu estou com o artigo aberto. Vocês podem procurar aí.

**[00:52]** Vocês vão encontrar muitos artigos, inclusive em inglês, né? Em inglês vocês vão encontrar muito mais. Nós temos o seguinte. O projeto MOC foi criticado por coletar dados discretamente. Vou avançar aqui um pouquinho. E nós temos o seguinte. O lançamento do MOC 4.20.0 dessa semana incluiu discretamente outro projeto, o SponsorLink, que causou avoroça entre os consumidores de software de código aberto, que compararam a mudança a uma quebra de confiança. Se nós avançarmos um pouquinho mais, nós vemos o seguinte em relação ao SponsorLink, que é essa dependência que foi incluída dentro do MOC. Este é um projeto de código fechado, fornecido como uma DLL com código ofuscado, que parece pelo menos escanear dados locais, git config. E, bom, como essa DLL possui o código ofuscado, não é possível nós entendermos de forma muito clara o que esse SponsorLink faz. Porém, utilizando uma certa engenharia reversa, alguns desenvolvedores encontraram que provavelmente essa lib, ela coleta dados do git config como, por exemplo, o e-mail do usuário. E de uma forma sem consentimento. Então, acendeu aí um alerta, né?

**[02:06]** para toda a comunidade que não entendeu o motivo de o autor do MOC ter adicionado essa referência. Nós temos mais informações em relação ao SponsorLink aqui. O SponsorLink se descreve como um meio de integrar o GitHub Sponsors em suas bibliotecas para que usuários possam ser vinculados adequadamente ao seu patrocínio para desbloquear recursos ou simplesmente obter o reconhecimento que merecem por apoiar seu projeto. O usuário do GitHub, Mike, descobriu as DLLs e compartilhou uma reconstrução aproximada do código-fonte. A biblioteca, de acordo com a analista, tinha um processo git externo para obter seu e-mail. Então, sim, é algo que é bastante preocupante, né? Porque nós estaremos, ao utilizar essa biblioteca, podemos estar compartilhando os nossos e-mails sem nós sabermos e sem a nossa devida autorização.

**[03:00]** Porém, aparentemente, logo em seguida, dada toda a repercussão negativa, eu vi aqui que foi aberto um novo PR com o título Restore LGPD, né? Seria o equivalente ao LGPD. Lá na Europa, Compliance and Privacy. Então, eles fizeram um Invert dessa Change, né? Para não ter mais esse SponsorLink. Porém, aí ficou com uma má impressão, né? Ficou com a pulga atrás na orelha, como dizem. E eu acho que é um bom momento para nós aproveitarmos e aprendermos uma outra alternativa. Uma alternativa para realizarmos o MOC. E nós temos uma ferramenta muito interessante, muito boa, que é o NSubstitute. Então, dado toda essa polêmica, todo esse problema, muitas equipes de desenvolvimento, muitos projetos estão sendo alterados, estão sendo refatorados para remover o MOC e colocar o NSubstitute.

**[03:58]** Eu estou ouvindo falar muito sobre desenvolvedores e times completos parando de utilizar o MOC. E bom, eu acho que é uma oportunidade também para nós aprendermos um pouquinho sobre as alternativas. E é por isso que, como nós temos poucos testes unitários, eu acho que é um bom momento para nós removermos o MOC do nosso projeto, colocarmos o NSubstitute e alterarmos os MOCs que nós temos criados até o momento, que são poucos, e também é uma forma de nós aprendermos a utilizar uma nova ferramenta. Nós faremos isso na próxima aula. Eu espero que você esteja gostando, que você esteja interessado em aprender sobre uma nova ferramenta. Nos vemos na próxima aula.

---

← [Implementação do use case SearchCategory](../m03-agregado-de-categoria/f337-m03-a13-implementacao-do-use-case-searchcategory.md) · [Refatoração - Substituindo Moq por NSubstitute](../m03-agregado-de-categoria/f337-m03-a15-refatoracao-substituindo-moq-por-nsubstitute.md) →
