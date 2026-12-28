---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Sistema de build do Docker"
aula: 1
titulo: "Legacy builder"
duracao: "05:33"
status: transcrita
conteudo_id: 16299
video_id: "9edef2eb-3a44-4c93-b9cf-e44b97309210"
temas: []
---

# Legacy builder

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Sistema de build do Docker](f405-m03-sistema-de-build-do-docker.md)

← [Preparando o Ambiente de Trabalho](../m02-pontape-inicial/f405-m02-a05-preparando-o-ambiente-de-trabalho.md) · [Buildkit](../m03-sistema-de-build-do-docker/f405-m03-a02-buildkit.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre o Legacy Builder, ou a forma tradicional de se fazer build de imagens com o Docker. Essa maneira tradicional ainda está presente no Docker, apenas por questões de compatibilidade, mas não é mais recomendado que você a utilize, porque nós temos o Build Kit, que é aquele componente que está no Mobi Project, que vai permitir que a gente gere as imagens com muito mais eficiência. Nós vamos falar muito nesse capítulo sobre build. Então, é importante entender como que esse sistema tradicional funciona. Vamos entender como que o sistema desse build legado funciona. Então, uma vez que você executa o comando de build, passando um dockerfile, vai ser anal Mas em relação às instruções como run e copy, a mudança é bem maior. Nós vamos falar depois do build kit, mas no build legacy, para cada run, copy ou outras instruções que façam alteração no sistema de arquivos ali da imagem, que gerem novos arquivos.

**[01:25]** Então, a ideia é levantar um container temporário, você não vê esse container temporário, e realizar o commit daquela alteração que aconteceu da instrução. Então, ele vai levantar o container temporário e vai executar, nesse caso, um apt-install curr get ou o que você tiver colocado. Isso aqui vai acabar alterando várias pastas lá no Linux. Então, o commit acaba gerando uma camada nova na imagem. Então, o legacy builder acaba guardando essa camada. o Legacy Builder acaba guardando essa camada. É uma prática muito comum, você pode fazer o docker commit mais o id do container, então é como se você estivesse fazendo um git commit, você não vai acrescentando camadas ali à árvore ao histórico de commits, então isso aqui vai acabar gerando uma nova layer.

**[02:28]** E esse container que já é baseado numa imagem, a imagem é imutável, mas quando eu faço o commit, ele acrescenta mais um layer, posso fazer quantos commits eu quiser. Então, é justamente assim que o Legacy Builder... A gente pode falar trabalhável, porque ele ainda existe. É justamente dessa maneira. Aí, no final, a imagem vai ser a junção de todos os layers gerados por esses containers temporários. Se tornam aqui a imagem. Esse Legacy Builder rodou muito bem durante um certo tempo, mas começou-se a vir problemas. Compatibilidade com outras ferramentas, pensando que outras empresas ou pessoas poderiam criar um dialeto diferente para não trabalhar diretamente com esse Dockerfile, ou poderíamos ter versões diferentes desse Dockerfile, então esse Legacy Builder não trabalha com isso. Também, quando vai se falar em paralelismo, colocar builds paralelos, também não era possível.

**[03:57]** Vamos pegar um cenário que é muito comum, às vezes você tem múltiplos frontss. Tem um from aqui, tem outro from aqui. Aí esse primeiro serve para poder organizar alguma coisa, o segundo também. E nesse terceiro que eu tenho aqui a imagem final. Muito comum. Às vezes, esse primeiro e o segundo, eles não têm uma dependência entre um e outro, então eles poderiam ocorrer de forma paralela no Legacy Builder, isso não acontece. Também, sistema de caching é ineficiente, enfim. Foi criado um sistema de build para poder fazer o build, mas não foi pensado, a princípio nem era possível fazer isso no futuro, não sabia-se para onde isso ia. para que a gente tenha performance, builds paralelos, caches eficientes, e suporte a um monte de outras coisas que nós vamos ver durante esse capítulo e ao curso de forma geral.

**[05:15]** Mas é interessante ver que mesmo uma ferramenta como essa, ela tomou determinadas decisões, que as decisões foram sendo corrigidas, maturadas, refeitas, refaturadas, justamente para poder adequar ao contexto que ela estava.

---

← [Preparando o Ambiente de Trabalho](../m02-pontape-inicial/f405-m02-a05-preparando-o-ambiente-de-trabalho.md) · [Buildkit](../m03-sistema-de-build-do-docker/f405-m03-a02-buildkit.md) →
