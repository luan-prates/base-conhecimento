---
tipo: aula
curso: "Engenharia de Software em IA Aplicada"
disciplina: "Ferramentas de IA para DevOps"
modulo: "Módulo 08"
aula: 3
titulo: "EFICIÊNCIA EXTREMA NO CICLO DE ENTREGA (PT-3)"
formato: video
duracao: "04:53"
status: transcrita
video_id: "6a2858602a308bb5908cf379"
temas: []
---

# EFICIÊNCIA EXTREMA NO CICLO DE ENTREGA (PT-3)

[Engenharia de Software em IA Aplicada](../../00-curso.md) › [Ferramentas de IA para DevOps](../d06-ferramentas-de-ia-para-devops.md) › [Módulo 08](d06-m08.md)

← [EFICIÊNCIA EXTREMA NO CICLO DE ENTREGA (PT-2)](../m08/d06-m08-a02-eficiencia-extrema-no-ciclo-de-entrega-pt-2.md) · [EFICIÊNCIA EXTREMA NO CICLO DE ENTREGA (PT-4)](../m08/d06-m08-a04-eficiencia-extrema-no-ciclo-de-entrega-pt-4.md) →

## Transcrição

**[00:07]** Então eu estou utilizando aqui c mais mais para criar 2 etapas de né para criar essa que vem do source 1 e a que vem do source 2 e buildando separado porque provavelmente seu buildeasse tudo junto ia ficar num tamanho muito maior então ele tá aí voltando né? Ele está usando o e os que a gente já conhece, né? Então caso ali, né, ele deóia aos poucos, ele vai checando esse deploy parcial e vendo se esse deploy parcial, tipo 20 por 130 por ele apresenta algum erro. Se ele não apresentar erro continua, se ele apresentar qualquer taxa de erro como a gente disse anteriormente, ah nos últimos 5 minutos estou com 30 por 100 de ali, que estourando 1 monte de 500, aí ele vai fazer o rollback de 1 maneira automatizada como a gente já até viu algumas coisas sobre isso nas primeiras aulas desse módulo de devOps beleza? Então é isso que ele vai fazer, eu vou pegar, vou olhar aqui o meu módulo e aí continuando, né, ele vai pegar essa parte aqui, né, desse meu agente de, vai analisar o meu e vai cuspir o caminho até para eu poder olhar pra ver se ele está pegando o meu caminho do lento certo, vai identificar porque que ele está lento e custando caro, vou dar 1 dica né porque quanto mais especificação do prompt melhor, falta de, reescrever o trecho do aplicando as melhores práticas de cache para NodeJS porque é 1 IEMO voltado para deploy de Node, né? Explicar quanto tempo que a gente estima a economizar então a sugestão de 1 IEMO otimizado com explicação técnica das melhorias. Então

**[01:50]** vamos ver como é que esse cara fica? Eu vou só mostrar pra vocês como é que está esse lento aqui, né? Então aqui, vocês podem perceber que tem até 1 comentário falando, né? Eu estou rodando 1 eu vou instalar as dependências, vou dar 1 e vou rodar os testes, ok. Só que qual que é o problema disso? Está ali na linha 9, né? Erro sem, vai baixar tudo toda vez, ao invés de, né, só baixar ali o que for necessário. Ou se não tiver mudança, ele não vai baixar nada, ele vai pular essa etapa. É como o próprio Docker, né. O Docker ele trabalha com sistema de camadas. Então se você alterou 1 coisa só no 8º camada, ele não vai baixar a 3º de novo porque isso otimiza muito também o tempo ali de download, o tempo de, o tempo ali do DevOps num geral. E aí o que que eu vou fazer? Beleza.

**[02:43]** Vamos ver se ele vai cuspir pra mim então, 1 1 deploy corrigido eu tô aqui rodando já o meu laboratório aí ele já pegou até o meu PF certo né porque ele saiu do lápis né que é esse cara aqui entrou no data e pegou o workflow lento né E aí ele cospe exatamente cache blábláblá, ele traz exatamente aquele texto que eu já li, que foi identifique porque ele está lento, custando caro, dica, falta de cache, não sei o quê e aí tá e aí ele está me passando agora o iemo corrigido que é esse cara aqui né ele vai fazer cash instalar dependências então ele vai colocar ali né instalar as dependências ele vai fazer ali 1 parte de cacheamento. Com essa otimização, estamos utilizando o Actions cache pra armazenar as dependências do npm em cache. Isso significa que se as dependências não mudarem, o npm install não precisará baixar tudo novamente economizando tempo.

**[03:45]** Estimase a economizar, porque a gente pediu isso né, cerca de 2 a 5 minutos por execução de dependendo do tamanho do projeto e da quantidade de dependências. Além disso também reduzimos o custo de execução do pois não necessitamos mais, pois não mais baixando dependências desnecessariamente. Vamos ver aqui onde é que está esse cara, esse novo aqui que ele que ele baixou pra mim. Deixa eu só eu olhar aqui, ou não sei se ele chegou a jogar para mim né ou se ele só jogou 1 resultado né sugestão de emo Ah tá ele só na verdade jogou a sugestão então ele não chegou a criar 1 arquivo né mas tá aqui né é cash instalação de dependências Action Quest e de cache ele vai fazer isso dentro do path ponto npm ele vai a chave né é relacionada ao né e ele vai utilizar aqui né o package JJJJJJJ.

---

← [EFICIÊNCIA EXTREMA NO CICLO DE ENTREGA (PT-2)](../m08/d06-m08-a02-eficiencia-extrema-no-ciclo-de-entrega-pt-2.md) · [EFICIÊNCIA EXTREMA NO CICLO DE ENTREGA (PT-4)](../m08/d06-m08-a04-eficiencia-extrema-no-ciclo-de-entrega-pt-4.md) →
