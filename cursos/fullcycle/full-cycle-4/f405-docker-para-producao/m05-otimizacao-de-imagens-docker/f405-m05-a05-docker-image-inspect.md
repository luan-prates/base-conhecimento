---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Otimização de imagens docker"
aula: 5
titulo: "docker image inspect"
duracao: "04:27"
status: transcrita
conteudo_id: 16635
video_id: "338f824e-1356-4b1e-bc9e-4ec227e2b8e3"
temas: []
---

# docker image inspect

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Otimização de imagens docker](f405-m05-otimizacao-de-imagens-docker.md)

← [Introdução a análise de imagens e debugging](../m05-otimizacao-de-imagens-docker/f405-m05-a04-introducao-a-analise-de-imagens-e-debugging.md) · [Debugging com progress plain](../m05-otimizacao-de-imagens-docker/f405-m05-a06-debugging-com-progress-plain.md) →

## Transcrição

**[00:01]** Nesta aula nós vamos falar sobre o comando docker image inspect, que vai mostrar os metadados da imagem. Esse comando pode ser subestimado, porque eu não quero ver metadados, eu confio no meu docker file que foi construído. Mas quando nós estamos construindo o docker file de produção, provavelmente ele vai ter um pouco mais que 38 linhas. E acaba ficando difícil ler todas essas linhas e consolidar se as informações estão corretas. O imageInspect é importante justamente porque ao executá-lo, vou pegar a imagem que nós criamos lá com a aula de docker ignore, temos as informações finais. Então eu tenho a tag, se está realmente correta, obviamente se eu colocar a lei test aqui ele vai justamente mostrar Mas você pode, às vezes, ter criado uma imagem multi-tag, então ele mostra essas tags relacionadas aqui também. Tem arquitetura para ver se está certo, até que a parte aqui dos layers não é muito relevante, porque você só vai ver os blobs, mas na parte de config nós conseguimos ver comando e tripoint. Muitas vezes você pode colocar o command de uma forma e na verdade ele ter um outro efeito inesperado que às vezes o seu container não fica de pé você errou alguma coisa até inclusive esse comand que o docker init gerou tá errado né deveria ficar pelo menos aqui separado com um colchete aspas para que a gente não tenha

**[01:46]** uma interpretação incorreta, justamente por isso que ele estava mostrando esse warning aqui. Nós vamos ver variáveis de ambiente, pode ser que às vezes informações possam ter vazado por qualquer execução que seja, as portas que estão expostas às vezes está faltando uma nova porta. Labels também que é muito usado em produção para que você possa fazer o rastreamento ali de imagens. O Orcdir também às vezes pode ter sido mudada. Enfim, você pode executar bastante esse comando ou usar alguma forma. Tanto faz, se você está usando alguma ferramenta. E até jogá-lo como um comando adicional no processo de construção final. Para que fique ali nos logs.

**[02:32]** É porque isso pode ser checado depois. Poxa, aconteceu um problema aqui com o container. Será que eu consigo verificar tudo que foi gerado? Pronto, a informação já vai estar disponível lá. Então, não subestime esse comando aqui porque ele pode ser importante. Toda vez que você fazer a geração de uma imagem de produção, a gente acaba fazendo isso bastante em desenvolvimento para poder fazer testes, né? Avalie isso para ver se não tem algo que está faltando. É um comando muito valioso e fácil, que vai mostrar informações gerais aqui. Lembre-se também daqueles comandos que até não... Eles fazem parte da inspeção. Nós podemos fazer aqui um buildx com imgTools do teste. Ele também serve como comando de inspeção. Aqui obviamente ele não vai dar...

**[03:28]** deveria ter gerado a imagem de forma convencional colocando ali o namespace do meu usuário mas também eu posso ver todas as plataformas que estão geradas também serve como um comando de inspeção e também você vai ter ferramentas você pode colocar na construção da sua imagem de produção que vão analisar essas informações também. Nós conseguimos até fazer processos que... Poxa, eu tenho que ter imagens ARM e AMD64, se não gerar... Tem que dar um erro. É uma validação. É um tipo de filtro ali para poder evitar problemas. Você tem que gerar as imagens em determinadas plataformas se não gerar acontecer algum problema. Então está aqui o nosso primeiro comando para poder fazer essas análises e debugging.

---

← [Introdução a análise de imagens e debugging](../m05-otimizacao-de-imagens-docker/f405-m05-a04-introducao-a-analise-de-imagens-e-debugging.md) · [Debugging com progress plain](../m05-otimizacao-de-imagens-docker/f405-m05-a06-debugging-com-progress-plain.md) →
