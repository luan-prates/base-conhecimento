---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Características"
aula: 2
titulo: "Capacidades de negocio"
duracao: "05:18"
status: transcrita
conteudo_id: 9022
video_id: "dcd7a73c-a758-482e-939d-d9a86d9a5e48"
temas: []
---

# Capacidades de negocio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Características](f324-m03-caracteristicas.md)

← [Componentização](../m03-caracteristicas/f324-m03-a01-componentizacao.md) · [Produtos e não projetos](../m03-caracteristicas/f324-m03-a03-produtos-e-nao-projetos.md) →

## Transcrição

**[00:00]** Bom pessoal, então agora a gente vai para a segunda característica aqui que o Martin Fowler fala e que realmente é bem interessante, principalmente por uma citação que ele coloca aqui. A segunda característica é dizer a seguinte, que os micro serviços eles são organizados sobre as capacidades de negócio. No final das contas a gente está querendo dizer aqui sobre áreas de negócio. Quando a gente desenvolve o software a gente está pensando nas áreas de negócio que esse software ele vai compor. Então isso aí é um ponto importante. E o porquê que ele diz isso? Porque normalmente e principalmente antigamente os softwares eles eram divididos através por áreas dentro das empresas, mas áreas de funções de desenvolvedores. E aí que ele entra algo que a gente chama de a lei de Conway. Basicamente em 1968 um camarada chamado Melvin Conway ele fez, ele meio que citou uma regra, vamos dizer assim que a gente chama de lodo de Conway, que é o seguinte, que qualquer organização que desenvolve um sistema de forma geral ele vai produzir, ele vai replicar a estrutura desse sistema de acordo de como essa organização se comunica internamente ali na própria empresa.

**[01:30]** O que ele está querendo dizer é o seguinte, se eu tenho na minha empresa um DBA, se eu tenho um designer, se eu tenho programação back-end, se eu tenho um programador front-end, basicamente o que eu estou dizendo é que na empresa ela vai ter uma área de design, ela vai ter uma área de front-end, ela vai ter uma área de back-end e a gente vai ter uma área de banco de dados. Por que? Porque normalmente a gente acaba replicando a forma de como a gente vai desenvolver de acordo como a empresa ela está dividida, mas de forma organizacional. Isso é uma coisa bem interessante. Então quando a gente está falando isso, a gente está falando que os softwares, eu não quero dizer antigos, mas antes de a gente trabalhar com serviços, eles tendem a ser desenvolvidos dessa forma.

**[02:18]** Então ele coloca até um exemplo aqui. Seguindo essa lei, ele coloca o seguinte, olha, eu tenho especialistas em UI, eu tenho aqui Middleware Specialist e eu tenho o DBA. Então o que vai acontecer? Significa que eu tendo a desenvolver o meu software baseado na organização inclusive desses meus times. Agora, quando a gente está falando em desenvolver microserviços, a gente está pensando nas áreas de negócio da empresa. A gente não está mais pensando nas divisões de função. Porque, vamos imaginar, o cara que é especialista em UI aqui, ele iria desenvolver a UI dos sistemas inteiros da organização inteira. Já quando a gente está trabalhando com microserviços e focando nas capacidades de negócio, o que a gente acaba fazendo? A gente acaba criando tudo junto. Ou seja, eu crio um time que tem um UI, eu crio um time que tem um DBA e etc. E esse time é cross-funcional.

**[03:25]** Ou seja, eu pego diversos pequenos times e esses times vão desenvolver um software focado em uma área de negócio. Então, entenda bem a diferença. Antigamente, e esse antigamente não é tão antigamente, ainda acontece e é muito ao comum você fazer e fazer o desenvolvimento dessa forma. Agora, normalmente quando a gente trabalha com essa componentização com microserviços, normalmente a gente separa os times dessa forma. Ou seja, os times eles são cross-funcionais e eles focam em desenvolver a aplicação sobre uma área da empresa e não sobre a empresa inteira com essa divisão aqui que a gente acaba colocando. Então, esse aí é o segundo ponto que a gente tem que falar, que é a organização sobre as capacidades de negócio. Eu vou mudar de capacidade, vou colocar áreas de negócio, porque eu acho que fica mais fácil, inclusive, da gente entender. Então, vou colocar aqui organização através das áreas de negócio.

**[04:43]** Então, isso aí é um ponto importantíssimo para você se ligar. Então, segunda característica, ao invés de você ficar focando nas funções e essas funções fazerem os sistemas inteiros, eu tenho pequenos sistemas em áreas de negócio e eu tenho pequenos times cross-funcional que vai conseguir entregar essa aplicação aqui para mim. Legal? Deixa eu mudar essa corzinha aqui, somente para diferenciar. E é isso aí galera, vamos para o nosso próximo vídeo.

---

← [Componentização](../m03-caracteristicas/f324-m03-a01-componentizacao.md) · [Produtos e não projetos](../m03-caracteristicas/f324-m03-a03-produtos-e-nao-projetos.md) →
